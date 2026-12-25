# Task Spec: Serve all projects from one supervisor with routed operations, messages and events

## Document Information

| Field | Value |
|-------|-------|
| Feature | Serve all projects from one supervisor with routed operations, messages and events |
| Project | — |
| Task | `20261225151842_serve-all-projects-from-one-supervisor-w` |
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

The daemon today serves every project from one loop: while one project is busy with a long step, another project's operation, owner message or interruption waits behind it, and the single live work-event stream is produced with no concurrency in mind. Once each active project gets its own synchronous worker, the daemon needs one supervisor that keeps serving one API and one event stream for all projects: it must route each request to the project it addresses, answer the global operations itself, keep the daemon lock, and keep every event correctly attributed while several projects work at the same time, without losing any guarantee the daemon's published contract already gives.

**Outcome:** The daemon's supervising part serves every project through one API surface and one live work-event stream. A client operation, an owner message, an answer to a question and an interruption reach the work of the project they address and no other. Global operations — project list, daemon status, project selection and sessions — are answered by the supervising part itself and never wait behind any project's work. The single daemon lock belongs to the daemon for its whole life. While several projects work at once, every event in the shared stream is attributed to the project, release, task and work stage it belongs to. Every existing guarantee of the published contract — version checking, structured errors, ordering within a project, interruption at step boundaries, owner-message preemption, shared question state and live delivery including the state snapshot a new subscriber receives — holds unchanged.

## Product Intent

From the owner's recorded roadmap request for this release: the daemon is a supervisor — one API and one event stream for all projects; client operations, owner messages and interruptions are routed to the thread of the addressed project; global operations (project list, status, project selection, sessions) are served separately; and the API contract's existing guarantees for events, versions, errors, interruption and preemption are preserved while operations of different projects may run simultaneously.

## User Experience

The owner still runs exactly one daemon and clients still talk to one place. A message, an answer to an agent question, or an interruption typed for one project lands in that project and does not disturb the others. Listing projects, reading the daemon status, selecting a project and listing sessions answer straight away even while two projects are busy with long work. The live work stream shows the work of every project as it happens, each event labelled with the project, release, task and stage it belongs to, so a client showing several projects at once never mixes them up. Error messages and protocol-version messages read exactly as they do today.

## Roadmap

—

## Goals

- Serve every project from one daemon API surface and one live work-event stream.
- Route client operations, owner messages, answers and interruptions to the work of the project they address and to no other.
- Answer global operations — project list, daemon status, project selection and sessions — without waiting on any project.
- Keep the single daemon lock with the daemon for its whole life.
- Attribute every delivered event to its project, release, task and work stage while several projects work at once.
- Preserve every existing guarantee of the contract: version checking, structured errors, ordering within a project, interruption at step boundaries, preemption, question state and live delivery.

## Non-Goals

- The documented update of the contract's ordering and concurrency semantics (separate documentation task, judged by review)
- Creating and driving the synchronous per-project workers and the configurable number of simultaneously active projects (separate task of the same release)
- The minimum-version gate for the embedded database library, the per-worker connection discipline and the single checkpointer (separate task of the same release)
- New end-to-end scenarios proving two projects run in parallel (owned by the final task of the release)
- Rewriting the daemon to an asynchronous model or starting a separate daemon per project
- Changing the set of capabilities the daemon offers to clients, or the shapes of its results and errors
- Changing the daemon's direct start, stop and status operations
- Forgel Code, the SDK, the new chat bot and the web interface
- Any automated test that reads a documentation file

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | User messages and all command-line operations are processed inside the daemon; a user message preempts background work after one completed step for any agent, and the chat agent decides where to route the request. | D-140 (also recorded as D-107, D-108, D-109, D-120) |
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | D-138 (also D-112) |
| — | A separate documented daemon API layer exists over the daemon's interaction with clients: operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | D-137 (also D-117, D-124) |
| — | The engine may be changed where that is required to achieve the goal. | D-141 (also D-121) |
| — | Every end-to-end scenario has a deterministic verifiable outcome and state is fully reset between scenarios or related groups, with a reset cost proportionate to the goal. | D-142 (also D-122) |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by reviewing the text. | D-143 (also D-123) |
| — | Any test at any stage runs only through the single internal test-progress wrapper, and the project's own test environment is on an adapter for it. | D-144, D-146 (also D-129, D-131) |

