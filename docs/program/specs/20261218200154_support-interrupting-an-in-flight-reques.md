# Task Spec: Support interrupting an in-flight request over the daemon API

## Document Information

| Field | Value |
|-------|-------|
| Feature | Support interrupting an in-flight request over the daemon API |
| Project | — |
| Task | `20261218200154_support-interrupting-an-in-flight-reques` |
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

Clients that work with a running Forgel daemon have no documented way to ask the daemon to stop a request that is already in flight. Without it, the only way to cancel one operation is to stop the daemon itself, which destroys unrelated work and never tells the cancelled request what happened to it.

**Outcome:** A client can ask a running daemon to stop a request it names while that request is in flight. The daemon admits the interruption while the request is running rather than queuing it behind that request, ends the named request at a safe boundary of its current work, reports a defined interrupted ending for it, leaves nothing stuck or dangling behind, and keeps serving other requests on the same running daemon. Requests that cannot be interrupted are refused with distinguishable errors, interruption is part of the versioned protocol, and the documented contract describes it fully enough for a third-party client author to implement it without reading engine code.

## Product Intent

Forgel should expose one stable, documented daemon API as the single surface every client builds on: the interactive terminal client Forgel Code, an SDK package, and a standalone Telegram bot. That contract covers operations, results, error outcomes, live updates while work happens, user questions and answers, request interruption and protocol versioning. The daemon's own start, stop and status stay the owner's direct operations, while all client operations go through the API.

## User Experience

A user can cancel a running request from a client without stopping the daemon. The cancelled request ends with a clear outcome, the client sees that it ended by interruption, and the daemon keeps working on everything else as before. A third-party client author reads the documented contract and knows how to ask for an interruption, what the interrupted request reports, and which errors arrive when a request cannot be interrupted.

## Roadmap

—

## Goals

- The daemon API contract defines request interruption as a versioned capability with a defined interrupted ending and defined refusal outcomes.
- Request interruption ends only the named in-flight request at a safe boundary, is admitted while that request runs rather than queued behind it, leaves nothing stuck behind, and leaves the daemon serving other requests.
- A client following the live updates can tell that a request ended by interruption.
- Interruption is verified on a real running daemon with a real client connected to it, with a deterministic outcome and no dependency on check order.

## Non-Goals

- Another way of receiving Telegram messages than the bot collecting them itself.
- New Telegram bot features beyond relaying messages and commands and streaming answers back.
- Changes to the release, planning or review process.
- Adding a web interface or any further client surface.
- Changing the daemon's life cycle: starting, stopping and checking its status stay the owner's direct operations.
- Rewriting Forgel Code, building the SDK or building the new Telegram bot, which belong to later releases.
- Changing the order in which user messages are handled or how a user message preempts background work.
- Verification through the Forgel Code interactive terminal client, which belongs to a later release; this release verifies the contract through a real client connected to the running daemon.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-110: The built-in Telegram bot in the engine is legacy and must be removed; it will be replaced by a new bot living in its own separate repository. | Owner message, 2026-12-18, item 1 and the closing note. |
| — | D-111: A separate documented daemon API layer is created from the current client-engine interaction implementation, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | Owner message, 2026-12-18, item 2. |
| — | D-112: The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | Owner message, 2026-12-18, item 2. |
| — | D-114: Forgel Code is rewritten to use the SDK instead of calling the command line directly and parsing output, keeping its current behaviour: messages, reply streaming, questions and answers, interruption, project handling and all other client capabilities; it stays in its existing repository. | Owner message, 2026-12-18, item 4 (binds the later release; interruption must stay available on the daemon API for it). |

## Functional Requirements

- **FR-1**: A client can ask a running daemon to stop a request it names while that request is in flight, and the daemon's answer identifies the request that is being interrupted and reports that it ended by interruption.
- **FR-2**: The daemon accepts an interruption for the request currently in flight while that request is still running; the interruption is not queued behind the request it names and handled only after that request has finished. It takes effect at a safe boundary of that request's current work, while other client requests continue to be served one at a time in the order they arrive.
- **FR-3**: Interruption is accepted only for a request that is in flight at the moment it is asked for; a request that is unknown, not yet started, already completed, already failed or already interrupted is refused with a distinct refusal outcome instead of a success answer.
- **FR-4**: An accepted interruption ends the named request at a safe boundary of its current work, without stopping the daemon, and the request ends with an interrupted ending that is distinguishable from normal completion and from failure.
- **FR-5**: After an interruption the daemon keeps running and keeps serving requests: the interrupted request leaves no stuck or dangling work behind, and other requests submitted before and after it still reach their results.
- **FR-6**: An interrupted request produces no further results or progress once its interrupted ending is reported, and a client following the live updates can tell that the request ended by interruption.
- **FR-7**: Refusal outcomes for interruption are distinguishable from each other and from a successful interruption, and are reported in the same way the daemon reports failures for its other operations.
- **FR-8**: Interruption belongs to the versioned protocol: a client and a daemon that speak incompatible protocol versions receive a clear version-mismatch outcome instead of the interruption being attempted or failing obscurely.
- **FR-9**: The documented contract describes, for a third-party client author, how to ask for an interruption, what result comes back, which refusals occur, how an interrupted request ends in the live updates, and how protocol versioning applies, so a client can be built from the document alone without reading engine code.
- **FR-10**: Interruption is exercised against a real running daemon with a real client connected to it: an in-flight request is interrupted, the interrupted ending is observed, and the daemon keeps serving other requests afterwards; the exercise has a deterministic outcome, resets its state between separate exercises so their order cannot change a result, and fails when interruption regresses.

