# Task Spec: Deliver the documented, versioned daemon API contract and serve all client operations through it

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver the documented, versioned daemon API contract and serve all client operations through it |
| Project | — |
| Task | `20261220111927_deliver-the-documented-versioned-daemon-` |
| Plan | `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T11:19:27+00:00 |
| Source | Plan `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine serves its clients through an informal command surface whose behaviour lives only in engine code: no third party can build a client, and no client is bound to a stable protocol. This task turns that interaction into one documented, versioned daemon API contract and makes the daemon the place where every client operation is served through it, so a client author works from the contract alone and existing clients keep the behaviour they have today.

**Outcome:** The engine publishes one standalone documented daemon API contract with a protocol compatibility version, defining its client operations and their results, structured failure outcomes, the live event stream, user questions and answers and interruption. Every client operation is served by the daemon and returns one structured result with the same client-visible outcome as before. A client operation invoked while no daemon is running starts a daemon first and completes through it, while starting, stopping and checking the daemon's status stay direct command-line operations. An incompatible protocol version is reported as a structured mismatch instead of failing obscurely. This task's evidence is the engine's own tests together with review of the contract text; the real end-to-end verification of these behaviours against a real running daemon is delivered and proven by the release's separate end-to-end verification task that runs later in the same release, not by this task.

## Product Intent

Forgel exposes one stable, documented daemon API as the single surface every client builds on: the interactive terminal client, an SDK package and a standalone Telegram bot (the latter two in later releases). Clients stop depending on the engine command line and its text output and speak a versioned protocol, while the daemon keeps ownership of its own start, stop and status.

## User Experience

The owner starts, stops and checks the daemon as direct command-line operations. A client author reads the published contract alone and can implement a working client: reaching the daemon, sending a message, reading results, answering questions, interrupting a call and inspecting projects, tasks and releases. Anyone using an existing client sees the same results and the same readable output as before, and an operation issued while no daemon is running simply works because a daemon is started for it. A client and daemon whose protocol versions do not match learn about it in plain terms rather than seeing an obscure failure.

## Roadmap

—

## Goals

- One documented daemon API contract exists that a client author can implement a client from without reading the engine's implementation.
- The contract defines client operations and their results, structured failure outcomes, the live event stream, questions and answers, interruption and protocol compatibility versioning.
- Incompatible protocol versions between client and daemon are reported clearly instead of failing obscurely.
- Every client operation is served by the daemon and returns the same client-visible outcome as before.
- A client operation invoked with no daemon running starts a daemon and completes through it; a running daemon serves the operation and no second daemon is started.
- Starting, stopping and checking the daemon's status remain direct command-line operations.

## Non-Goals

- Any change in the Forgel Code project; Forgel Code moves onto the SDK in a later release.
- Delivering the SDK in its own new project, the new Telegram bot in its own new project, or rewriting Forgel Code on the SDK.
- Removing the legacy built-in Telegram bot from the engine.
- Delivering the serving behaviour of the live event stream, of user questions and answers, or of interruption beyond documenting them in the contract and serving the client operations this task covers.
- Real end-to-end verification of the served client operations and of an incompatible protocol version against a real running daemon: this task claims no end-to-end scenario of its own, because the scenario that reports an unsupported protocol version is created only by the later end-to-end verification task of this release. The real end-to-end verification of that behaviour is delivered and proven by that later task, not by this one.
- Adding a web interface, another message delivery transport beside the one the contract defines, or any further client surface.
- Introducing a repeat counter or hard limit that interrupts the development cycle.
- Changes to the release, planning, review or test-progress process.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A client operation invoked while no daemon is running starts a daemon first and completes through it; the daemon's own start, stop and status stay direct command-line operations. | Recorded owner answer q-8399274988fb, cited in the task intent and the release plan notes |
| — | D-111 / D-117 / D-124: a separate documented daemon API layer is created from the current client–engine interaction, covering operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | docs/program/decisions.md, owner message on the client–daemon interaction refactor, item 2 |
| — | D-112: the daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | docs/program/decisions.md, owner message item 2 |
| — | D-118 / D-127: the machine-readable parameterised command surface is no longer the client's entry point; client operations go through the daemon API and the SDK, and the command line keeps the daemon's life-cycle operations. | docs/program/decisions.md, owner message items 2 and 4 |
| — | D-109 / D-120: user messages and all commands are processed inside the daemon and the command interface only forwards the call; this task builds on that surface rather than reverting it. | docs/program/decisions.md, owner message item 3 |
| — | D-106: the engine must support the daemon life-cycle operations the shipped installer expects, so start, stop and status work against the real engine. | docs/program/decisions.md, owner message item 1 |
| — | D-123: automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | docs/program/decisions.md, owner rule on documentation tests |
| — | D-122: every end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or scenario groups with a reset cost proportionate to the goal. | docs/program/decisions.md, owner message introducing the binding e2e rules |

