# Task Spec: Add daemon worker status and stop operations to the engine

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add daemon worker status and stop operations to the engine |
| Project | — |
| Task | `20261218143701_add-daemon-worker-status-and-stop-operat` |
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

The released engine can start its background worker but cannot report whether that worker is running, which installed engine version it runs from, or stop it. The already-shipped Forgel Code installer and its installation checks rely on exactly those two lifecycle operations, so installation and update against the real engine meet an operation the engine does not recognise and fail. The engine, not the shipped client, must satisfy expectations the client already depends on.

**Outcome:** The engine recognises three worker lifecycle operations — start, state and stop — and answers each itself. The state answer says clearly whether a worker is running and, when it is, which installed engine version it runs from. The stop answer ends the worker the engine itself started and reports the outcome. Both succeed with a defined answer when no worker is running, neither starts a worker as a side effect, and neither depends on a running worker to answer. Every other client-facing operation keeps its current processing and answer, the shipped client is not changed, and no documentation is changed.

## Product Intent

One engine owns its background worker end to end. The engine that starts a worker must also report on it and end it, in the same success-or-failure outcome every other client-facing operation gives, so a program that drives the engine — starting from the shipped Forgel Code installer — can query and manage the worker against the real engine instead of against a stand-in that implements operations the real engine lacks (D-106). Worker lifecycle control remains an operation the engine answers itself, not work served by the worker (recorded answer q-8399274988fb, consistent with D-109).

## User Experience

A program driving the engine asks whether a worker runs and which installed engine version it runs from, receives a defined running or not-running answer, and, when a worker runs, asks the engine to stop it and receives the outcome. Asking for state or stop when no worker runs is a normal successful answer rather than an error. With those answers available from the real engine, the shipped Forgel Code installer completes its installation and update flow without meeting an operation the engine cannot perform. A person making the same requests reads a clear statement of whether a worker is running, or of why the request failed.

## Roadmap

—

## Goals

- The engine answers the worker state operation, reporting running or not running and, when running, the installed engine version it runs from.
- The engine answers the worker stop operation by ending its own worker and reporting the outcome, including when no worker runs.
- State and stop are recognized lifecycle operations answered by the engine itself, without relying on a running worker.
- The start operation and every other client-facing operation keep their current behavior and answers.
- No existing behavior is weakened and no documentation is changed.

## Non-Goals

- Changing documentation of any kind.
- Moving the other client-facing operations into the worker's own processing.
- Preempting background work by owner messages and routing them to a chat agent.
- Changing the shipped Forgel Code client, its installer or the expectations it already relies on.
- Changing how a worker is started, or adding new worker options.
- Remote or multi-host worker management.
- Adding automated checks or guards that read documentation.
- Touching recorded product decisions, release pipeline stages, the roadmap or published releases.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-106: The shipped client installer and its installation checks expect the engine to support worker state and stop operations, while the real engine only starts a worker; this is a bug to fix so the shipped installer works with the real engine — the engine is changed, not the client's contract. | User decision log, D-106 (owner's message, item 1) |
| — | D-109: All other client-facing operations are to be processed inside the worker's single loop with the outer interface only forwarding; this task does not pre-empt that for the other operations. | User decision log, D-109 (owner's message, item 3) |
| — | Recorded answer q-8399274988fb 'Start a daemon, lifecycle stays direct': when no worker runs the engine starts one and work continues through it, while starting, stopping and reporting on the worker process itself remain operations the engine answers directly because they control the loop rather than being served by it. | Owner's recorded answer to planner question q-8399274988fb, cited in the plan notes |
| — | D-007: Every client-facing operation is a parameterized operation whose answer may be a single outcome a program can consume; the active project and session handling stay as recorded. | User decision log, D-007 |
| — | D-023: Documentation is text and its correctness is judged by reading it, never by an automated check. | User decision log, D-023 |

## Functional Requirements

- **FR-1**: The engine answers a request for the state of its background worker with an explicit answer that distinguishes a running worker from no worker running.
- **FR-2**: When a worker is running, the state answer identifies the installed engine version the worker runs from, so a calling program can tell which installed engine the live worker belongs to.
- **FR-3**: When no worker is running, the state request still produces a successful, defined answer stating that no worker is running; it is never rejected as an unknown or invalid operation.
- **FR-4**: The state request is read-only: it never starts, stops, restarts or otherwise alters a worker or the work the engine holds, and a running worker remains the same running worker.
- **FR-5**: The engine answers a stop request by ending the background worker it started for its own state and reporting the outcome of that termination.
- **FR-6**: When no worker is running, the stop request succeeds with a defined answer stating that there was nothing to stop; stop is safe to repeat and never starts a worker.
- **FR-7**: Stop affects only the engine's own worker: it never ends another engine instance's worker, an unrelated process, or the process that issued the request.
- **FR-8**: After a successful stop the worker is no longer running, so a later state request reports no worker running and a later start request starts a fresh worker.
- **FR-9**: When the worker cannot be ended, the answer reports a failure with its reason and never reports success.
- **FR-10**: State and stop are answered by the engine itself even when no worker exists or no worker processing is active; they are lifecycle operations of the worker rather than work carried out by it.
- **FR-11**: Neither state nor stop starts a worker; the existing start operation keeps its current behavior of starting or confirming the worker.
- **FR-12**: All three worker lifecycle operations — start, state and stop — are recognized by the engine; none is answered as an unknown operation.
- **FR-13**: Every other client-facing operation keeps its current processing and its current answer unchanged; this change adds only state and stop.
- **FR-14**: Each of the two new operations produces one outcome that a calling program distinguishes as success or failure without reading human wording, naming the operation and giving the failure reason when it fails; a failure completes as a non-success outcome.
- **FR-15**: When the request is made for a person to read, the two operations state in plain words whether the worker runs or why the request failed.