## User Stories

- As a client author, I want to ask the daemon to stop a request I name while it is in flight, so that I can cancel one operation without stopping the daemon or disturbing other work.
- As the owner, I want an interrupted request to end with a clear outcome that the client sees, so that a cancelled request is told apart from one that finished or failed.
- As a client author, I want distinguishable refusals when the request I name cannot be interrupted, so that my client can respond sensibly instead of guessing.
- As a third-party client author, I want interruption and its refusals described in the standalone contract document, so that I can implement it without reading engine code.

## Acceptance Criteria

- **AC-1**: Against a running daemon, a client starts a request and asks the daemon to stop that request while its work is still ongoing: the request ends with an interrupted ending the client observes before it would have completed on its own, the daemon stays alive, and a request submitted afterwards is served to completion.
- **AC-2**: Interruption requests naming an unknown request, a request that has not started, an already completed request, an already failed request or an already interrupted request are refused, and each refusal outcome differs from a successful interruption and from the others.
- **AC-3**: The live updates for an interrupted request report the interruption as that request's ending and carry no further progress or results for it.
- **AC-4**: An interruption attempted between a client and a daemon that speak incompatible protocol versions is reported as a version mismatch instead of being carried out.
- **AC-5**: The standalone contract document lets a reader implement interruption without reading engine code: it states how interruption is asked for, the result that comes back, the refusal outcomes, the interrupted ending seen in the live updates, and the versioning behaviour.
- **AC-6**: A real client connected to the real running daemon interrupts an in-flight request, observes the interrupted ending, and observes the daemon continuing to serve other requests; the check fails if interruption regresses, and its result does not depend on the order in which other checks run.
- **AC-7**: No previously existing behaviour is lost and no existing check is removed or weakened by this change.

## Work Packages

### 1. Interrupting an in-flight request and observing its ending
- A client can ask a running daemon to stop a request it names while that request is in flight, and the daemon's answer identifies the request that is being interrupted and reports that it ended by interruption.
- The daemon accepts an interruption for the request currently in flight while that request is still running; the interruption is not queued behind the request it names and handled only after that request has finished. It takes effect at a safe boundary of that request's current work, while other client requests continue to be served one at a time in the order they arrive.
- Interruption is accepted only for a request that is in flight at the moment it is asked for; a request that is unknown, not yet started, already completed, already failed or already interrupted is refused with a distinct refusal outcome instead of a success answer.
- An accepted interruption ends the named request at a safe boundary of its current work, without stopping the daemon, and the request ends with an interrupted ending that is distinguishable from normal completion and from failure.
- After an interruption the daemon keeps running and keeps serving requests: the interrupted request leaves no stuck or dangling work behind, and other requests submitted before and after it still reach their results.
- An interrupted request produces no further results or progress once its interrupted ending is reported, and a client following the live updates can tell that the request ended by interruption.
- Refusal outcomes for interruption are distinguishable from each other and from a successful interruption, and are reported in the same way the daemon reports failures for its other operations.
- Against a running daemon, a client starts a request and asks the daemon to stop that request while its work is still ongoing: the request ends with an interrupted ending the client observes before it would have completed on its own, the daemon stays alive, and a request submitted afterwards is served to completion.
- Interruption requests naming an unknown request, a request that has not started, an already completed request, an already failed request or an already interrupted request are refused, and each refusal outcome differs from a successful interruption and from the others.
- The live updates for an interrupted request report the interruption as that request's ending and carry no further progress or results for it.