## Functional Requirements

- **FR-1**: The engine publishes a standalone documented contract for its daemon API from which a client author can implement a client without reading the engine's implementation; the contract covers how a client reaches the daemon, the operations a client can invoke with their parameters and results, the structured failure outcomes, the live event stream, user questions and answers, interruption of a call in flight, and the protocol compatibility version.
- **FR-2**: The contract defines one protocol compatibility version for this daemon: every call a client makes and every answer the daemon returns names the version they speak; a call naming a missing or unsupported version is refused with a structured version-mismatch failure that names the version the call carried and the versions the daemon supports, and a client receiving an answer naming a version it does not support reports the same mismatch to its caller instead of interpreting that answer.
- **FR-3**: A protocol version is introduced or withdrawn only by changing the documented contract and the daemon together, and an extension made after a version is published is issued as a new version rather than added to the published one.
- **FR-4**: Every client operation returns one structured result whose success or failure is stated by a dedicated success indication, accompanied by the human-readable rendering of the outcome; a client never has to parse free-form text to learn whether an operation succeeded or why it failed.
- **FR-5**: Every refused, malformed or failed outcome is a structured failure carrying a stable failure category and a human-readable message, covering an unsupported or missing protocol version, a malformed call, an unknown operation, invalid parameters, an operation that ran and did not succeed, an interrupted call and an internal failure; a failure is never reported as a silent or partial success.
- **FR-6**: A refused, malformed or failed call leaves the daemon undisturbed: the daemon keeps running and answers a following valid call with its normal result.
- **FR-7**: Every client operation available to clients today is served by the daemon and returns the same client-visible outcome as before — the same results, the same human-readable rendering, and the same behaviour for unknown operations and invalid parameters — so the behaviour of existing clients is unchanged.
- **FR-8**: A client operation invoked while no daemon is running starts a daemon first and completes through it; when a daemon is already running, that daemon serves the operation and no second daemon is started.
- **FR-9**: Starting, stopping and asking the status of the daemon remain direct command-line operations of the engine and are not served through the daemon API, while every client operation works through the daemon.

## User Stories

- As a client author, I want a standalone published contract of the daemon API, so that I can implement a client without reading the engine's implementation.
- As a client, I want every operation to return a structured result and a stable failure category, so that I never have to parse readable text to know what happened.
- As a client, I want an operation issued while no daemon is running to start a daemon and complete through it, so that the user never has to prepare the daemon by hand.
- As the owner, I want starting, stopping and checking the daemon to stay direct command-line operations, so that the daemon's own life cycle is never mediated by a client.
- As a user of an existing client, I want the same results and the same readable output as before, so that moving client operations onto the daemon API changes nothing for me.
- As a client or daemon operator, I want an incompatible protocol version reported as a clear mismatch, so that I learn what must change instead of facing an obscure failure.

## Acceptance Criteria

- **AC-1**: Review: the published contract, read on its own, defines how a client reaches the daemon, every client operation with its parameters and result, every structured failure category, the live event stream, questions and answers, interruption and the protocol compatibility version, and states what a client may rely on without reading the engine's implementation.
- **AC-2**: Review: the contract states that a version is introduced or withdrawn only by changing the contract and the daemon together, and that an extension after publication is issued as a new version.
- **AC-3**: A call naming a missing or unsupported protocol version is refused with a structured version-mismatch failure that names the version the call carried and the versions the daemon supports, and the daemon keeps serving afterwards.
- **AC-4**: A client that receives an answer naming a version it does not support reports the mismatch to its caller and treats no part of that answer as a valid result.
- **AC-5**: Each failure category the contract documents is produced by the daemon for the corresponding situation and reported through the structured failure outcome with that same category.
- **AC-6**: Success is distinguishable from failure by the dedicated success indication alone for every client operation, and the human-readable rendering accompanies each structured result.
- **AC-7**: After a malformed call, an unknown operation, an invalid parameter and an operation that ran and did not succeed, the same running daemon answers a following valid call with a normal successful result and is still running.
- **AC-8**: For every client operation in the contract, invoking it against a running daemon yields the same structured result, the same human-readable rendering and the same behaviour on unknown operations and invalid parameters as the client surface yielded before this change.
- **AC-9**: A client operation invoked with no daemon running starts a daemon and completes through it; invoked with a daemon already running it completes through that daemon and leaves exactly one daemon running.
- **AC-10**: Starting, stopping and asking the status of the daemon remain possible as direct command-line operations, and the contract offers no operation for them.

