# Task Spec: Process every engine command inside the daemon main loop with the CLI forwarding it

## Document Information

| Field | Value |
|-------|-------|
| Feature | Process every engine command inside the daemon main loop with the CLI forwarding it |
| Project | — |
| Task | `20261218143701_process-every-engine-command-inside-the-` |
| Plan | `20261218141512_both-installers-create-their-own-isolate` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T16:21:09+00:00 |
| Source | Plan `20261218141512_both-installers-create-their-own-isolate` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The owner's recorded rule requires every other operation a user invokes from the terminal to live inside the daemon's single main loop, with the terminal entry point only forwarding the call. Applied to every operation without distinction, that rule contradicts documented contracts the product already asserts: reporting the engine's version must leave no daemon running, a reporting operation documented as never writing would create or change daemon working data, and long-lived interactive sessions or servers would occupy the main loop for their entire session although live session and user-message handling is a later recorded release. This task delivers the single daemon-owned path for short-lived request/response operations and settles the exemption explicitly so no contract is broken and no product choice is left open.

**Outcome:** Every short-lived request/response operation invoked from the terminal is executed inside the daemon's single main loop, serialized with background work, and the caller receives the daemon's outcome unchanged, equal to what direct processing produced for the same input. Daemon worker lifecycle control, reporting the engine's version or identity, read-only reporting, and long-lived interactive sessions and servers stay direct and never start, enter or occupy the main loop. The result is shown by the engine product's own tests and by the declared daemon command surface end-to-end scenario on the real runtime.

## Product Intent

One engine daemon owns user-facing interactions: terminal requests are not handled beside the daemon but inside its main loop, and the terminal entry point only forwards the call and relays its outcome. This task delivers that path for request/response operations while keeping true the contracts of the operations that cannot enter the loop, so nothing observable for a caller changes.

## User Experience

The owner invokes any ordinary engine operation from the terminal; a daemon is started first when none runs, the operation is carried out inside the daemon, and the same readable answer, the same single structured result and the same success or failure outcome as before are returned. Asking for the engine's version answers without leaving a daemon running. Read-only reporting leaves all recorded state untouched. Interactive sessions and servers still start and run directly. Starting, stopping and querying the daemon worker act directly on the worker.

## Roadmap

—

## Goals

- Give the owner one path where every short-lived request/response terminal-invoked operation is performed by the daemon's single main loop and the terminal entry point only forwards and relays.
- Keep the documented contracts of the exempt operations true: no daemon left by a version or identity report, no writing by read-only reports, no occupied main loop by interactive sessions or servers, and direct daemon worker lifecycle control.
- Preserve what callers observe: the same readable text, the same single structured result, the same failure reason and detail and the same success or failure outcome as direct processing.
- Show the behavior for every forwarded operation and for the exemptions on the real engine runtime with a real daemon.

## Non-Goals

- User-message handling inside the daemon: interrupting any agent's background work after its current step, handing over to the chat agent and routing requests to requirement change, replan, roadmap entry or immediate planning — a later recorded release.
- Delivering the daemon worker status and stop operations the installed client expects; those are delivered by another task of the same release, and this task treats them only as direct lifecycle control.
- Changing what callers observe about arguments or the shape of the structured result; only where and how the work is performed changes.
- Any change to the interactive terminal client, its installer or its checks.
- Changing the read-only promise of reporting operations, the no-daemon expectation after a version report, or the deferred live-session scope; these contracts are kept, not adjusted.
- Changing the roadmap, the release pipeline or any recorded product decision.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-109: All other commands that currently go through the command-line interface must also live in one thread inside the daemon: all direct processing happens inside the daemon's main loop, and the command interface only forwards the call to it. | Recorded owner decision D-109 (owner's message, item 3), reconciled here with the settled exemptions. |
| — | D-106: The installed client expects the engine to support daemon status and stop operations while the released engine only starts a worker; this is a defect to fix so the shipped installer works with the real engine. | Recorded owner decision D-106 (owner's message, item 1). |
| — | D-107: All message handlers live inside the daemon; a user message interrupts any agent's background work only after its current step completes, then control passes to the chat agent until the message is handled. | Recorded owner decision D-107 (owner's message, item 2) — later recorded release, out of scope here. |
| — | D-108: The chat agent routes a handled message: answer directly, rewrite a task's requirements, replan the current release, or record an unrelated request on the roadmap or start it immediately when no release is active. | Recorded owner decision D-108 (owner's message, item 2) — later recorded release, out of scope here. |

