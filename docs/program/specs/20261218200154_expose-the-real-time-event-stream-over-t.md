# Task Spec: Expose the real-time event stream over the daemon API

## Document Information

| Field | Value |
|-------|-------|
| Feature | Expose the real-time event stream over the daemon API |
| Project | — |
| Task | `20261218200154_expose-the-real-time-event-stream-over-t` |
| Plan | `20261218194220_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T20:01:55+00:00 |
| Source | Plan `20261218194220_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The daemon serves client operations but exposes no live surface: a client that asks for an operation learns nothing until the operation returns, so an interactive client cannot show streamed model output, agent actions or runtime status and stage transitions while work is in flight. This task gives the daemon a real-time event stream that a subscribed client receives as events occur, correlated to the operation that produced them, ordered and resumable after a disconnect, observed against a real running daemon in the declared daemon API contract end-to-end check, and defined as part of the documented daemon API contract.

**Outcome:** A client connected to the running daemon can subscribe once and, without asking again, receive events while operations run: streamed model output, agent actions as they begin and end with their outcome, runtime status and stage transitions, and the completion or failure of an operation. Every event is attributable to the operation that caused it and the stream is ordered so a subscriber can tell that an event was missed or delivered twice; a subscriber that lost its connection can continue from how far it got and receive what it missed while that is still available, or is told explicitly that it is not. The stream is described in the documented daemon API contract, obeys the same protocol versioning as the rest of it, and is observed delivering live events to a real subscribed client against a real running daemon in the declared end-to-end check of the daemon API contract. Subscribing changes nothing about the operations themselves, and starting, stopping and checking the status of the daemon remain direct operations of its own life cycle.

## Product Intent

Forgel exposes one stable, documented daemon API as the single surface every client builds on — the interactive terminal client Forgel Code, an SDK package and a standalone Telegram bot. Clients stop depending on the engine's command line and its text output and instead speak a versioned protocol with streaming, questions and interruption. This task delivers the engine side of that streaming surface; rendering the events is later client work.

## User Experience

A client connected to the daemon sees work as it happens rather than after it finishes: model output arrives in pieces as it is produced, agent actions appear as they start and end with their result, and task and release status changes appear when they occur — all without the client asking again. If the connection drops and comes back, the client continues from where it was instead of losing what happened meanwhile; if it fell too far behind it is told so rather than silently missing events. A client author working only from the documented contract can implement such a subscriber. An owner running the daemon directly sees no change in what operations return, and starting, stopping and checking the daemon stay direct operations of its life cycle.

## Roadmap

—

## Goals

- A client can subscribe once to the running daemon and receive live events for running and later operations without asking again.
- The stream carries streamed model output, agent actions with their outcome, runtime status and stage transitions, and operation completion or failure.
- Events are correlated to the operation that produced them and ordered so a subscriber can detect a missed or duplicated event.
- A subscriber can continue after a disconnect from how far it got, receives what it missed while available, and is told explicitly when it cannot.
- Subscribing, disconnecting or falling behind never changes or delays the daemon's work.
- The live stream is observed against a real running daemon with a real subscribed client in the declared end-to-end check of the daemon API contract.
- The stream is part of the documented, versioned daemon API contract and is verified by review of that contract.
- All behaviour clients rely on today, and the direct operations of the daemon's own life cycle, stay unchanged.

## Non-Goals

- Rendering the events in Forgel Code; the client side is later release work
- The SDK package and the replacement Telegram bot
- Delivering events to anything other than a locally connected client
- Retaining the whole event history indefinitely; only a bounded recent history supporting detection of missed events and continuation is needed
- A subscription or filtering model beyond subscribing to the daemon's stream
- Changing the results or errors of any existing operation
- Moving the start, stop or status of the daemon into the client-facing API

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-111: A separate documented daemon API layer is created from the current client-engine interaction implementation, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | User decision log, owner message item 2 (2026-12-18) |
| — | D-112: The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | User decision log, owner message item 2 (2026-12-18) |
| — | D-110: The built-in Telegram bot in the engine is legacy and must be removed; it will be replaced by a new bot living in its own separate repository. | User decision log, owner message item 1 (2026-12-18) |
| — | D-066: The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | User decision log, owner message item 1 (2026-12-13) |
| — | D-070: The client must show a persistent, live-updating indicator of the current action while a request is processed so it never looks frozen. | User decision log, owner message item 5 (2026-12-13) |
| — | D-039: The client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | User decision log, owner remarks on Forgel Code (item 3) |
| — | D-109: All other commands that currently go through the command-line interface must also live in one thread inside the daemon: all direct processing happens inside the daemon's main loop, and the command interface only forwards the call to it. | User decision log, owner message item 3 |
| — | D-071: Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | User decision log (D-071, with D-019, D-020, D-051) |
| — | Planner's recorded owner answer: client operations are served by the daemon's loop, a missing daemon is started first, and starting, stopping and reporting on the daemon stay direct command-line operations. | Plan notes of this release, recorded owner answer to question q-8399274988fb |