## Work Packages

### 1. Documented contract and protocol compatibility version
- The engine publishes a standalone documented contract for its daemon API from which a client author can implement a client without reading the engine's implementation; the contract covers how a client reaches the daemon, the operations a client can invoke with their parameters and results, the structured failure outcomes, the live event stream, user questions and answers, interruption of a call in flight, and the protocol compatibility version.
- The contract defines one protocol compatibility version for this daemon: every call a client makes and every answer the daemon returns names the version they speak; a call naming a missing or unsupported version is refused with a structured version-mismatch failure that names the version the call carried and the versions the daemon supports, and a client receiving an answer naming a version it does not support reports the same mismatch to its caller instead of interpreting that answer.
- A protocol version is introduced or withdrawn only by changing the documented contract and the daemon together, and an extension made after a version is published is issued as a new version rather than added to the published one.
- Review: the published contract, read on its own, defines how a client reaches the daemon, every client operation with its parameters and result, every structured failure category, the live event stream, questions and answers, interruption and the protocol compatibility version, and states what a client may rely on without reading the engine's implementation.
- Review: the contract states that a version is introduced or withdrawn only by changing the contract and the daemon together, and that an extension after publication is issued as a new version.
- A call naming a missing or unsupported protocol version is refused with a structured version-mismatch failure that names the version the call carried and the versions the daemon supports, and the daemon keeps serving afterwards.
- A client that receives an answer naming a version it does not support reports the mismatch to its caller and treats no part of that answer as a valid result.

### 2. Structured results and failure outcomes
- Every client operation returns one structured result whose success or failure is stated by a dedicated success indication, accompanied by the human-readable rendering of the outcome; a client never has to parse free-form text to learn whether an operation succeeded or why it failed.
- Every refused, malformed or failed outcome is a structured failure carrying a stable failure category and a human-readable message, covering an unsupported or missing protocol version, a malformed call, an unknown operation, invalid parameters, an operation that ran and did not succeed, an interrupted call and an internal failure; a failure is never reported as a silent or partial success.
- A refused, malformed or failed call leaves the daemon undisturbed: the daemon keeps running and answers a following valid call with its normal result.
- Each failure category the contract documents is produced by the daemon for the corresponding situation and reported through the structured failure outcome with that same category.
- Success is distinguishable from failure by the dedicated success indication alone for every client operation, and the human-readable rendering accompanies each structured result.
- After a malformed call, an unknown operation, an invalid parameter and an operation that ran and did not succeed, the same running daemon answers a following valid call with a normal successful result and is still running.

### 3. Client operations served by the daemon and the daemon's own life cycle
- Every client operation available to clients today is served by the daemon and returns the same client-visible outcome as before — the same results, the same human-readable rendering, and the same behaviour for unknown operations and invalid parameters — so the behaviour of existing clients is unchanged.
- A client operation invoked while no daemon is running starts a daemon first and completes through it; when a daemon is already running, that daemon serves the operation and no second daemon is started.
- Starting, stopping and asking the status of the daemon remain direct command-line operations of the engine and are not served through the daemon API, while every client operation works through the daemon.
- For every client operation in the contract, invoking it against a running daemon yields the same structured result, the same human-readable rendering and the same behaviour on unknown operations and invalid parameters as the client surface yielded before this change.
- A client operation invoked with no daemon running starts a daemon and completes through it; invoked with a daemon already running it completes through that daemon and leaves exactly one daemon running.
- Starting, stopping and asking the status of the daemon remain possible as direct command-line operations, and the contract offers no operation for them.

## End-to-end Scope

—

## Scope Boundaries

