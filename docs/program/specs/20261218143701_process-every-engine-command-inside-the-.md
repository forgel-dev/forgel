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
| Created | 2026-12-18T14:37:01+00:00 |
| Source | Plan `20261218141512_both-installers-create-their-own-isolate` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine's command-line interface still performs operation work itself beside the daemon, so requested work and background work are not coordinated in one place, while the recorded owner decision makes the daemon the single owner of every interaction. This task moves the direct carrying out of every operation other than the daemon's own lifecycle operations into the daemon's one main loop, with the invoking side only handing the call over and returning the daemon's outcome or error unchanged; lifecycle operations stay direct, and the surface callers already rely on does not change.

**Outcome:** Every engine operation invoked from the command line, apart from the daemon's own lifecycle operations, is carried out inside the daemon's single main loop, taken up between loop iterations, serialized with background work and with other forwarded operations. When no daemon is running, the invocation starts one and completes through it. The text meant for a person, the result meant for programs, and the success or failure status are handed back unchanged, including documented error outcomes. Reporting, stopping and starting the daemon stay direct operations on the daemon process. For every operation the forwarded outcome equals the outcome recorded from the previous direct path, and existing callers, including the already-delivered interactive client, keep working with the unchanged surface.

## Product Intent

One engine daemon owns every user-facing interaction: owner messages and command-line requests are not handled beside the daemon but inside its main loop, so forwarded work is serialized with background work and coordination happens in one place, while the command-line side only hands the call over.

## User Experience

The owner invokes an engine operation as before and sees the same output and the same success or failure status. When no daemon is running, the operation starts one and completes through it. When the daemon is already working in the background, the operation is taken up once the current step of that work finishes instead of running beside it. Several operations issued at the same time are answered one after another, as if run in turn. Reporting, stopping and starting the daemon still answer immediately and never wait behind running work, and an unreachable or unstartable daemon produces a stated failure instead of a false success.

## Roadmap

—

## Goals

- Every operation other than the daemon's lifecycle operations is carried out inside the daemon's single main loop, between iterations, serialized with background work and with other forwarded operations.
- The invoking side only hands non-lifecycle operations to the daemon, starting one when none is running, and returns the daemon's outcome unchanged.
- Reporting, stopping and starting the daemon stay direct operations on the daemon process and are never served by the loop.
- For every operation the forwarded outcome equals the outcome recorded from the previous direct path, including documented error results and failure statuses.
- The surface offered on the command line and its outputs stay unchanged for existing callers and for the unchanged client.

## Non-Goals

- Adding or redefining the daemon's lifecycle operations; the shipped client already expects them from the preceding change and here they only stay direct.
- Handling user messages inside the daemon with step-level interruption and chat-agent routing, which is a later release on the roadmap.
- Changing the interactive client or its terminal interface.
- Changing the set of operations offered on the command line, their arguments, the text for a person, the result for programs, or the statuses callers rely on.
- Running the full declared end-to-end comparison of every operation; this task records the comparison baseline and the later end-to-end work compares against it.
- Native tool calling work recorded on the roadmap.
- Replanning releases, changing the roadmap, or changing published releases.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The shipped client installer expects the engine to report daemon state and to stop the daemon while the released engine only starts one; this is a bug to fix so the shipped installer works against the real engine. | D-106, docs/program/decisions.md (owner message, 2026-12-18, item 1) |
| — | All other operations that currently go through the command-line interface must live in one thread inside the daemon: all direct processing happens inside the daemon's main loop, and the command-line side only hands the call over to it. | D-109, docs/program/decisions.md (owner message, 2026-12-18, item 3) |
| — | A forwarded operation always runs inside the daemon's loop; when no daemon is running the engine starts one first and the operation completes through it, while starting, stopping and reporting on the daemon process itself remain direct command-line operations because they control the loop rather than being served by it. | Recorded owner answer to question q-8399274988fb, cited in the plan notes ('Start a daemon, lifecycle stays direct') |
| — | The parameterized engine command surface stays; every client-facing operation presents at most a single result readable by programs and otherwise text meant for a person, and the active project is kept in an engine-side session. | D-007, docs/program/decisions.md (owner accepted proposal, 2026-11-16) |