## Functional Requirements

- **FR-1**: A client connected to a running daemon can subscribe to the daemon's live event stream, and from the moment the subscription is accepted it receives events as they occur, without asking again for updates.
- **FR-2**: While an operation is in flight, the daemon delivers to each subscribed client, as they happen and in the order they happen, streamed model output, the agent actions as they begin and as they end with their outcome, runtime status and stage transitions such as a task status change or a release stage change, and the completion or failure of the operation.
- **FR-3**: One subscription stays valid across successive operations, so a subscriber keeps receiving events for later work without subscribing again for each operation.
- **FR-4**: Every event identifies the operation it belongs to, so events of two operations overlapping in time can be told apart and each followed separately; an event belonging to no in-flight operation identifies the runtime transition it reports.
- **FR-5**: The stream is ordered so that a subscriber can tell from it that an event was missed and that an event was delivered twice.
- **FR-6**: A subscriber that reconnects stating how far it got receives the events after that point in their original order and nothing it had already received; a subscriber that subscribes without stating a point receives events from the moment its subscription is accepted.
- **FR-7**: The daemon records its stream while no subscriber is connected, so a subscriber that was disconnected while work happened can still receive what it missed as long as that continuation can be served; when the requested continuation cannot be served, the daemon tells the subscriber so explicitly instead of presenting an empty or partial continuation as the full record.
- **FR-8**: A subscriber that consumes events too slowly to keep up never stalls or slows the daemon's work and is told that it lost its place; a subscriber that simply disconnects never disturbs the operation it was observing.
- **FR-9**: A failed operation reports its failure on the stream, and the stream contains no event for an action or transition that did not actually occur.
- **FR-10**: The real-time event stream is part of the documented daemon API contract, which describes how a client subscribes, the kinds of events the stream carries, the ordering the stream provides, how a subscriber continues after a disconnect, and what a subscriber is told when continuation is impossible — enough for a client author to implement a subscriber from the document alone.
- **FR-11**: The stream obeys the same protocol versioning as the rest of the daemon API: a client whose protocol version the daemon does not support is told clearly and explicitly that the versions are incompatible and never receives an empty or partial stream presented as success.
- **FR-12**: Behaviour clients rely on today is unchanged: operations unrelated to the stream return the same results and errors as before, subscribing to or ignoring the stream makes no difference to any operation, and starting, stopping and checking the status of the daemon remain direct operations of its own life cycle rather than client operations served through the API.

## User Stories

- As a client author, I want to subscribe once to a running daemon and receive events as work happens, so that my client shows live progress instead of waiting for an operation to return.
- As a client author, I want each event to tell me which operation it belongs to, so that I can follow one operation when several overlap.
- As a client author, I want to continue from how far I got after a dropped connection, so that nothing that happened meanwhile is silently lost.
- As an owner, I want a client that falls behind or disconnects not to disturb the work the daemon is doing, so that observing work never changes its outcome.
- As a third-party client author, I want the stream described in the documented daemon API contract together with its versioning behaviour, so that I can implement a subscriber without reading engine code.

## Acceptance Criteria

- **AC-1**: Against a running daemon, a subscribed client receives streamed model output, agent action events as they begin and end with their outcome, runtime status and stage transition events, and the completion or failure of the operation while it runs, without issuing repeated requests to fetch them.
- **AC-2**: Every delivered event names the operation it belongs to, the events of two overlapping operations are separable by that identification, and each subscriber receives an event exactly once.
- **AC-3**: One subscription keeps delivering events over several successive operations without resubscribing, and a client that disconnects mid-operation leaves that operation's result unchanged.
- **AC-4**: A subscriber can detect from the delivered stream that an event was missed and that an event was delivered twice.
- **AC-5**: A subscriber that reconnects stating how far it got receives exactly the events after that point in their original order and nothing already received; a request for a continuation that cannot be served is answered with an explicit statement that it cannot be served.
- **AC-6**: A subscriber that consumes too slowly does not stall or slow the daemon's work and is told it lost its place; work that ran while no client was connected completes with the same result and its stream contains no event for an action or transition that did not occur; a failed operation's failure is visible on the stream.
- **AC-7**: Review of the documented daemon API contract confirms it describes subscribing, the event kinds, the ordering the stream provides, continuation after a disconnect and the incompatible-version outcome sufficiently for a client author to implement a subscriber without reading engine code.
- **AC-8**: A client whose protocol version the daemon does not support is told explicitly that the versions are incompatible when it subscribes, and receives no empty or partial stream presented as success.
- **AC-9**: Against a real running daemon, a real subscribed client receives the progress of work as streamed events while the work happens, without asking again, as observed in the declared end-to-end check of the daemon API contract.
- **AC-10**: Operations unrelated to the stream return the same results and errors as before, subscribing or not subscribing makes no difference to any operation, and starting, stopping and checking the status of the daemon remain direct operations of its own life cycle.

