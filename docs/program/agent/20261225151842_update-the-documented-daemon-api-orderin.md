# Agent Run: Update the documented daemon API ordering and concurrency semantics

- Task: `20261225151842_update-the-documented-daemon-api-orderin`
- Status: `done`
- Repository: `main`
- Steps: 41
- Finished: 2026-12-25T18:24:32+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The daemon-wide `active` read was listed together with `projects` among operations that address no project, since it takes only a session and reports the engine's active project without naming one.
- The engine-behaviour document was left untouched because the task scope is the published daemon API contract (`docs/daemon-api.md`), which is the standalone contract a client author reads.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 41
- Estimated input tokens (all calls): 2687110
- Provider input/output tokens: 3230392 / 28714
- Provider cache hit/miss tokens: 3155712 / 74680
- Estimated prompt at the end: 84105 tokens
- State: not needed

## Specification (`docs/program/specs/20261225151842_update-the-documented-daemon-api-orderin.md`)

# Task Spec: Update the documented daemon API ordering and concurrency semantics

## Document Information

| Field | Value |
|-------|-------|
| Feature | Update the documented daemon API ordering and concurrency semantics |
| Project | — |
| Task | `20261225151842_update-the-documented-daemon-api-orderin` |
| Plan | `20261225142331_parallel-work-on-several-projects-in-one` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-25T15:18:42+00:00 |
| Source | Plan `20261225142331_parallel-work-on-several-projects-in-one` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The daemon is single-threaded today: projects are processed one after another in one loop, so a long test run or a wait in one project blocks every other project. The release makes projects progress in parallel inside one daemon, with a supervisor serving one API and one event stream for all projects. The published contract a client author works from still promises the opposite: it says that one client operation is carried out at a time in the daemon's single sequence, that operations never overlap, and that work and events follow one global order. A client built from that text would assume cross-project blocking and cross-project ordering that the product no longer has, so the contract must state the new concurrency semantics before any client author can rely on what the daemon really does.

**Outcome:** The published contract of the daemon API states that operations addressed to the same project are serialized and never overlap, that operations addressed to different projects may run at the same time, that the relative order between different projects is undefined, and that operations addressing no project are answered without waiting for any project's running work. It still states, unchanged and unweakened, the existing guarantees for live event delivery, protocol compatibility versioning, structured error outcomes, owner questions and answers, request interruption and step-level preemption — now understood per project. The contract is internally consistent with those semantics and remains a standalone text a client author can implement a client from without reading the engine.

## Product Intent

Forgel exposes one stable, documented daemon API surface that every client relies on. Clients must be able to depend on what the daemon actually does. The parallel-work release makes independent projects progress simultaneously inside one daemon; the published contract is the side of that change a client author reads, so it must state the per-project ordering and concurrency rules while preserving every guarantee already published.

## User Experience

A client author reads the contract and learns exactly what may and may not be assumed: while a long test run or a long wait runs in one project, a client may still send and see operations for another project; two operations for the same project are served one after the other in arrival order and never overlap; two operations for different projects may run at the same time and their relative order means nothing; operations that address no project — proving the interface is the daemon, listing the projects, reading or selecting a session's project, resolving a project of a folder, reading a session's conversation, and daemon-wide pause and resume — are answered without waiting for any project's running work. The owner keeps the same error outcomes, the same compatibility version behaviour, the same live event stream, the same questions with options, multi-select and free text, and the same step-level preemption and interruption, now scoped per project: a message or an interruption reaches the project it belongs to at the next step boundary and never touches another project's work.

## Roadmap

—

## Goals

- State the new concurrency semantics in the published daemon API contract: serialization within one project, simultaneous operations across projects, undefined relative order between projects.
- State that operations addressing no project are answered without waiting for any project's running work, and that operations naming a project are served in that project's order.
- Keep every existing guarantee — events, versions, error outcomes, interruption and step-level preemption — in force, scoped per project where ordering is involved.
- Leave the contract internally consistent and standalone, with no remaining claim of one global sequential order of processing.

## Non-Goals