- One documented, versioned contract for the daemon API: how a client reaches the daemon, the client operations with their parameters and results, structured failure outcomes, the live event stream, user questions and answers, interruption of a call in flight, and the protocol compatibility version.
- Serving every client operation by the daemon, returning one structured result together with the human-readable rendering of the outcome.
- Structured failure outcomes with stable categories for a version mismatch, a malformed call, an unknown operation, invalid parameters, an operation that ran and did not succeed, an interrupted call and an internal failure.
- Starting a daemon from a client operation when none is running and completing that operation through it, while reusing a daemon that is already running.
- Keeping the daemon's start, stop and status as direct command-line operations outside the daemon API.
- Preserving the existing client-visible behaviour of every client operation.
- Any change in the Forgel Code project; Forgel Code moves onto the SDK in a later release.
- Delivering the SDK in its own new project, the new Telegram bot in its own new project, or rewriting Forgel Code on the SDK.
- Removing the legacy built-in Telegram bot from the engine.
- Delivering the serving behaviour of the live event stream, of user questions and answers, or of interruption beyond documenting them in the contract and serving the client operations this task covers.
- Real end-to-end verification of the served client operations and of an incompatible protocol version against a real running daemon: this task claims no end-to-end scenario of its own, because the scenario that reports an unsupported protocol version is created only by the later end-to-end verification task of this release. The real end-to-end verification of that behaviour is delivered and proven by that later task, not by this one.
- Adding a web interface, another message delivery transport beside the one the contract defines, or any further client surface.
- Introducing a repeat counter or hard limit that interrupts the development cycle.
- Changes to the release, planning, review or test-progress process.

## Risks

- The contract must express every capability clients rely on today; a missing operation would leave a client with no supported route through the daemon and defeat the purpose of the contract.
- Protocol versioning must be enforced from the first published version, otherwise contract, daemon and future clients drift silently.
- The contract documents the live event stream, questions and answers and interruption while their serving behaviour arrives through sibling tasks of the same release; documented surface and delivered behaviour can drift if they are not kept consistent.
- This task overlaps with other in-flight daemon work (single command surface, step-level preemption, live progress, agent questions), so designing the contract without accounting for it risks rework.
- Because documentation cannot be checked by automated means, the completeness and accuracy of the contract depend on review; a vague contract would still pass every automated check.
- Serving every client operation through the daemon changes the path all existing clients use at once; an incomplete migration leaves part of the client surface behaving differently from the contract.
- The real end-to-end verification of the served client operations and of an incompatible protocol version against a running daemon happens only in the release's later end-to-end verification task, so a serving defect that the engine's own tests miss surfaces there rather than here; this task cannot satisfy an end-to-end criterion on its own and does not claim one.
- End-to-end runs with full state resets can lengthen the suite; the reset cost must stay proportionate to the goal, and that cost is borne by the release's end-to-end verification task.

## Open Questions

- None.

## Assumptions

- The engine already has a daemon that handles commands, and this task formalises that interaction into the documented, versioned contract; the contract is derived from the existing client–engine interaction rather than from a new design.
- A client process on the same machine can reach the running daemon, and the contract states deterministically how a client reaches it for a given engine installation.
- The set of client operations is the set clients can invoke today; no new client capability is invented here.
- The live event stream, questions and answers and interruption appear in the contract as part of the documented protocol surface while their serving behaviour arrives through sibling tasks of the same release; this task is responsible for the contract text and for serving the client operations it covers.
- The contract is prose documentation of a stable interface, judged by reading it, with no automated check that reads the contract text.
- Existing client-visible behaviour means the same structured results, the same readable rendering and the same handling of unknown operations and invalid parameters as before this change.
- The evidence this task can produce on its own is the engine's own tests against a locally started daemon plus review of the contract; the real end-to-end verification of the served client operations and of an incompatible protocol version against a running daemon is delivered by the release's separate end-to-end verification task and is proven there, so this task runs and claims no end-to-end scenario.

## Related Documents

- docs/daemon-api.md
- docs/program/decisions.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — rewritten after the review defect: the specification now states functional requirements, acceptance criteria, constraints, user decisions and assumptions for the documented, versioned daemon API contract and for serving all client operations through the daemon; the previous version carried no requirement or acceptance text.
- 1.1.0 — work packages split so each covers at most four acceptance criteria with every index used exactly once; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; no test command or automated check retained.
- 1.2.0 — every work package given an explicit title.
- 1.3.0 — remaining implementation wording removed: the transport-related non-goal now speaks of another message delivery transport, and the risk about a missing operation no longer names an implementation route.
- 1.4.0 — removed the contradiction reported by the release review: no requirement or acceptance criterion now demands real end-to-end verification evidence from this task, and no end-to-end command or scenario is declared or implied. The real end-to-end verification of the served client operations and of an incompatible protocol version against a running daemon is stated explicitly as delivered and proven by the release's separate end-to-end verification task, later in the same release. Acceptance is judged by the engine's own tests and by review of the contract; the contract's content, the structured results and failure outcomes, protocol compatibility versioning and the recorded owner answer q-8399274988fb are unchanged.
- 1.5.0 — work packages carry explicit titles and integer requirement and acceptance indices; acceptance criteria are stated as observable outcomes; no test command or automated check is included.