## Work Packages

### 1. Live delivery of events to a subscribed client
- A client connected to a running daemon can subscribe to the daemon's live event stream, and from the moment the subscription is accepted it receives events as they occur, without asking again for updates.
- While an operation is in flight, the daemon delivers to each subscribed client, as they happen and in the order they happen, streamed model output, the agent actions as they begin and as they end with their outcome, runtime status and stage transitions such as a task status change or a release stage change, and the completion or failure of the operation.
- One subscription stays valid across successive operations, so a subscriber keeps receiving events for later work without subscribing again for each operation.
- Every event identifies the operation it belongs to, so events of two operations overlapping in time can be told apart and each followed separately; an event belonging to no in-flight operation identifies the runtime transition it reports.
- Against a running daemon, a subscribed client receives streamed model output, agent action events as they begin and end with their outcome, runtime status and stage transition events, and the completion or failure of the operation while it runs, without issuing repeated requests to fetch them.
- Every delivered event names the operation it belongs to, the events of two overlapping operations are separable by that identification, and each subscriber receives an event exactly once.
- One subscription keeps delivering events over several successive operations without resubscribing, and a client that disconnects mid-operation leaves that operation's result unchanged.

### 2. Ordering, continuation and robustness of the stream
- The stream is ordered so that a subscriber can tell from it that an event was missed and that an event was delivered twice.
- A subscriber that reconnects stating how far it got receives the events after that point in their original order and nothing it had already received; a subscriber that subscribes without stating a point receives events from the moment its subscription is accepted.
- The daemon records its stream while no subscriber is connected, so a subscriber that was disconnected while work happened can still receive what it missed as long as that continuation can be served; when the requested continuation cannot be served, the daemon tells the subscriber so explicitly instead of presenting an empty or partial continuation as the full record.
- A subscriber that consumes events too slowly to keep up never stalls or slows the daemon's work and is told that it lost its place; a subscriber that simply disconnects never disturbs the operation it was observing.
- A failed operation reports its failure on the stream, and the stream contains no event for an action or transition that did not actually occur.
- A subscriber can detect from the delivered stream that an event was missed and that an event was delivered twice.
- A subscriber that reconnects stating how far it got receives exactly the events after that point in their original order and nothing already received; a request for a continuation that cannot be served is answered with an explicit statement that it cannot be served.
- A subscriber that consumes too slowly does not stall or slow the daemon's work and is told it lost its place; work that ran while no client was connected completes with the same result and its stream contains no event for an action or transition that did not occur; a failed operation's failure is visible on the stream.

### 3. Documented contract, protocol versioning and live observation of the stream
- The real-time event stream is part of the documented daemon API contract, which describes how a client subscribes, the kinds of events the stream carries, the ordering the stream provides, how a subscriber continues after a disconnect, and what a subscriber is told when continuation is impossible — enough for a client author to implement a subscriber from the document alone.
- The stream obeys the same protocol versioning as the rest of the daemon API: a client whose protocol version the daemon does not support is told clearly and explicitly that the versions are incompatible and never receives an empty or partial stream presented as success.
- Review of the documented daemon API contract confirms it describes subscribing, the event kinds, the ordering the stream provides, continuation after a disconnect and the incompatible-version outcome sufficiently for a client author to implement a subscriber without reading engine code.
- A client whose protocol version the daemon does not support is told explicitly that the versions are incompatible when it subscribes, and receives no empty or partial stream presented as success.
- Against a real running daemon, a real subscribed client receives the progress of work as streamed events while the work happens, without asking again, as observed in the declared end-to-end check of the daemon API contract.

### 4. Existing client-visible behaviour unchanged
- Behaviour clients rely on today is unchanged: operations unrelated to the stream return the same results and errors as before, subscribing to or ignoring the stream makes no difference to any operation, and starting, stopping and checking the status of the daemon remain direct operations of its own life cycle rather than client operations served through the API.
- Operations unrelated to the stream return the same results and errors as before, subscribing or not subscribing makes no difference to any operation, and starting, stopping and checking the status of the daemon remain direct operations of its own life cycle.

## End-to-end Scope