- Changing the contract version the daemon supports, its operations, parameters, result fields or error codes.
- Adding, removing or renaming any contract operation, or changing the result of any operation.
- Describing how the concurrency is achieved internally — worker counts, internal structure, storage or locking details — the contract states observable guarantees only.
- Changing daemon behaviour, runtime behaviour or any declared end-to-end scenario in this task.
- Adding an automated check, guard or test that reads documentation text.
- Documenting or planning the SDK, the terminal client, a Telegram bot or a web interface — those are separate future releases.
- Documenting the database version requirement or the installation requirements — those belong to other tasks of the same release.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Automated checks that read documentation text are forbidden; correctness of documentation is established by review of the text. | Recorded user decision log D-123 (project rule documented as D-106) |
| — | A separate documented daemon API layer is created from the current client-engine interaction, covering operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | Recorded user decision log D-137 (and D-124) |
| — | The daemon's own life cycle — start, stop, status — stays a direct command-line operation; all client operations work through the daemon API. | Recorded user decision log D-138 (and D-112) |
| — | The engine may be changed in this line of work when that is required to achieve the goal. | Recorded user decision log D-141 (and D-121) |
| — | End-to-end rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and release audit: deterministic verifiable outcomes and full state reset between scenarios or groups. | Recorded user decision log D-142 (and D-122) |

## Functional Requirements

- **FR-1**: The contract states that client operations addressed to the same project are carried out one at a time, in the order they arrive, and never overlap one another.
- **FR-2**: The contract states that client operations addressed to different projects may be carried out at the same time, and that a long-running piece of work in one project — a long command, a long test run or a wait for an owner decision — neither delays nor blocks an operation of another project.
- **FR-3**: The contract states that the relative order between operations of different projects is undefined, and that a client must not rely on any ordering between different projects.
- **FR-4**: The contract states that an operation naming a project is carried out in that project's order and against that project, and that an operation naming a project the daemon does not know fails with the documented failure outcome instead of being served against another project.
- **FR-5**: The contract names which operations address no project — proving the interface is the daemon, listing the projects known to the daemon, reading or selecting a session's project, resolving the project of a folder, reading a session's conversation, and daemon-wide pause and resume — and states that they are served separately from project work: they are not queued behind a project's running operation and complete without waiting for it.
- **FR-6**: The contract states that an operation acting across projects without a project scope acts on its target without being queued behind the work it acts on, whichever project that work belongs to.
- **FR-7**: The contract states that a read reports the state as it stands at the moment of the read and is not ordered relative to a project's running operation, so a client learns the state the daemon holds at that instant and nothing stronger.
- **FR-8**: The contract keeps, without weakening, the existing guarantees for reply delivery, result and error outcomes and request refusals, protocol compatibility versioning including the version-mismatch outcome, real-time delivery of events, owner questions with options, multi-select and free text, answers and declines, and the shared question and running-request state across several clients.
- **FR-9**: The contract states that an owner message or an interruption is taken up at the next step boundary of the work it names and resumes or ends that work at the step reached, and that it never suspends, ends or delays the work of another project.
- **FR-10**: The contract keeps the version the daemon supports unchanged by the relaxation of ordering, and states that a client written against the earlier ordering wording continues to be served.
- **FR-11**: The contract states that events belonging to one project arrive in the order the work happened for that project, that events of different projects may interleave with an undefined relative order, and that the project attribution every event already carries is what a client uses to tell them apart.
- **FR-12**: The contract states that a subscription reports the current state and the following events of every project in scope independently, so work in one project never withholds, delays or reorders another project's events, and that the statement that nothing is running is made per scope as before.
- **FR-13**: Every passage that describes event delivery or runtime activity as following one sequential order of the daemon is restated so that it gives an order only within one project, and no passage attributes ordering to a single processing sequence.
- **FR-14**: The whole published contract is consistent with the per-project semantics: no remaining passage states or implies that all operations are carried out one at a time, that operations never overlap, or that one project's long-running work delays every other operation.
- **FR-15**: The contract remains a standalone text from which a client author can implement a client — including the ordering and concurrency rules — without reading the engine, and it states observable guarantees only, with no internal structure, counts, timings or bounds.

## User Stories

- As a client author, I want the published daemon API contract to tell me exactly what ordering I may rely on, so that I can build a client for several projects at once without assuming guarantees the daemon does not make.
- As the owner, I want a long test run in one project not to freeze the clients I use for another project, and I want the contract to say so, so that the behaviour I observe matches the documented one.
- As a client author, I want every guarantee I already rely on — error outcomes, versioning, live events, questions and answers, interruption and step-level preemption — to still be stated, so that relaxing the ordering does not invalidate my client.

## Acceptance Criteria