## User Stories

- As the owner installing or updating Forgel Code, I want the real engine to answer whether its background worker runs and to stop that worker, so the shipped installer completes its installation and update flow without meeting an operation the engine does not implement.
- As an operator of the engine, I want a state request to tell me clearly whether a background worker is running and which installed engine version it runs from, so I can tell which installation is live before and after an update.
- As an operator, I want a stop request to end the engine's own worker reliably — including when nothing is running — so a worker is never left running with stale code and the request never harms an unrelated process.
- As a program driving the engine, I want both operations to give one outcome that distinguishes success from failure, so I can branch on the result without interpreting human wording.
- As a developer of the engine, I want only these two lifecycle operations added and answered by the engine itself, so the existing start operation and every other client-facing operation keep behaving exactly as before.

## Acceptance Criteria

- **AC-1**: With no worker running, a state request yields a successful answer stating that no worker is running.
- **AC-2**: With a worker running, a state request yields a successful answer stating that a worker runs and naming the installed engine version it runs from.
- **AC-3**: A state request leaves state untouched: no worker starts when none ran, and a running worker continues as the same worker with its work unaffected.
- **AC-4**: A state request is consumable as one outcome carrying the same success or failure and operation kind as every other client-facing operation, for both the running and the not-running cases.
- **AC-5**: With a worker running, a stop request ends it and reports success, and a following state request reports no worker running.
- **AC-6**: With no worker running, a stop request yields a successful answer stating that nothing was stopped, starts nothing, and can be repeated with the same outcome.
- **AC-7**: A stop request leaves another engine instance's worker and unrelated processes alive, and never ends the process that issued the request.
- **AC-8**: A stop that cannot end the worker yields a failure outcome with its reason and a non-success completion, never a success.
- **AC-9**: State and stop both answer in a state where no worker and no worker processing exists, and a start request after a successful stop starts a fresh worker.
- **AC-10**: Neither state nor stop starts a worker in any state, and the existing start operation behaves as before.
- **AC-11**: The three worker lifecycle operations are all recognized, and none is refused as an unknown operation.
- **AC-12**: Every other client-facing operation produces the same outcome and answer as before this change.
- **AC-13**: The outcomes of state and stop carry success or failure, the operation kind and the failure reason on failure; every failure completes as a non-success outcome.
- **AC-14**: When the request is made for a person to read, state and stop state the worker state or the failure reason in plain words.
- **AC-15**: No documentation is changed by this work.
- **AC-16**: No existing behavior check is removed, skipped or weakened.

## Work Packages

### 1. Worker state
- The engine answers a request for the state of its background worker with an explicit answer that distinguishes a running worker from no worker running.
- When a worker is running, the state answer identifies the installed engine version the worker runs from, so a calling program can tell which installed engine the live worker belongs to.
- When no worker is running, the state request still produces a successful, defined answer stating that no worker is running; it is never rejected as an unknown or invalid operation.
- The state request is read-only: it never starts, stops, restarts or otherwise alters a worker or the work the engine holds, and a running worker remains the same running worker.
- With no worker running, a state request yields a successful answer stating that no worker is running.
- With a worker running, a state request yields a successful answer stating that a worker runs and naming the installed engine version it runs from.
- A state request leaves state untouched: no worker starts when none ran, and a running worker continues as the same worker with its work unaffected.
- A state request is consumable as one outcome carrying the same success or failure and operation kind as every other client-facing operation, for both the running and the not-running cases.

### 2. Worker stop
- The engine answers a stop request by ending the background worker it started for its own state and reporting the outcome of that termination.
- When no worker is running, the stop request succeeds with a defined answer stating that there was nothing to stop; stop is safe to repeat and never starts a worker.
- Stop affects only the engine's own worker: it never ends another engine instance's worker, an unrelated process, or the process that issued the request.
- After a successful stop the worker is no longer running, so a later state request reports no worker running and a later start request starts a fresh worker.
- When the worker cannot be ended, the answer reports a failure with its reason and never reports success.
- With a worker running, a stop request ends it and reports success, and a following state request reports no worker running.
- With no worker running, a stop request yields a successful answer stating that nothing was stopped, starts nothing, and can be repeated with the same outcome.
- A stop request leaves another engine instance's worker and unrelated processes alive, and never ends the process that issued the request.
- A stop that cannot end the worker yields a failure outcome with its reason and a non-success completion, never a success.