—

## Scope Boundaries

- A live event stream a connected client can subscribe to on a running daemon and receive events from as they occur, without asking again
- The event kinds delivered: streamed model output, agent actions with their outcome, runtime status and stage transitions, and completion or failure of an operation
- Correlation of every event to the operation that produced it
- Ordering of events that lets a subscriber detect a missed or duplicated event, and continuation of the stream after a disconnect from how far the subscriber got
- Explicit notification when a requested continuation cannot be served and when a subscriber has lost its place
- Behaviour of the daemon when no subscriber is connected, when a subscriber disconnects mid-operation and when a subscriber consumes too slowly
- Writing the stream into the documented daemon API contract, including how it behaves with protocol versions
- Observation of the live stream against a real running daemon with a real subscribed client in the declared end-to-end check of the daemon API contract
- Keeping every client-visible behaviour that exists today unchanged
- Rendering the events in Forgel Code; the client side is later release work
- The SDK package and the replacement Telegram bot
- Delivering events to anything other than a locally connected client
- Retaining the whole event history indefinitely; only a bounded recent history supporting detection of missed events and continuation is needed
- A subscription or filtering model beyond subscribing to the daemon's stream
- Changing the results or errors of any existing operation
- Moving the start, stop or status of the daemon into the client-facing API

## Risks

- If the declared end-to-end check of the daemon API contract only confirms that an operation succeeds and never observes the live stream with a subscribed client against the real daemon, the end-to-end evidence for this task is missing and the work fails its acceptance.
- That declared check must stay deterministic and isolated from the state of other scenarios; a flaky or order-dependent observation of the stream weakens the evidence and is rejected under the project's end-to-end rules.
- Recording the stream for continuation can grow without bound unless a limit is chosen; the requirement only demands that a continuation which cannot be served is stated explicitly.
- A subscriber that connects but reads far too slowly can consume daemon resources; the requirement forbids it stalling work, but how such a subscriber is detected and told remains to be settled.
- The delivered stream must not diverge from the documented contract; if the document's description of event kinds, ordering or continuation disagrees with what the daemon delivers, review and audit reject the change.
- If streamed events are produced from the same activity that existing clients already observe, changes there could alter what those clients see; the unchanged-behaviour requirement guards against it and must be checked.
- The incompatible-version outcome must match the versioning the rest of the daemon API uses; two different versioning behaviours would confuse client authors.

## Open Questions

- None.

## Assumptions

- The daemon already receives and serves client operations inside its own loop and already produces the underlying activity — model output, agent actions, runtime status and stage transitions — so the stream republishes what the daemon already does rather than introducing new work.
- The declared end-to-end check of the daemon API contract runs the real engine and a real running daemon and observes the live stream with a real subscribed client as part of the whole contract; this task adds no separate end-to-end command and claims no whole-set end-to-end run here.
- How a client subscribes, how a subscriber states how far it got and how events reach it are left open; the only binding outcomes are the delivery, ordering, continuation and incompatible-version behaviour stated here.
- The recording behind continuation is bounded to a recent history whose extent is not fixed here; the binding outcome is that detection of missed events and continuation work while that history is available, and their unavailability is stated explicitly.
- The protocol versioning scheme of the daemon API is defined by the contract work of this release; the stream uses that same scheme rather than introducing a second one.
- Per the planner's recorded owner answer to question q-8399274988fb, client operations are served by the daemon's own loop while starting, stopping and reporting on the daemon stay direct operations; the stream is served by the daemon and nothing about it becomes a separate owner operation.
- The declared end-to-end check is where this task's stream is seen working against a real daemon; the other capabilities of the contract are delivered and verified by their own tasks, and the release audit runs the full declared end-to-end set once.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the daemon-side real-time event stream of the daemon API contract release
- 1.1.0 — split requirements and acceptance into cohesive work packages and restated them as observable behaviour only
- 1.2.0 — titled every work package and rechecked that no requirement, acceptance criterion, constraint, goal, story, risk or assumption carries an implementation detail
- 1.3.0 — named the end-to-end command and scenario that exercise the live stream, added the matching acceptance criterion and isolation and determinism constraints, and aligned risks, goals and assumptions with that declared end-to-end evidence
- 1.4.0 — reorganised requirements and acceptance into four cohesive work packages of at most four acceptance criteria each with integer indices, made the declared end-to-end observation an explicit acceptance criterion, and removed every implementation detail from requirements, acceptance, constraints, goals, stories, risks, open questions and assumptions
- 1.5.0 — gave every work package an explicit title, restated the declared end-to-end observation as observable behaviour, and rechecked the requirement, acceptance, constraint, goal, story, risk and assumption sections for implementation details