- **AC-1**: Review of the contract text: it states that operations of one project are serialized in arrival order and never overlap, that operations of different projects may run at the same time, that a long-running piece of work in one project does not delay another project's operation, and that the relative order between projects is undefined. Check: review.
- **AC-2**: Review of the contract text: no passage still claims that all operations of the daemon are carried out one at a time in a single sequence, or that one project's long-running work delays every other operation. Check: review.
- **AC-3**: Review of the contract text: it separates operations that address a project from operations that address no project, states that the latter are not queued behind any project's running work, states that an unknown project is a failed operation with no fallback to another project, and states that cross-project operations act without being queued behind the work they act on and that reads are not ordered relative to running work. Check: review.
- **AC-4**: Review of the contract text: the guarantees for reply delivery, result and error outcomes and request refusals, compatibility versioning, live event delivery, questions and answers, shared question and running-request state, step-level preemption and request interruption remain stated and unweakened. Check: review.
- **AC-5**: Review of the contract text: preemption and interruption are stated to act only on the work they name and to leave other projects' work untouched, and the version the daemon supports is stated to be unchanged so an existing client keeps being served. Check: review.
- **AC-6**: Review of the contract text: the live event section states ordering within one project, may-interleave with undefined relative order between projects, that project attribution separates them, and that each project in scope is reported independently without another project's work withholding its events; no passage attributes ordering to one global sequence. Check: review.
- **AC-7**: Review of the contract text: a reader who knows nothing of the engine can implement a client from it alone, including the ordering and concurrency rules, and the text contains no volatile implementation detail such as counts, internal structure, timings or bounds. Check: review.

## Work Packages

### 1. Per-project serialization, cross-project concurrency and undefined cross-project order
- The contract states that client operations addressed to the same project are carried out one at a time, in the order they arrive, and never overlap one another.
- The contract states that client operations addressed to different projects may be carried out at the same time, and that a long-running piece of work in one project — a long command, a long test run or a wait for an owner decision — neither delays nor blocks an operation of another project.
- The contract states that the relative order between operations of different projects is undefined, and that a client must not rely on any ordering between different projects.
- Review of the contract text: it states that operations of one project are serialized in arrival order and never overlap, that operations of different projects may run at the same time, that a long-running piece of work in one project does not delay another project's operation, and that the relative order between projects is undefined. Check: review.
- Review of the contract text: no passage still claims that all operations of the daemon are carried out one at a time in a single sequence, or that one project's long-running work delays every other operation. Check: review.

### 2. Which operations address a project and which are answered without waiting
- The contract states that an operation naming a project is carried out in that project's order and against that project, and that an operation naming a project the daemon does not know fails with the documented failure outcome instead of being served against another project.
- The contract names which operations address no project — proving the interface is the daemon, listing the projects known to the daemon, reading or selecting a session's project, resolving the project of a folder, reading a session's conversation, and daemon-wide pause and resume — and states that they are served separately from project work: they are not queued behind a project's running operation and complete without waiting for it.
- The contract states that an operation acting across projects without a project scope acts on its target without being queued behind the work it acts on, whichever project that work belongs to.
- The contract states that a read reports the state as it stands at the moment of the read and is not ordered relative to a project's running operation, so a client learns the state the daemon holds at that instant and nothing stronger.
- Review of the contract text: it separates operations that address a project from operations that address no project, states that the latter are not queued behind any project's running work, states that an unknown project is a failed operation with no fallback to another project, and states that cross-project operations act without being queued behind the work they act on and that reads are not ordered relative to running work. Check: review.

### 3. Preserved guarantees, scoped preemption and interruption, unchanged version
- The contract keeps, without weakening, the existing guarantees for reply delivery, result and error outcomes and request refusals, protocol compatibility versioning including the version-mismatch outcome, real-time delivery of events, owner questions with options, multi-select and free text, answers and declines, and the shared question and running-request state across several clients.
- The contract states that an owner message or an interruption is taken up at the next step boundary of the work it names and resumes or ends that work at the step reached, and that it never suspends, ends or delays the work of another project.
- The contract keeps the version the daemon supports unchanged by the relaxation of ordering, and states that a client written against the earlier ordering wording continues to be served.
- Review of the contract text: the guarantees for reply delivery, result and error outcomes and request refusals, compatibility versioning, live event delivery, questions and answers, shared question and running-request state, step-level preemption and request interruption remain stated and unweakened. Check: review.
- Review of the contract text: preemption and interruption are stated to act only on the work they name and to leave other projects' work untouched, and the version the daemon supports is stated to be unchanged so an existing client keeps being served. Check: review.