### 3. Direct lifecycle and preservation
- State and stop are answered by the engine itself even when no worker exists or no worker processing is active; they are lifecycle operations of the worker rather than work carried out by it.
- Neither state nor stop starts a worker; the existing start operation keeps its current behavior of starting or confirming the worker.
- All three worker lifecycle operations — start, state and stop — are recognized by the engine; none is answered as an unknown operation.
- Every other client-facing operation keeps its current processing and its current answer unchanged; this change adds only state and stop.
- State and stop both answer in a state where no worker and no worker processing exists, and a start request after a successful stop starts a fresh worker.
- Neither state nor stop starts a worker in any state, and the existing start operation behaves as before.
- The three worker lifecycle operations are all recognized, and none is refused as an unknown operation.
- Every other client-facing operation produces the same outcome and answer as before this change.

### 4. Outcome clarity and change hygiene
- Each of the two new operations produces one outcome that a calling program distinguishes as success or failure without reading human wording, naming the operation and giving the failure reason when it fails; a failure completes as a non-success outcome.
- When the request is made for a person to read, the two operations state in plain words whether the worker runs or why the request failed.
- The outcomes of state and stop carry success or failure, the operation kind and the failure reason on failure; every failure completes as a non-success outcome.
- When the request is made for a person to read, state and stop state the worker state or the failure reason in plain words.
- No documentation is changed by this work.
- No existing behavior check is removed, skipped or weakened.

## End-to-end Scope

—

## Scope Boundaries

- Reporting the state of the engine's background worker: running or not running, and, when running, which installed engine version it runs from.
- Stopping the worker the engine itself started and reporting the outcome of the stop.
- Defined, successful answers for both operations when no worker is running, with stop safe to repeat.
- Keeping state and stop as lifecycle operations answered by the engine itself rather than work served by the worker.
- Answer forms consistent with the success-or-failure outcome every other client-facing operation already gives.
- Preserving the existing start operation and the processing and answers of every other client-facing operation.
- Changing documentation of any kind.
- Moving the other client-facing operations into the worker's own processing.
- Preempting background work by owner messages and routing them to a chat agent.
- Changing the shipped Forgel Code client, its installer or the expectations it already relies on.
- Changing how a worker is started, or adding new worker options.
- Remote or multi-host worker management.
- Adding automated checks or guards that read documentation.
- Touching recorded product decisions, release pipeline stages, the roadmap or published releases.

## Risks

- A worker that stopped without clearing its recorded state could make the state answer describe a worker that no longer exists or make stop fail; the answer must follow what is actually running.
- A stop request could end an unrelated process if ownership is not established; stop must affect only the engine's own worker and never the requester or another engine instance.
- A worker started before this change may not carry its installed engine version, so the state answer may not be able to name it; it must still report the worker as running and mark the version unknown.
- Stopping a worker while it is in the middle of engine work can leave partial state or a stale mark of activity; the engine must remain able to start a fresh worker afterwards.
- Because moving the other client-facing operations into the worker's own processing is a separate task, an answer that depended on a running worker would contradict the recorded decision and would not answer when no worker exists.
- The shipped client's expectations live outside this change; if the engine's words or outcomes for worker state and stop differ from what the shipped client consumes, the mismatch appears only in the later real run.

## Open Questions

- None.

## Assumptions

- A worker is the engine's own background worker; the engine recognizes its own worker through recorded ownership rather than by scanning arbitrary processes.
- Reporting the installed engine version means the identity and version the worker recorded when it started; recording is added when a worker starts if it is not already present, and a worker started before this change may report an unknown version while still being reported as running.
- State with no worker and stop with no worker are successful answers, not errors.
- Stop ends the worker's running process and reports success only once the worker is actually no longer running.
- The outcome a calling program consumes is the same success-or-failure outcome every other client-facing operation already gives.
- Verification of the shipped client against the installed real engine is a later step assigned by the plan; this task's outcome is judged at its own level, so no end-to-end run is claimed here.
- The plan's order — these operations first, then moving the other operations into the worker, then the real run, then a documentation task — is intentional and is not shortened by this task.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md
- environment.yaml

## Revision History

- 1.0.0 — initial specification for the task that adds the engine's worker state and stop lifecycle operations.
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages of at most four acceptance criteria each, and restated every field without implementation detail.
- 1.2.0 — gave every work package an explicit title and kept requirements and acceptance consistent with the work packages.
- 1.3.0 — restated the documentation rule so documentation correctness is judged by review and no automated documentation check is required anywhere.