### 2. Versioned protocol and the documented contract
- Interruption belongs to the versioned protocol: a client and a daemon that speak incompatible protocol versions receive a clear version-mismatch outcome instead of the interruption being attempted or failing obscurely.
- The documented contract describes, for a third-party client author, how to ask for an interruption, what result comes back, which refusals occur, how an interrupted request ends in the live updates, and how protocol versioning applies, so a client can be built from the document alone without reading engine code.
- An interruption attempted between a client and a daemon that speak incompatible protocol versions is reported as a version mismatch instead of being carried out.
- The standalone contract document lets a reader implement interruption without reading engine code: it states how interruption is asked for, the result that comes back, the refusal outcomes, the interrupted ending seen in the live updates, and the versioning behaviour.

### 3. Real-client verification and preservation of existing behaviour
- Interruption is exercised against a real running daemon with a real client connected to it: an in-flight request is interrupted, the interrupted ending is observed, and the daemon keeps serving other requests afterwards; the exercise has a deterministic outcome, resets its state between separate exercises so their order cannot change a result, and fails when interruption regresses.
- A real client connected to the real running daemon interrupts an in-flight request, observes the interrupted ending, and observes the daemon continuing to serve other requests; the check fails if interruption regresses, and its result does not depend on the order in which other checks run.
- No previously existing behaviour is lost and no existing check is removed or weakened by this change.

## End-to-end Scope

—

## Scope Boundaries

- Request interruption as a named capability of the documented daemon API contract, available for a request that is in flight.
- An interruption for the running request is admitted while that request is in flight and takes effect at a safe boundary of the running request, not queued behind the request it names.
- A defined interrupted ending reported for the interrupted request, distinct from normal completion and from failure.
- Continuation of the daemon and of unrelated requests after an interruption.
- Distinguishable refusal outcomes for interruption requests that cannot be honoured.
- Interruption reflected in the versioned protocol and in the standalone contract document.
- Verification of interruption on a real running daemon with a real client connected to it, alongside the daemon's own checks.
- Another way of receiving Telegram messages than the bot collecting them itself.
- New Telegram bot features beyond relaying messages and commands and streaming answers back.
- Changes to the release, planning or review process.
- Adding a web interface or any further client surface.
- Changing the daemon's life cycle: starting, stopping and checking its status stay the owner's direct operations.
- Rewriting Forgel Code, building the SDK or building the new Telegram bot, which belong to later releases.
- Changing the order in which user messages are handled or how a user message preempts background work.
- Verification through the Forgel Code interactive terminal client, which belongs to a later release; this release verifies the contract through a real client connected to the running daemon.

## Risks

- The documented contract and the delivered interruption behaviour may drift apart, so both must be kept consistent.
- An interruption taken in the middle of work could leave partial state behind unless the safe boundary is respected along every path a request can take.
- If an interruption is queued behind the request it names, it would only be handled after that request finished and the capability would be ineffective; the specification requires it to be admitted while that request is running.
- Interrupting the interruption, or interrupting a request that is already ending, could produce ambiguous outcomes unless a request's state changes are unambiguous.
- An implementation that stops the daemon to cancel one request would appear to satisfy the intent superficially while breaking every other guarantee.
- Verification that depends on the order in which other checks run, or that leaves state behind, could give an unstable result for the same product behaviour.
- Versioning must exist in the contract before the version-mismatch behaviour can be satisfied; if interruption is delivered ahead of versioning, that part of the outcome is unattainable in the same change.
- If the declared release scenario does not exercise a real client interrupting an in-flight request against the real daemon, the verification requirement is unmet and must be resolved instead of reporting the unit-only result as proof.

## Open Questions

- None.

## Assumptions

- The exact way an interruption request travels between client and daemon is left to the developer; only the observable behaviour is fixed here.
- Interruption is expressed as one of the operations of the same documented daemon API that clients already build on, rather than as a separate channel.
- A safe boundary means the request stops around its current unit of work without disturbing other requests or the daemon's state; the exact boundary is a developer choice.
- Refusal outcomes follow the failure reporting the contract already defines for other operations, and remain distinguishable from one another.
- Live updates about a request already carry progress and its ending; the interrupted ending is expressed within those same updates.
- This release verifies interruption through the real client of the release scenario against the real daemon; the Forgel Code interactive terminal client is out of scope and adopts the same daemon capability in a later release.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — Initial specification for the request-interruption task of the documented daemon API contract release.
- 1.1.0 — Requirements and acceptance regrouped into cohesive work packages; implementation details and automated-check wording removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — Work packages given titles so each package is identified by a name with its requirement and acceptance indices.
- 1.3.0 — Implementation wording removed from non-goals and assumptions so the document states functional behaviour only.
- 1.4.0 — Replaced interactive-client verification wording with real-client verification against a running daemon, declared the affected release end-to-end scenario, and stated that an interruption for the running request is admitted while that request is in flight rather than queued behind it.