## Functional Requirements

- **FR-1**: Every short-lived request/response engine operation invoked by the owner from the terminal is performed by the daemon; the invoking process performs none of the operation's work itself and only relays the daemon's outcome.
- **FR-2**: A forwarded invocation is taken up by the daemon's single main loop between iterations and is serialized with the loop's background work: the two never run concurrently, background work already in progress is not lost, and it resumes after the forwarded operation completes.
- **FR-3**: When no daemon is running, a forwarded operation starts one first, is executed inside that daemon, and returns its outcome to the caller; after a forwarded invocation a daemon remains running.
- **FR-4**: Concurrent forwarded invocations are processed one at a time by the main loop and do not corrupt shared daemon state; each caller receives its own outcome.
- **FR-5**: Daemon worker lifecycle control — starting a worker, stopping the running worker, and reporting whether a worker runs and which installed engine copy it runs from — remains direct and controls the daemon; it is never served by the main loop.
- **FR-6**: Reporting the engine's own version or identity remains direct: it never starts, stops or enters a daemon, leaves no daemon running behind it, and answers as it did before.
- **FR-7**: An operation whose documented contract is read-only reporting without writing state remains direct and keeps that contract: it never starts or enters a daemon and never creates or changes daemon working data or recorded state.
- **FR-8**: Long-lived interactive session and long-running server operations remain direct and never enter or occupy the daemon main loop for the duration of their session.
- **FR-9**: No engine operation outside the exempt categories is performed directly by the invoking process; every remaining operation offered to the owner from the terminal is forwarded to the daemon.
- **FR-10**: The caller receives the daemon's outcome unchanged: the same readable text when text output is requested, one structured result when structured output is requested, the same success or failure outcome, and the same reported reason and detail on failure.
- **FR-11**: For every forwarded operation the outcome relayed through the terminal equals the outcome produced when the same input is processed directly, for success and failure alike.
- **FR-12**: On the real engine runtime with a real daemon, the forwarded operations are executed inside the daemon and the settled exemptions hold: a version or identity report leaves no daemon running, and a read-only report leaves state unchanged.

## User Stories

- As a project owner, I want every ordinary engine operation I invoke from the terminal to be carried out inside the daemon's main loop, so that my requests and background work are coordinated in one place.
- As a project owner, I want the answer to be exactly what I got before — the same text, the same single structured result and the same success or failure outcome — so that nothing I or my scripts rely on changes.
- As a project owner, I want a version report, read-only reporting and interactive sessions to keep their documented behavior, so that the single path does not break their guarantees.
- As a project owner, I want daemon start, stop and status to keep acting directly on the worker, so that lifecycle control stays usable regardless of the main loop.

## Acceptance Criteria