## Functional Requirements

- **FR-1**: Every engine operation invoked from the command line, other than the daemon's own lifecycle operations, is carried out by a running daemon inside that daemon's single main loop, taken up at a point where the loop is between iterations; the invoking process no longer carries out the operation's work itself.
- **FR-2**: While the daemon is carrying out one forwarded operation it performs no background work at the same time, and forwarded operations that arrive together are carried out one after another in arrival order.
- **FR-3**: Carrying operations out inside the daemon loop leaves the recorded project state identical to the state produced when the same operations are applied one after another, with no corrupted or interleaved record.
- **FR-4**: When no daemon is running, a command-line invocation of any operation other than the lifecycle operations starts one first and the operation completes through that daemon.
- **FR-5**: The invoking side hands the daemon's outcome back unchanged: the text meant for a person, the result meant to be read by programs, and the success or failure status are the same as the outcome the same operation produced when it was processed directly, including the documented error outcome and failure status of a failing operation.
- **FR-6**: For every operation, the outcome of the previous direct processing is recorded as the comparison baseline and compared with the forwarded outcome.
- **FR-7**: Reporting whether the daemon runs and which installed copy it runs from, stopping the daemon, and starting it remain direct command-line operations that control the daemon process itself and are never handed to the daemon's loop for execution.
- **FR-8**: A lifecycle operation completes when no daemon is running and never starts a daemon as a side effect of reporting state or stopping.
- **FR-9**: When the daemon cannot be reached or cannot be started, a forwarded operation reports a documented failure result with a failure status and states the reason; it never claims success and never discards the reason.
- **FR-10**: An operation that fails inside the daemon is handed back with the same error result and failure status as the same failure produced by direct processing.
- **FR-11**: The set of operations offered on the command line, their arguments, the text meant for a person, the result meant for programs, and their statuses stay unchanged for callers, so the already-delivered interactive client and any script using the engine keep working.
- **FR-12**: Existing daemon behaviour outside this change — background processing, durability of recorded state, question-and-answer handling, and continuity of a session — stays intact.

## User Stories

- As a project owner, I want every engine operation to be handled inside the daemon's main loop so there is one place where requested work and background work are coordinated.
- As a project owner, I want an operation to work even when no daemon is running, so I never have to start one by hand first.
- As a project owner, I want the result of an operation to look exactly as it did before, including errors and failure statuses, so my scripts and the interactive client keep working.
- As a project owner, I want reporting, stopping and starting the daemon to stay immediate and never wait behind running work, because they control the process itself.
- As a project owner, I want operations issued at the same time to be handled one after another so the recorded project state stays consistent.

## Acceptance Criteria

- **AC-1**: Repository tests show that each operation requested from the command line, apart from the lifecycle ones, is carried out by the daemon's single main loop and not by the invoking process, and that the invoking process only hands back the outcome.
- **AC-2**: Repository tests show that forwarded operations arriving together are carried out one after another and leave the recorded project state identical to applying the same operations one after another.
- **AC-3**: Review confirms that no path left in the product carries out a non-lifecycle operation in the invoking process without going through the daemon loop.
- **AC-4**: Repository tests show that an operation invoked with no daemon running completes successfully, leaves a daemon running, and was carried out by that daemon.
- **AC-5**: Repository tests show, for every operation, that the text meant for a person, the result meant for programs and the status handed back through the daemon equal the recorded direct-processing baseline, failures included.
- **AC-6**: Review confirms that the recorded comparison baseline covers every operation and states the outcome comparison for each.
- **AC-7**: Repository tests show that reporting the daemon's state and stopping it complete directly when no daemon runs, and that neither starts a daemon.
- **AC-8**: Repository tests show that no lifecycle operation is carried out inside a daemon loop.
- **AC-9**: Repository tests show that a forwarded operation with an unreachable or unstartable daemon returns a failure status with a stated reason and with no claim of success.
- **AC-10**: Repository tests show that an operation failing inside the daemon is handed back with the same error result and failure status as direct processing.
- **AC-11**: The repository test gate passes with no existing test removed, skipped or weakened.
- **AC-12**: Repository tests show that the result meant for programs and the text meant for a person, for the operations the client uses, are unchanged from before this change.
- **AC-13**: Review confirms that the set of operations offered on the command line, their arguments and their documented outputs are unchanged.