## Functional Requirements

- **FR-1**: The daemon exposes one API surface and one live work-event stream that serve every project; no separate daemon and no per-project API or per-project listener is created for any project.
- **FR-2**: A client addresses any project through the same addressing it uses today, with no project-specific entry point, no separate connection and no reconnect per project.
- **FR-3**: A stream subscription that names no project receives the work events of every project as that work happens; a subscription restricted to one project receives only that project's events.
- **FR-4**: A client operation addressed to a project is carried out by that project's own work: it is never executed by another project's work, and it does not wait for work in progress in another project.
- **FR-5**: Within one project the existing serialization stands: that project's operations and owner messages are handled one at a time in the order they arrive and never overlap each other, while another project's work proceeds at the same time.
- **FR-6**: An owner message addressed to a project preempts only that project's background work, after the step in progress completes, and every other project's work continues and completes unaffected.
- **FR-7**: An interruption naming a running request is taken up by the project that owns that request at the next step boundary, ends only that request, and leaves every other request and every other project running.
- **FR-8**: Questions belong to the project whose agents raised them: the question list shows each project's questions attributed to their project, a list restricted to one project shows only that project's questions, and an answer reaches and unblocks only the project the question belongs to.
- **FR-9**: Global operations — the project list, the daemon status, project selection and the sessions — are answered by the daemon's supervising part itself and are never queued behind any project's work.
- **FR-10**: The answer to a global operation reflects the state at the moment it is served, including projects whose work is in progress at that moment.
- **FR-11**: The single daemon lock is held by the daemon itself for its whole life: a second daemon cannot serve the same home while it lives, project work neither acquires nor releases the lock, and the direct start, stop and status operations behave as before while several projects work.
- **FR-12**: A request that is malformed, names an unknown operation, announces an incompatible contract version, or names an unknown or unavailable project is refused with the existing structured error before any project's work runs, and leaves running work and every project's state unchanged.
- **FR-13**: The existing contract guarantees stay unchanged: the contract version a client announces is checked as before, and the existing result and error shapes and error codes are unchanged.
- **FR-14**: Every event delivered on the stream carries the project it belongs to, together with its release, task and work stage.
- **FR-15**: While several projects work at the same time, events of each project are attributed to that project and are never delivered under another project's identity, even as the projects change task and stage independently.
- **FR-16**: Within one project, events keep the order in which the work happens, with none lost and none duplicated; no order is promised between events of different projects.
- **FR-17**: A subscriber joining while work runs first receives the current state of that work and then the subsequent events; a subscriber that reads slowly or disconnects never delays or stops the work or the stream and never affects another subscriber, whichever project is producing the events.
- **FR-18**: A request addressed to one project that fails or is refused leaves every other project's running work, records and state unchanged.
- **FR-19**: The behaviour a client observes through the API is preserved end to end, so a client that worked against the daemon before projects ran concurrently keeps working unchanged.

## User Stories

- As the owner running one daemon, I want a message or interruption meant for one project to reach that project only, so that two projects working at once never interfere with each other.
- As the owner, I want the project list, the daemon status, project selection and sessions to answer immediately while projects are busy, so that the daemon never looks frozen.
- As a client author, I want one API and one event stream covering every project, with each event labelled by its project, release, task and stage, so that I can show several projects at once without guessing which project an event belongs to.
- As a client author, I want errors, version checks and interruption to behave exactly as the contract documents today, so that my client keeps working after the daemon starts serving projects concurrently.

## Acceptance Criteria