- **AC-1**: In a real run with a daemon running, a forwarded request/response operation is observed executing inside the daemon's main loop while the invoking process does none of its work, and the caller receives the result.
- **AC-2**: With no daemon running, a forwarded operation leaves a daemon running, its work is executed inside that daemon, and its outcome is returned to the caller.
- **AC-3**: Two forwarded invocations submitted concurrently are served by the main loop one after the other, shared daemon state is not corrupted by interleaving, each caller receives its own result, and background work resumes afterwards.
- **AC-4**: Starting, stopping and querying the daemon worker still act directly on the worker and are not served by the main loop; their behavior is unchanged.
- **AC-5**: A version or identity report answers as before and leaves no daemon running, as observed by the declared daemon command surface end-to-end scenario.
- **AC-6**: A read-only reporting operation leaves the program state and all daemon working data and recorded state unchanged and starts no daemon.
- **AC-7**: A long-lived interactive session and a long-running server operation start and run without entering or blocking the daemon main loop for their session.
- **AC-8**: For every forwarded operation the relayed readable text, the single structured result under structured output, the success or failure outcome and the reported failure status equal the direct-processing baseline, for success and failure alike.
- **AC-9**: A failure raised inside the daemon for a forwarded operation reaches the caller with the same reported reason and detail and the same non-zero outcome as direct processing produced.
- **AC-10**: The declared daemon command surface end-to-end scenario on the real engine runtime with a real daemon exercises the forwarded operations and asserts the settled exemptions, including that a version or identity report leaves no daemon running and a read-only report leaves state unchanged.

## Work Packages

### 1. Forwarded request/response operations run inside the daemon main loop
- Every short-lived request/response engine operation invoked by the owner from the terminal is performed by the daemon; the invoking process performs none of the operation's work itself and only relays the daemon's outcome.
- A forwarded invocation is taken up by the daemon's single main loop between iterations and is serialized with the loop's background work: the two never run concurrently, background work already in progress is not lost, and it resumes after the forwarded operation completes.
- When no daemon is running, a forwarded operation starts one first, is executed inside that daemon, and returns its outcome to the caller; after a forwarded invocation a daemon remains running.
- Concurrent forwarded invocations are processed one at a time by the main loop and do not corrupt shared daemon state; each caller receives its own outcome.
- In a real run with a daemon running, a forwarded request/response operation is observed executing inside the daemon's main loop while the invoking process does none of its work, and the caller receives the result.
- With no daemon running, a forwarded operation leaves a daemon running, its work is executed inside that daemon, and its outcome is returned to the caller.
- Two forwarded invocations submitted concurrently are served by the main loop one after the other, shared daemon state is not corrupted by interleaving, each caller receives its own result, and background work resumes afterwards.

### 2. Exempt operations stay direct and keep their contracts
- Daemon worker lifecycle control — starting a worker, stopping the running worker, and reporting whether a worker runs and which installed engine copy it runs from — remains direct and controls the daemon; it is never served by the main loop.
- Reporting the engine's own version or identity remains direct: it never starts, stops or enters a daemon, leaves no daemon running behind it, and answers as it did before.
- An operation whose documented contract is read-only reporting without writing state remains direct and keeps that contract: it never starts or enters a daemon and never creates or changes daemon working data or recorded state.
- Long-lived interactive session and long-running server operations remain direct and never enter or occupy the daemon main loop for the duration of their session.
- No engine operation outside the exempt categories is performed directly by the invoking process; every remaining operation offered to the owner from the terminal is forwarded to the daemon.
- Starting, stopping and querying the daemon worker still act directly on the worker and are not served by the main loop; their behavior is unchanged.
- A version or identity report answers as before and leaves no daemon running, as observed by the declared daemon command surface end-to-end scenario.
- A read-only reporting operation leaves the program state and all daemon working data and recorded state unchanged and starts no daemon.
- A long-lived interactive session and a long-running server operation start and run without entering or blocking the daemon main loop for their session.

### 3. Relayed outcome equals direct processing, including failures
- The caller receives the daemon's outcome unchanged: the same readable text when text output is requested, one structured result when structured output is requested, the same success or failure outcome, and the same reported reason and detail on failure.
- For every forwarded operation the outcome relayed through the terminal equals the outcome produced when the same input is processed directly, for success and failure alike.
- For every forwarded operation the relayed readable text, the single structured result under structured output, the success or failure outcome and the reported failure status equal the direct-processing baseline, for success and failure alike.
- A failure raised inside the daemon for a forwarded operation reaches the caller with the same reported reason and detail and the same non-zero outcome as direct processing produced.