### 4. Live event ordering and attribution per project
- The contract states that events belonging to one project arrive in the order the work happened for that project, that events of different projects may interleave with an undefined relative order, and that the project attribution every event already carries is what a client uses to tell them apart.
- The contract states that a subscription reports the current state and the following events of every project in scope independently, so work in one project never withholds, delays or reorders another project's events, and that the statement that nothing is running is made per scope as before.
- Every passage that describes event delivery or runtime activity as following one sequential order of the daemon is restated so that it gives an order only within one project, and no passage attributes ordering to a single processing sequence.
- Review of the contract text: the live event section states ordering within one project, may-interleave with undefined relative order between projects, that project attribution separates them, and that each project in scope is reported independently without another project's work withholding its events; no passage attributes ordering to one global sequence. Check: review.

### 5. Whole-contract consistency and standalone, stable text
- The whole published contract is consistent with the per-project semantics: no remaining passage states or implies that all operations are carried out one at a time, that operations never overlap, or that one project's long-running work delays every other operation.
- The contract remains a standalone text from which a client author can implement a client — including the ordering and concurrency rules — without reading the engine, and it states observable guarantees only, with no internal structure, counts, timings or bounds.
- Review of the contract text: a reader who knows nothing of the engine can implement a client from it alone, including the ordering and concurrency rules, and the text contains no volatile implementation detail such as counts, internal structure, timings or bounds. Check: review.

## End-to-end Scope

—

## Scope Boundaries

- The ordering and concurrency section of the published daemon API contract, restated for per-project serialization, cross-project concurrency and undefined cross-project order.
- The classification of contract operations into those that address a project and those that address no project, with the statement that operations addressing no project are served without waiting for any project's running work.
- Per-project scoping of the preserved guarantees: live event ordering and attribution, runtime activity reporting, owner-message step-level preemption and request interruption.
- Making the whole contract consistent with the new semantics, removing every remaining statement that describes one global sequential order of processing.
- Keeping the contract version the daemon supports unchanged and keeping the text standalone and free of volatile implementation detail.
- Changing the contract version the daemon supports, its operations, parameters, result fields or error codes.
- Adding, removing or renaming any contract operation, or changing the result of any operation.
- Describing how the concurrency is achieved internally — worker counts, internal structure, storage or locking details — the contract states observable guarantees only.
- Changing daemon behaviour, runtime behaviour or any declared end-to-end scenario in this task.
- Adding an automated check, guard or test that reads documentation text.
- Documenting or planning the SDK, the terminal client, a Telegram bot or a web interface — those are separate future releases.
- Documenting the database version requirement or the installation requirements — those belong to other tasks of the same release.

## Risks

- The updated text could run ahead of the daemon if the rest of the release divides project and global operations differently; the text and the daemon share one release, so the division must be checked against the delivered behaviour before the release closes.
- A partial update leaves a contradiction: the interruption wording, the event wording and the runtime-activity wording all currently describe one sequential processing order and must be brought into line with the per-project semantics.
- Removing the global ordering statement may be misread as allowing overlap inside one project; within-project serialization must stay explicit, or a client author could assume concurrent operations on the same project.
- Overstating the semantics — a fixed cross-project order, fairness or a priority of one project over another — would publish a guarantee the daemon does not make and could be implemented against.
- Describing the concurrency through internal machinery would breach the documentation rule and make the contract age with the implementation.
- Existing and planned clients depend on this contract; ambiguous wording about which operations are answered without waiting could make a later client build on a wrong assumption.

## Open Questions

- None.

## Assumptions

- The single published daemon API contract is the standalone text a client author reads; the parallel-work release keeps that text and the daemon in step, so this task states the semantics while the rest of the release delivers the behaviour it describes.
- The version the daemon supports stays unchanged, because the change relaxes ordering only and preserves every existing guarantee; no version bump and no new compatibility branch is introduced.
- Operations addressing no project are: proving the interface is the daemon, listing the projects, reading or selecting a session's project, resolving the project of a folder, reading a session's conversation, daemon-wide pause and resume, and opening the event stream; operations naming a project are served in that project's order.
- Operations acting across projects without a project scope keep behaving as the contract already states for interruption and answers: taken up without waiting behind the work they act on.
- Describing the new behaviour as observable guarantees — what a client may and may not assume — satisfies both the concurrency intent and the rule that documentation carries no volatile implementation detail.
- Nothing in the contract about installation requirements, database versions or test progress changes in this task; those belong to other tasks of the same release.

## Related Documents