## Work Packages

### 1. Execution inside the daemon loop
- Every engine operation invoked from the command line, other than the daemon's own lifecycle operations, is carried out by a running daemon inside that daemon's single main loop, taken up at a point where the loop is between iterations; the invoking process no longer carries out the operation's work itself.
- While the daemon is carrying out one forwarded operation it performs no background work at the same time, and forwarded operations that arrive together are carried out one after another in arrival order.
- Carrying operations out inside the daemon loop leaves the recorded project state identical to the state produced when the same operations are applied one after another, with no corrupted or interleaved record.
- Repository tests show that each operation requested from the command line, apart from the lifecycle ones, is carried out by the daemon's single main loop and not by the invoking process, and that the invoking process only hands back the outcome.
- Repository tests show that forwarded operations arriving together are carried out one after another and leave the recorded project state identical to applying the same operations one after another.
- Review confirms that no path left in the product carries out a non-lifecycle operation in the invoking process without going through the daemon loop.

### 2. Forwarding with no daemon running and unchanged hand-back against the recorded baseline
- When no daemon is running, a command-line invocation of any operation other than the lifecycle operations starts one first and the operation completes through that daemon.
- The invoking side hands the daemon's outcome back unchanged: the text meant for a person, the result meant to be read by programs, and the success or failure status are the same as the outcome the same operation produced when it was processed directly, including the documented error outcome and failure status of a failing operation.
- For every operation, the outcome of the previous direct processing is recorded as the comparison baseline and compared with the forwarded outcome.
- Repository tests show that an operation invoked with no daemon running completes successfully, leaves a daemon running, and was carried out by that daemon.
- Repository tests show, for every operation, that the text meant for a person, the result meant for programs and the status handed back through the daemon equal the recorded direct-processing baseline, failures included.
- Review confirms that the recorded comparison baseline covers every operation and states the outcome comparison for each.

### 3. Lifecycle operations stay direct
- Reporting whether the daemon runs and which installed copy it runs from, stopping the daemon, and starting it remain direct command-line operations that control the daemon process itself and are never handed to the daemon's loop for execution.
- A lifecycle operation completes when no daemon is running and never starts a daemon as a side effect of reporting state or stopping.
- Repository tests show that reporting the daemon's state and stopping it complete directly when no daemon runs, and that neither starts a daemon.
- Repository tests show that no lifecycle operation is carried out inside a daemon loop.

### 4. Stated failure reporting
- When the daemon cannot be reached or cannot be started, a forwarded operation reports a documented failure result with a failure status and states the reason; it never claims success and never discards the reason.
- An operation that fails inside the daemon is handed back with the same error result and failure status as the same failure produced by direct processing.
- Repository tests show that a forwarded operation with an unreachable or unstartable daemon returns a failure status with a stated reason and with no claim of success.
- Repository tests show that an operation failing inside the daemon is handed back with the same error result and failure status as direct processing.