### 4. Forwarding and exemptions hold on the real runtime with a real daemon
- On the real engine runtime with a real daemon, the forwarded operations are executed inside the daemon and the settled exemptions hold: a version or identity report leaves no daemon running, and a read-only report leaves state unchanged.
- The declared daemon command surface end-to-end scenario on the real engine runtime with a real daemon exercises the forwarded operations and asserts the settled exemptions, including that a version or identity report leaves no daemon running and a read-only report leaves state unchanged.

## End-to-end Scope

—

## Scope Boundaries

- Forwarding every short-lived request/response operation invoked from the terminal into the daemon's single main loop, starting a daemon first when none runs, and executing the work between loop iterations serialized with the loop's background work.
- Settling the explicit exemptions that stay direct: daemon worker lifecycle control, reporting the engine's version or identity, reporting operations documented as never writing, and long-lived interactive session and server operations.
- Relaying the daemon's outcome unchanged — readable text, one structured result in structured output, the same success or failure outcome, and the reported reason and detail on failure — and keeping it equal to the direct-processing baseline.
- Proving the behavior for every forwarded operation and for the exemptions through the engine product's own tests and the declared daemon command surface end-to-end scenario.
- User-message handling inside the daemon: interrupting any agent's background work after its current step, handing over to the chat agent and routing requests to requirement change, replan, roadmap entry or immediate planning — a later recorded release.
- Delivering the daemon worker status and stop operations the installed client expects; those are delivered by another task of the same release, and this task treats them only as direct lifecycle control.
- Changing what callers observe about arguments or the shape of the structured result; only where and how the work is performed changes.
- Any change to the interactive terminal client, its installer or its checks.
- Changing the read-only promise of reporting operations, the no-daemon expectation after a version report, or the deferred live-session scope; these contracts are kept, not adjusted.
- Changing the roadmap, the release pipeline or any recorded product decision.

## Risks

- The owner's recorded rule speaks of all other terminal-invoked operations living inside the daemon; the settled exemptions narrow its literal scope to keep documented contracts true. If a later gate reads the rule without this reconciliation, the rejected blanket contradiction returns, so the exemptions and their justifications must stay recorded.
- A forwarded request/response operation occupies the single main loop for its whole duration, which can delay background progress and other queued work until it completes.
- A forwarded operation leaves a daemon running; any expectation that an invocation leaves nothing behind applies only to the exempt reports and is not true for forwarded operations.
- Checking only matching output would not show which path executed the work; verification must observe the daemon's main loop as executor and the serialization of concurrent calls.
- Moving the execution path can change failure reporting if the relay drops detail or the failure signal; equality with direct processing must be checked for failures as well as successes.

## Open Questions

- None.

## Assumptions

- A short-lived request/response operation accepts input, performs one bounded piece of work and ends with a result; it owns no interactive session and runs no server.
- A forwarded operation is taken up between loop iterations, so it never overlaps background work and background work resumes after it completes.
- A daemon started for a forwarded operation keeps running afterwards; only the exempt operations leave no daemon running.
- Exemption membership is decided by an operation's documented contract — the declared daemon command surface scenario and the documented read-only promise are authoritative — not by what the caller passes.
- Daemon worker status and stop are delivered by another task of the same release; this task treats them as direct lifecycle control and does not serve them from the main loop.
- User messages arriving during background or forwarded work continue to be handled by the daemon as today; step-level preemption and chat-agent routing remain the later recorded release.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- PLAN.md
- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification drafted with blanket forwarding of every non-lifecycle operation.
- 1.1.0 — rewritten to record the settled exemptions that stay direct (daemon worker lifecycle control, version or identity reporting, read-only reporting, long-lived interactive session and server operations), reconciling the recorded rule with the declared scenario, the read-only promise and the deferred live-session scope.
- 1.2.0 — requirements and acceptance grouped into cohesive work packages with explicit titles, implementation wording removed, and the outcome-versus-direct-processing equality kept as the parity criterion for success and failure.