- docs/daemon-api.md
- PLAN.md
- docs/engine-behaviour.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — 2026-12-23 — Initial specification for the documented ordering and concurrency semantics of the daemon API contract.
- 1.1.0 — 2026-12-23 — Requirements and acceptance grouped into cohesive work packages, each covering at most four acceptance criteria; wording reduced to observable behaviour of the contract text with no implementation detail.
- 1.2.0 — 2026-12-23 — Work packages titled explicitly so every package carries its title, requirement indices and acceptance indices.


## Summary

Updated the published daemon API contract (`docs/daemon-api.md`) to state the per-project ordering and concurrency semantics of the daemon API.

What changed:
- Rewrote the **Ordering and concurrency** section: operations addressed to the same project are serialized in arrival order and never overlap; operations of different projects may run at the same time and a long-running piece of work in one project (a long command, a long test run or a wait for an owner decision) neither delays nor blocks another project's operation; the relative order between projects is undefined; an operation naming a project runs in that project's order and against that project, and an unknown project fails with `operation_failed` without falling back to another project.
- Added the classification of operations that address no project (`GET /v1/handshake`, `projects` and `active`, `session` and `use`, `project-for`, `history`, daemon-wide `pause` and `resume`, and `GET /v1/events`) and stated they are not queued behind any project's running operation and complete without waiting for it.
- Stated that cross-project operations without a project scope (`interrupt`, `answer`/decline) act on their target without being queued behind the work they act on, and that reads report state as it stands at the moment of the read and are not ordered relative to a project's running operation.
- Scoped owner-message preemption and interruption to the project they name, stating they never suspend, end or delay another project's work, and preserved the guarantees for no lost/reordered (within a project)/duplicated operations and shared question and running-request state.
- Restated live-event delivery for per-project order: events of one project arrive in the order the work happened for that project, events of different projects may interleave with undefined relative order, project attribution separates them, a subscription reports each project in scope independently without one withholding or reordering another's events, and the "nothing is running" statement stays per scope. Rewrote the subscription and runtime-activity wording that previously attributed ordering to one processing sequence.
- Added a statement in **Compatibility version** that the supported version stays `1` and a client written against the earlier ordering wording continues to be served.
- Added a pointer from the Operations introduction to the ordering rules, and stated in the `interrupt` operation that it never suspends, ends or delays another project's work.