### 5. Unchanged surface and intact existing behaviour
- The set of operations offered on the command line, their arguments, the text meant for a person, the result meant for programs, and their statuses stay unchanged for callers, so the already-delivered interactive client and any script using the engine keep working.
- Existing daemon behaviour outside this change — background processing, durability of recorded state, question-and-answer handling, and continuity of a session — stays intact.
- The repository test gate passes with no existing test removed, skipped or weakened.
- Repository tests show that the result meant for programs and the text meant for a person, for the operations the client uses, are unchanged from before this change.
- Review confirms that the set of operations offered on the command line, their arguments and their documented outputs are unchanged.

## End-to-end Scope

—

## Scope Boundaries

- Carrying out every engine operation other than the daemon's own lifecycle operations inside the daemon's single main loop, between loop iterations, instead of in the invoking process.
- Serializing forwarded operations with background work and with each other so recorded project state is not corrupted or interleaved.
- Starting a daemon first when none is running, and otherwise handing a non-lifecycle operation to the running daemon.
- Handing the daemon's outcome back unchanged: the text meant for a person, the result meant for programs, and the success or failure status, including documented error outcomes.
- Recording the outcome of each operation's previous direct processing as the comparison baseline and comparing the forwarded outcome with it.
- Keeping the daemon's own lifecycle operations direct: reporting its state and installed copy, stopping it, and starting it.
- Adding or redefining the daemon's lifecycle operations; the shipped client already expects them from the preceding change and here they only stay direct.
- Handling user messages inside the daemon with step-level interruption and chat-agent routing, which is a later release on the roadmap.
- Changing the interactive client or its terminal interface.
- Changing the set of operations offered on the command line, their arguments, the text for a person, the result for programs, or the statuses callers rely on.
- Running the full declared end-to-end comparison of every operation; this task records the comparison baseline and the later end-to-end work compares against it.
- Native tool calling work recorded on the roadmap.
- Replanning releases, changing the roadmap, or changing published releases.

## Risks

- The direct path is removed by this change, so the comparison baseline must be recorded from the behaviour before removal; a record made afterwards cannot show parity.
- Messages written while a result is handed back can mix into that result and corrupt what programs read.
- Starting a daemon implicitly for a forwarded operation can race when several invocations arrive together with no daemon running; exactly one daemon must end up running.
- A forwarded operation waits until the daemon is between steps; a long background step leaves the caller waiting with no output, which must be described as expected waiting rather than a failure.
- The daemon state and stop operations the shipped client relies on belong to the preceding change; if they are incomplete, the installation flow cannot be validated against the real engine.
- Bringing every operation through the daemon touches all handling paths and can quietly alter rarely used operations; a sampled comparison is not sufficient.
- The wait before a forwarded operation is taken up must stay bounded by one background step; a wait that grows with the length of background work would defeat the purpose of the change.

## Open Questions

- None.

## Assumptions

- The daemon's own process lifecycle operations — reporting its state and installed copy, stopping it, and starting it — are the only operations excluded from forwarding, as recorded by the owner.
- The daemon state and stop behaviour the shipped client relies on is delivered by the preceding change; this task relies on it and does not redefine it.
- A loop iteration boundary means the daemon finishes the single step it is currently executing before taking up a forwarded operation.
- The comparison baseline for each operation is the outcome that operation produced when processed directly by the invoking side before this change, recorded before the direct path is removed.
- Forwarded operations that arrive while the daemon is already handling another operation or a question-and-answer exchange are taken up in arrival order after the current handling completes.
- When a forwarded non-lifecycle operation starts a daemon, the started daemon keeps running afterwards, as it does today.
- The interactive client is not changed; the engine is the side that satisfies the contract the delivered client already relies on.
- Work recorded on the roadmap, including installer and native-tooling items, is outside this change and keeps its recorded status.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — Initial specification for the task that carries out every non-lifecycle engine operation inside the daemon's main loop with the invoking side only handing the call over, keeping lifecycle operations direct and recording the per-operation comparison baseline.
- 1.1.0 — Regrouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each, and removed implementation wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — Named each work package with a title so the grouping is readable; requirement and acceptance content unchanged.