- **AC-1**: One daemon answers operations addressed to two different projects through its single API surface, and no per-project API, per-project listener or per-project daemon exists for either project.
- **AC-2**: A stream subscription with no project restriction delivers the work events of both projects as they happen, while a subscription restricted to one project delivers only that project's events.
- **AC-3**: Review of the change confirms that no project-specific entry point and no per-project daemon were introduced.
- **AC-4**: An operation addressed to one project completes while another project is held in a long-running step, and is never carried out by another project's work.
- **AC-5**: Within one project operations and owner messages are handled one at a time in arrival order and never overlap, while a second project proceeds at the same time.
- **AC-6**: An owner message addressed to one project preempts only that project's background work after the step in progress, while the other project's work completes unaffected.
- **AC-7**: An interruption naming a request running in one project ends that request at the next step boundary while a request running in another project finishes normally.
- **AC-8**: A question raised in one project appears with that project; a list restricted to another project does not contain it; an answer reaches and unblocks only the project the question belongs to.
- **AC-9**: An answer or an interruption sent from a second client is acted on by the addressed project while the daemon keeps serving other clients and projects.
- **AC-10**: Listing projects, reading the daemon status, selecting a project and listing sessions are answered while a project is held in a long-running step.
- **AC-11**: Those answers reflect the current state at the moment they are served, including projects whose work is in progress.
- **AC-12**: The daemon lock stays with the daemon across several working projects: a second daemon cannot serve the same home, project work neither acquires nor releases the lock, and the direct start, stop and status operations behave as before.
- **AC-13**: A malformed request, an unknown operation, an incompatible contract version and a request naming an unknown or unavailable project are refused with the existing structured error codes before any project work runs, leaving running work and every project's state unchanged.
- **AC-14**: Contract version checking, the result and error shapes and the error codes behave exactly as before, and an incompatible version is refused before any project work runs.
- **AC-15**: While two projects work at the same time, every delivered event carries the project it belongs to and no event is delivered under another project's identity.
- **AC-16**: Every delivered event carries its release, task and work stage, and that attribution stays correct while the two projects change task and stage independently.
- **AC-17**: Events of one project arrive in the order the work happens with none lost and none duplicated, and no order is asserted between events of different projects.
- **AC-18**: A subscriber joining while work runs first receives the current state of that work and then the subsequent events; a slow or disconnecting subscriber neither delays the work nor affects another subscriber, for either project.
- **AC-19**: A failing or refused request addressed to one project leaves another project's running work, records and state unchanged.
- **AC-20**: The declared daemon end-to-end scenarios affected by this change — the daemon life cycle and global operations, contract errors, live delivery, questions and answers, and interruption in flight — hold their checked behaviour against the real daemon and fail when that behaviour regresses.

## Work Packages

### 1. One API surface and one event stream for every project
- The daemon exposes one API surface and one live work-event stream that serve every project; no separate daemon and no per-project API or per-project listener is created for any project.
- A client addresses any project through the same addressing it uses today, with no project-specific entry point, no separate connection and no reconnect per project.
- A stream subscription that names no project receives the work events of every project as that work happens; a subscription restricted to one project receives only that project's events.
- One daemon answers operations addressed to two different projects through its single API surface, and no per-project API, per-project listener or per-project daemon exists for either project.
- A stream subscription with no project restriction delivers the work events of both projects as they happen, while a subscription restricted to one project delivers only that project's events.
- Review of the change confirms that no project-specific entry point and no per-project daemon were introduced.

### 2. A project's own work carries its own operations in its own order
- A client operation addressed to a project is carried out by that project's own work: it is never executed by another project's work, and it does not wait for work in progress in another project.
- Within one project the existing serialization stands: that project's operations and owner messages are handled one at a time in the order they arrive and never overlap each other, while another project's work proceeds at the same time.
- A request addressed to one project that fails or is refused leaves every other project's running work, records and state unchanged.
- An operation addressed to one project completes while another project is held in a long-running step, and is never carried out by another project's work.
- Within one project operations and owner messages are handled one at a time in arrival order and never overlap, while a second project proceeds at the same time.
- A failing or refused request addressed to one project leaves another project's running work, records and state unchanged.