No contract operations, parameters, result fields, error codes or behaviour were changed; no tests were added because documentation is verified by review only.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`

## Commands

- none

## Final Test Output

```
not run
```

## Actions

- read_file: docs/daemon-api.md — Read the contract document that must be updated
- read_file: docs/daemon-api.md — Read the next page of the contract
- read_file: docs/daemon-api.md — Read the next page of the contract
- read_file: docs/daemon-api.md — Read the next page of the contract
- read_file: docs/daemon-api.md — Read the rest of the contract
- search_files: single|one at a time|never overlap|sequential|global order|one sequence|daemon's single|order @ docs/daemon-api.md — Locate all ordering and sequencing statements in the contract
- read_file: docs/daemon-api.md — Read contract lines around ordering semantics
- read_file: docs/daemon-api.md — Read final page of contract
- search_files: project|parallel|concurren|serial @ tests/test_parallel_projects.py — Inspect the delivered parallel-project behaviour tests
- search_files: _PROJECTLESS|projectless|addresses_no_project|no_project|per.project|_PROJECT_OPERATIONS @ src/forgel — Find how the daemon classifies project-addressing operations
- search_files: project_gate|ProjectGate|project_key|_project_of|lock_for|serialized|arrival @ src/forgel/daemon.py — Find how daemon serializes operations per project
- search_files: def .*operation|OPERATIONS|_known|operation_table @ src/forgel/daemon_api.py — Inspect daemon API operation dispatch
- search_files: def .*operation|project_gate|project_scope|projectless|def _scope_project|def _project_for_operation|def _operation_project @ src/forgel *.py — Locate the per-project operation scheduling implementation
- search_files: project_for_operation|operation_project|_PROJECT_|project_of_operation|projectless @ src/forgel — Locate project scope classification for operations
- read_file: src/forgel/preemption.py — Read the project gate implementation
- read_file: src/forgel/event_stream.py — Read how operation projects are determined
- search_files: def request_project_target @ src/forgel — Find the classification of operations that name a project
- search_files: acquire_project|project_work|project_scope @ src/forgel/forwarding.py — See how forwarding serializes operations per project
- read_file: src/forgel/project_resolution.py — Read the request project target classification
- read_file: src/forgel/forwarding.py — Read how operation serving acquires the project gate
- search_files: _project_incoming|_PROJECTLESS|project_lane|no project|projectless|_request_project|route_project @ src/forgel/forwarding.py — Find which operations are queued onto a project lane
- read_file: src/forgel/forwarding.py — Read request-to-project routing rules
- search_files: def resolve_request_project @ src/forgel/project_resolution.py — Read how a request's project is resolved for scheduling
- search_files: SUPERVISOR_OPERATIONS @ src/forgel — Read the supervisor (projectless) operation classification
- read_file: src/forgel/project_resolution.py — Read resolve_request_project
- read_file: src/forgel/forwarding.py — Read the supervisor operation list
- search_files: daemon-api\.md @ tests — Check whether any test reads the contract document
- search_files: one at a time|never overlap|single main loop|single sequence|global order|sequential order @ docs — Locate sequential-order claims across docs
- read_file: docs/engine-behaviour.md — Check whether the behaviour doc is in scope for ordering claims
- read_file: docs/engine-behaviour.md — Check the second ordering claim in the behaviour doc
- search_files: ProjectError|operation_failed @ src/forgel/daemon_api.py — Confirm the documented error outcome for an unknown project
- search_files: ProjectError|operation_failed @ src/forgel/forwarding.py — Confirm error mapping for unresolved project in forwarded operations
- search_files: unknown project|does not know|no project|supervisor|answered without waiting @ tests/test_parallel_projects.py — Check tests describing projectless operations and unknown project handling
- search_files: SUPERVISOR_OPERATIONS|supervisor @ tests/test_parallel_projects.py — Find tests of supervisor-served operations
- search_files: operation_failed @ tests/test_daemon_api.py — Confirm documented failure code for unknown project in base operations
- search_files: def execute_request|ProjectError @ src/forgel/forwarding.py — See how forwarded operations report unknown project errors
- read_file: tests/test_daemon_api.py — Check documented failure outcome for unknown project
- search_files: "active" @ src/forgel *.py — Check whether the active operation is project-scoped or daemon-wide
- read_file: src/forgel/daemon_api.py — Read operation list and parameter schema
- read_file: src/forgel/daemon_api.py — Read argument mapping for base operations
- search_files: queue|wait|arriv|overlap|concurren|parallel|block|at a time|in turn|after another|while the daemon|keeps running|keeps serving @ docs/daemon-api.md — Find every passage about waiting, queuing or ordering in the contract
- read_file: tests/test_parallel_projects.py — Read the test about waiting projects and owner decisions
- search_files: questions|answer|interrupt|pause\b|projects\b @ tests/test_parallel_projects.py — Inspect tests of projectless and cross-project operations during busy work
- search_files: without waiting|never wait|does not wait|not queued|behind @ tests/test_parallel_projects.py — Find tests proving operations are answered without waiting behind busy project work
- search_files: def test_ @ tests/test_parallel_projects.py — List all tests of the parallel projects behaviour
- search_files: release_project|acquire_project|project_work @ src/forgel/daemon.py — Check whether project work holds the project gate while waiting for an owner answer
- read_file: src/forgel/preemption.py — Read the project scope machinery around owner answers
- search_files: unknown project|ProjectError @ src/forgel/client.py — Confirm that unknown projects fail uniformly with operation_failed
- search_files: unknown project @ src/forgel — Find where an unknown project failure is produced
- edit_file: docs/daemon-api.md — State that the supported version stays unchanged by the ordering relaxation
- edit_file: docs/daemon-api.md — Point a client author from the operation list to the ordering rules
- edit_file: docs/daemon-api.md — State that interruption never touches another project's work
- edit_file: docs/daemon-api.md — Restate ordering and concurrency for per-project serialization and cross-project concurrency
- edit_file: docs/daemon-api.md — Make the cross-project rule explicit for both interruption and answers
- edit_file: docs/daemon-api.md — Restate event delivery ordering per project in the subscription section
- edit_file: docs/daemon-api.md — Restate live event ordering, attribution and independence per project
- read_file: docs/daemon-api.md — Review the updated ordering and concurrency section
- read_file: docs/daemon-api.md — Review the updated event stream sections
- read_file: docs/daemon-api.md — Read the end of the updated event section
- read_file: docs/daemon-api.md — Verify the compatibility version wording
- read_file: docs/daemon-api.md — Verify the interrupt wording
- search_files: at a time|single|main loop|in the order|order the|sequen|serial|overlap|handled them @ docs/daemon-api.md — Verify no remaining global sequential-order claims in the contract