### 3. Owner messages, answers and interruptions reach the addressed project
- An owner message addressed to a project preempts only that project's background work, after the step in progress completes, and every other project's work continues and completes unaffected.
- An interruption naming a running request is taken up by the project that owns that request at the next step boundary, ends only that request, and leaves every other request and every other project running.
- Questions belong to the project whose agents raised them: the question list shows each project's questions attributed to their project, a list restricted to one project shows only that project's questions, and an answer reaches and unblocks only the project the question belongs to.
- An owner message addressed to one project preempts only that project's background work after the step in progress, while the other project's work completes unaffected.
- An interruption naming a request running in one project ends that request at the next step boundary while a request running in another project finishes normally.
- A question raised in one project appears with that project; a list restricted to another project does not contain it; an answer reaches and unblocks only the project the question belongs to.
- An answer or an interruption sent from a second client is acted on by the addressed project while the daemon keeps serving other clients and projects.

### 4. Global operations answered by the supervising part
- Global operations — the project list, the daemon status, project selection and the sessions — are answered by the daemon's supervising part itself and are never queued behind any project's work.
- The answer to a global operation reflects the state at the moment it is served, including projects whose work is in progress at that moment.
- Listing projects, reading the daemon status, selecting a project and listing sessions are answered while a project is held in a long-running step.
- Those answers reflect the current state at the moment they are served, including projects whose work is in progress.

### 5. The daemon lock and refusals before any project work
- The single daemon lock is held by the daemon itself for its whole life: a second daemon cannot serve the same home while it lives, project work neither acquires nor releases the lock, and the direct start, stop and status operations behave as before while several projects work.
- A request that is malformed, names an unknown operation, announces an incompatible contract version, or names an unknown or unavailable project is refused with the existing structured error before any project's work runs, and leaves running work and every project's state unchanged.
- The daemon lock stays with the daemon across several working projects: a second daemon cannot serve the same home, project work neither acquires nor releases the lock, and the direct start, stop and status operations behave as before.
- A malformed request, an unknown operation, an incompatible contract version and a request naming an unknown or unavailable project are refused with the existing structured error codes before any project work runs, leaving running work and every project's state unchanged.

### 6. Existing contract guarantees stay intact
- The existing contract guarantees stay unchanged: the contract version a client announces is checked as before, and the existing result and error shapes and error codes are unchanged.
- The behaviour a client observes through the API is preserved end to end, so a client that worked against the daemon before projects ran concurrently keeps working unchanged.
- Contract version checking, the result and error shapes and the error codes behave exactly as before, and an incompatible version is refused before any project work runs.
- The declared daemon end-to-end scenarios affected by this change — the daemon life cycle and global operations, contract errors, live delivery, questions and answers, and interruption in flight — hold their checked behaviour against the real daemon and fail when that behaviour regresses.

### 7. Event attribution and live delivery while projects run concurrently
- Every event delivered on the stream carries the project it belongs to, together with its release, task and work stage.
- While several projects work at the same time, events of each project are attributed to that project and are never delivered under another project's identity, even as the projects change task and stage independently.
- Within one project, events keep the order in which the work happens, with none lost and none duplicated; no order is promised between events of different projects.
- A subscriber joining while work runs first receives the current state of that work and then the subsequent events; a subscriber that reads slowly or disconnects never delays or stops the work or the stream and never affects another subscriber, whichever project is producing the events.
- While two projects work at the same time, every delivered event carries the project it belongs to and no event is delivered under another project's identity.
- Every delivered event carries its release, task and work stage, and that attribution stays correct while the two projects change task and stage independently.
- Events of one project arrive in the order the work happens with none lost and none duplicated, and no order is asserted between events of different projects.
- A subscriber joining while work runs first receives the current state of that work and then the subsequent events; a slow or disconnecting subscriber neither delays the work nor affects another subscriber, for either project.

## End-to-end Scope

—

## Scope Boundaries

- One supervising surface inside the one daemon, exposing one API and one live work-event stream for every project
- Routing of client operations, owner messages, answers to questions and interruptions to the work of the project they address
- Serving the global operations — project list, daemon status, project selection and sessions — in the supervising part itself
- The single daemon lock held by the daemon for its whole life
- Attribution of every event in the shared stream to its project, release, task and work stage while several projects work simultaneously
- Preservation of the existing contract guarantees: protocol version checking, structured error codes, ordering within a project, interruption at step boundaries, owner-message preemption after the step in progress, shared question state, live delivery and the state snapshot a subscriber receives on joining
- Engine-side proof of routing, isolation and preserved guarantees, and the declared daemon end-to-end scenarios whose routed behaviour this change touches
- The documented update of the contract's ordering and concurrency semantics (separate documentation task, judged by review)
- Creating and driving the synchronous per-project workers and the configurable number of simultaneously active projects (separate task of the same release)
- The minimum-version gate for the embedded database library, the per-worker connection discipline and the single checkpointer (separate task of the same release)
- New end-to-end scenarios proving two projects run in parallel (owned by the final task of the release)
- Rewriting the daemon to an asynchronous model or starting a separate daemon per project
- Changing the set of capabilities the daemon offers to clients, or the shapes of its results and errors
- Changing the daemon's direct start, stop and status operations
- Forgel Code, the SDK, the new chat bot and the web interface
- Any automated test that reads a documentation file

## Risks

- A recorded decision states that user messages and command operations are processed inside the daemon's single main loop, while the owner's newer roadmap request for this release introduces per-project synchronous workers under a supervisor. The routing must carry the recorded guarantees — preemption after one completed step for any agent, and the chat agent deciding where the request goes — into the addressed project's work; a single global message handler that acts on another project would contradict that decision.
- Two projects writing through one supervising surface can corrupt shared state if a routing defect lets one project's work mutate another project's records, or lets the supervising part write project state outside that project's own order of work; isolation proof must cover failure and refusal paths, not only the successful path.
- An interruption or owner message arriving exactly while a request is being dispatched can be lost or applied twice unless registration of the running request and routing to the project are handled together; a boundary proof with a controllable step is needed instead of a timing race.
- Event attribution can leak between projects if attribution is derived from a shared 'current work' pointer or from a short-lived reuse of the last attribution; events of two projects working in the same instant must be attributed from the work that produced them.
- A shared stream with several active projects and several subscribers can grow enough to delay the work if delivery is coupled to production; the existing decoupling and bounded per-subscriber queue must keep holding per project.
- The declared end-to-end scenarios may encode assumptions from the single-loop daemon; they must stay green with their checked behaviour intact rather than being weakened to fit the new routing.
- The other tasks of the release — worker threads, storage discipline — may land in a different order; the proof of routing must hold the second project in a controllable step rather than depend on machine speed.
- Running several writers against an old embedded database library carries a documented corruption risk; until the separate minimum-version gate of this release lands, the concurrent write path is unsafe and must not be exercised on an unguarded version.
- The documented ordering and concurrency semantics of the contract are updated by a separate task of the release; if that task is dropped, the published contract text would still describe a single serialized loop.

## Open Questions

- None.

## Assumptions

- The synchronous per-project workers and the configurable number of simultaneously active projects are delivered by another task of the same release; this task assumes the daemon already runs one synchronous worker per active project and changes what the daemon's single public surface does with requests, messages, answers, interruptions and events.
- A request's project is resolved exactly as the contract resolves it today: the project it names, otherwise the project selected in the session it addresses; a request whose project cannot be determined is refused with the existing structured error rather than applied to an arbitrary project.
- Global operations are answered without being placed on any project's order of work, so they never wait for project work and never appear as that project's work.
- Events already carry project, release, task and stage attribution today; the requirement is that this attribution remains present and correct on the shared stream while several projects work at once.
- The daemon's own handling record of a client request continues to belong to the addressed project's record, as it does today.
- The storage-safety work for several concurrent workers — the minimum-version gate, a connection per working project and minimizing concurrent writing and checkpointing — is delivered by another task of the same release and is not re-specified here.
- Behaviour under concurrency is observed by holding one project in a long-running step rather than through machine timing, so the proof is deterministic.
- The existing declared daemon end-to-end scenarios remain valid under the new routing; any that assumed a single active project at a time is kept green rather than narrowed.

## Related Documents

- docs/daemon-api.md
- FORGEL.md
- AGENTS.md
- src/forgel/runtime_model.py
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification: supervising routing of operations, messages, answers and interruptions, global operations served separately, the daemon lock with the daemon, per-event attribution under concurrency, and preservation of existing contract guarantees.
- 1.1.0 — requirements and acceptance criteria grouped into cohesive work packages with integer indices (at most four acceptance criteria per package); implementation details, commands and automated-check references removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
