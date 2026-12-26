# Agent Run: Stream the daemon's live work-event feed with reconnection and a fresh snapshot

- Task: `20261226141929_stream-the-daemon-s-live-work-event-feed`
- Status: `done`
- Repository: `sdk`
- Steps: 41
- Finished: 2026-12-26T15:07:24+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Event kinds are opaque daemon-defined strings; the library passes them through unchanged and the test peer uses representative kind values rather than asserting a fixed vocabulary.
- The contract delivers the current state as one `event` frame with `event` equal to `snapshot` per project in scope, so the stream yields one `ProjectState` per snapshot frame (replacing the previous invented `WorkEventSnapshot` wrapper) before any ordinary event.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 41
- Estimated input tokens (all calls): 2520105
- Provider input/output tokens: 3072933 / 83339
- Provider cache hit/miss tokens: 2941440 / 131493
- Estimated prompt at the end: 88582 tokens
- State: not needed

## Specification (`docs/program/specs/20261226141929_stream-the-daemon-s-live-work-event-feed.md`)

# Task Spec: Stream the daemon's live work-event feed with reconnection and a fresh snapshot

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream the daemon's live work-event feed with reconnection and a fresh snapshot |
| Project | — |
| Task | `20261226141929_stream-the-daemon-s-live-work-event-feed` |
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

A client built on the SDK cannot yet observe what the daemon is doing. The daemon's published contract offers a live work-event stream — a subscription acknowledgement, the current state of every project in scope, and events for the actions of models and of the runtime, task status changes and release stage changes as they happen — but the SDK gives the library's user no way to open that stream, no way to receive its events while work is still running, no recovery when a connection drops, and no clear report when the daemon refuses a subscription. Without it a client has to ask for status repeatedly or read human-readable output, which the SDK exists to prevent.

**Outcome:** A user of the library can open the daemon's live work-event stream for every project or for one named project and receives the acknowledgement, then the current state of each project in scope, then every event as it happens, in the order the daemon sent it, as structured values. When an accepted subscription's connection is lost, the library opens a fresh subscription on its own, presents a fresh state snapshot before any further event, and continues until its user stops it, with a finite bounded wait between attempts and a stop that takes effect promptly. A refused subscription and a daemon that does not answer are reported as clear failures that keep the daemon's own reason, never as an empty or silently ended stream. The library still requires nothing installed beyond the language's standard library, depends on no engine internals, and works only through the daemon's published contract.

## Product Intent

Forgel's clients must show the owner the work as it happens, from the moment a request is submitted to the end of a release, without asking for status (D-066, D-039). The published daemon API contract is the single surface every client operation goes through and it includes a real-time event stream, protocol versioning and structured errors (D-111, D-117, D-124, D-137); client operations go through that contract and the SDK rather than the engine's parameterised commands (D-118, D-127, D-139). The SDK is the thin client library of this surface in its own repository in the same organisation as the engine (D-113, D-013, D-128). The daemon's own life cycle stays a direct engine operation, so the library never starts, stops or reports on the daemon (D-112, D-138).

## User Experience

A client using the library opens the stream and, without any further status request, sees the daemon's acknowledgement, the current state of the project or projects in scope, and then each action, progress event and state change the moment it happens, so a terminal or chat client can render live progress continuously. If the connection drops, the client's user perceives no loss of continuity: a fresh snapshot of the projects in scope arrives and events continue after it, with no hand-written re-request or state rebuild. The stream ends whenever the client's user stops it, and the stop is immediate even while nothing is arriving. When the daemon refuses the subscription — an unknown project, an unacceptable credential, an incompatible protocol version — the client shows that actual reason instead of appearing subscribed to a stream that never says anything. When no daemon answers, the client is told plainly that the daemon is unavailable.

## Roadmap

—

## Goals

- Let the library's user open the daemon's documented live work-event stream, scoped to one project or covering every project.
- Present the acknowledgement, the current state of each project in scope and the subsequent events while the work is still running, as structured values in the order sent.
- Restore a lost subscription on the library's own initiative from a fresh state snapshot, with a bounded wait and a prompt stop controlled by the user.
- Report a refused subscription and an unavailable daemon as clear failures instead of an empty or silently ended stream.
- Keep the library free of installed dependencies, of the engine's internals and of any path to the engine other than the published contract.

## Non-Goals

- Streaming the partial output of a running operation; that is the other streaming capability and its own task.
- Establishing a connection to a local or remote daemon, including trusted local access and access tokens; that belongs to the connection task.
- Invoking other operations of the contract, owner questions and answers, and request interruption; those belong to their own tasks.
- Protocol version checking as a capability of every operation; only a subscription refused because the contract version is not supported is in scope here.
- Packaging and installation of the library, and its user documentation; those are separate tasks.
- Proving the stream against a running real daemon in the engine repository's declared end-to-end set; that is the separate end-to-end task of the engine repository.
- Any change to the daemon, the engine or the published contract.
- Starting, stopping, reporting on or otherwise managing the daemon's life cycle, or reaching the engine by any path other than the published contract.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-113: an SDK for the daemon API is delivered in a separate new repository of the project; D-013/D-128: the sibling repositories are public and live in the same organisation as the engine. | Owner message on the client–daemon refactor, item 3 (recorded as D-113); earlier owner messages on the second public repository (D-013, D-128). |
| — | D-111/D-117/D-124/D-137: a separate documented daemon API layer covers operations, results, structured errors, a real-time event stream, user questions and answers, request interruption and protocol versioning. | Owner messages on the client–daemon refactor, item 2 (recorded as D-111, D-117, D-124, D-137). |
| — | D-118/D-127/D-139: client operations go through the daemon API and the SDK, not through the engine's parameterised command surface. | Owner messages on the client–daemon refactor, items 2 and 4 (recorded as D-118, D-127, D-139). |
| — | D-112/D-138: the daemon's own life cycle stays a direct operation of the engine; all client operations work through the daemon API. | Owner message on the client–daemon refactor, item 2 (recorded as D-112, D-138). |
| — | D-066/D-039: a client shows the current progress of the work in real time as the actual actions of the model and runtime plus the stage and status transitions, without the owner asking for status. | Owner messages on the Forgel Code remarks (recorded as D-039 and D-066). |
| — | D-122/D-142: the end-to-end rules bind plans, specifications, acceptance, implementation, verification, review and audit — every scenario has a deterministic verifiable outcome and state is fully reset between scenarios; this task therefore declares no end-to-end command and is proven against a contract-speaking counterpart, while the real-daemon proof is a separate task of the engine repository. | Owner message introducing the binding end-to-end rules (recorded as D-122, D-142). |
| — | D-123/D-143: automated checks that read documentation text are forbidden; correctness of documentation is established by review. | Owner messages on the rule prohibiting documentation checks (recorded as D-023, D-123, D-143). |

## Functional Requirements

- **FR-1**: The library opens the daemon's live work-event stream and presents the daemon's acknowledgement of the subscription to its user before any event of that subscription is presented.
- **FR-2**: The user of the library chooses whether the stream covers every project or is scoped to one named project; a scoped subscription presents only that project's events, and an unscoped subscription presents events of every project in scope with each event's project attribution preserved.
- **FR-3**: Every event is presented to the user of the library as structured values whose kind and whose project, release, task and stage attribution are readable directly, without reading the event's human-readable text, and every other piece of information the daemon sent with the event stays available.
- **FR-4**: Each event reaches the user of the library as it arrives, while the subscription is still open and the work is still running, without waiting for the stream to end or for a later event; events are presented in the order the daemon sent them and none is dropped, reordered or merged, including events the daemon sent for work recorded before the subscription.
- **FR-5**: For every accepted subscription the current state of each project in scope is presented before any further event of that project, and that state is readable as structured values — the active work, the tasks and the releases of the project — without reading human-readable text.
- **FR-6**: Every new subscription starts from the current state: a fresh snapshot of each project in scope is presented before any further event, and nothing from an earlier subscription is presented as current.
- **FR-7**: When an accepted subscription's connection is lost — the daemon closes the stream, the connection breaks, or the stream ends while the user of the library has not stopped it — the library opens a fresh subscription with no action by its user and continues presenting the events that follow, repeating this until its user stops the stream.
- **FR-8**: Attempts to restore a lost subscription are separated by a finite bounded wait: a subscription that keeps failing does not spin without pause, and no single wait grows without limit.
- **FR-9**: The user of the library can stop the stream at any moment — while waiting for the next event, while waiting before another attempt, and while the stream is being consumed — and the stop takes effect promptly: the subscription ends at the daemon, no further event is presented, and the open connection is released.
- **FR-10**: The library repeats no event of a closed subscription on its own and carries no state over from one subscription to the next, so the user of the library sees each event once per subscription and, after a fresh subscription, only what that subscription sent.
- **FR-11**: A subscription the daemon refuses — for instance an unknown project, an unacceptable credential, disabled or unprotected remote access, or an unsupported contract version — ends the stream with a clear failure presented to the user of the library that keeps the daemon's own reason and message, so the user can tell those causes apart; a refusal is never presented as an empty, silently ended or successful stream.
- **FR-12**: A refusal is reported once and not retried; a stream that cannot be opened because no daemon answers yields a clear failure that the daemon is unavailable; in neither case does the library start, stop or report on the daemon, and automatic re-subscription applies only to a subscription the daemon had already accepted.

## User Stories

- As the author of a Forgel client, I want to subscribe to the daemon's live work-event stream through the library so that my client shows the work as it happens without asking for status and without reading human-readable output.
- As the author of a Forgel client, I want to scope the subscription to one project or leave it covering every project so that my client shows exactly what its user is looking at.
- As the author of a Forgel client, I want a dropped stream to be restored from a fresh state snapshot on the library's own initiative so that my client resumes from the current state without building recovery by hand.
- As the author of a Forgel client, I want to stop the stream whenever I choose and have it stop promptly so that switching views or closing does not hang while nothing is arriving.
- As the author of a Forgel client, I want a refused subscription and an unavailable daemon to come back as clear failures that keep the daemon's own reason so that my client reports the real cause instead of showing an empty stream.

## Acceptance Criteria

- **AC-1**: Opening the stream against a counterpart that speaks the published contract presents the daemon's acknowledgement of the subscription before any event of that subscription.
- **AC-2**: A subscription scoped to one named project presents only that project's events, and an unscoped subscription presents events of every project with each event's project attribution preserved.
- **AC-3**: Every event presented exposes its kind and its project, release, task and stage attribution as structured values readable without parsing text, and keeps the other information the daemon sent with it.
- **AC-4**: An event sent while the subscription is open reaches the user of the library before any later event and before the stream ends, in the order sent, none dropped, reordered or merged.
- **AC-5**: For every accepted subscription the current state of each project in scope is presented before any further event of that project, and its active work, tasks and releases are readable as structured values.
- **AC-6**: After a lost connection is restored, a fresh snapshot of each project in scope is presented before any further event, and nothing from the previous subscription is presented as current.
- **AC-7**: When the daemon closes an accepted stream or the connection breaks while the user of the library has not stopped it, a fresh subscription is opened with no action by that user and the following events keep arriving until the stop.
- **AC-8**: Repeated restoration attempts are separated by a finite bounded wait: a subscription that keeps failing does not spin without pause and no single wait exceeds the bound.
- **AC-9**: A stop requested while waiting for the next event, while waiting before another attempt, or while the stream is being consumed ends the subscription promptly, releases the open connection and presents no further event.
- **AC-10**: No event of a closed subscription is repeated on the library's own initiative, so the user sees each event once per subscription and receives after a fresh subscription only what the new subscription sent.
- **AC-11**: A refused subscription — an unknown project, an unacceptable credential, disabled or unprotected remote access, or an unsupported contract version — ends the stream with a clear failure that keeps the daemon's own reason and message, never as an empty or silently ended stream.
- **AC-12**: A refusal is reported once and not retried, and a counterpart that does not answer yields a clear failure that the daemon is unavailable; in neither case does the library start, stop or report on the daemon.

## Work Packages

### 1. Opening the stream, its scope and live delivery of events
- The library opens the daemon's live work-event stream and presents the daemon's acknowledgement of the subscription to its user before any event of that subscription is presented.
- The user of the library chooses whether the stream covers every project or is scoped to one named project; a scoped subscription presents only that project's events, and an unscoped subscription presents events of every project in scope with each event's project attribution preserved.
- Every event is presented to the user of the library as structured values whose kind and whose project, release, task and stage attribution are readable directly, without reading the event's human-readable text, and every other piece of information the daemon sent with the event stays available.
- Each event reaches the user of the library as it arrives, while the subscription is still open and the work is still running, without waiting for the stream to end or for a later event; events are presented in the order the daemon sent them and none is dropped, reordered or merged, including events the daemon sent for work recorded before the subscription.
- Opening the stream against a counterpart that speaks the published contract presents the daemon's acknowledgement of the subscription before any event of that subscription.
- A subscription scoped to one named project presents only that project's events, and an unscoped subscription presents events of every project with each event's project attribution preserved.
- Every event presented exposes its kind and its project, release, task and stage attribution as structured values readable without parsing text, and keeps the other information the daemon sent with it.
- An event sent while the subscription is open reaches the user of the library before any later event and before the stream ends, in the order sent, none dropped, reordered or merged.

### 2. Presenting the current state of the projects in scope for every subscription
- For every accepted subscription the current state of each project in scope is presented before any further event of that project, and that state is readable as structured values — the active work, the tasks and the releases of the project — without reading human-readable text.
- Every new subscription starts from the current state: a fresh snapshot of each project in scope is presented before any further event, and nothing from an earlier subscription is presented as current.
- For every accepted subscription the current state of each project in scope is presented before any further event of that project, and its active work, tasks and releases are readable as structured values.
- After a lost connection is restored, a fresh snapshot of each project in scope is presented before any further event, and nothing from the previous subscription is presented as current.

### 3. Restoring a lost subscription from a fresh snapshot and stopping on the user's request
- When an accepted subscription's connection is lost — the daemon closes the stream, the connection breaks, or the stream ends while the user of the library has not stopped it — the library opens a fresh subscription with no action by its user and continues presenting the events that follow, repeating this until its user stops the stream.
- Attempts to restore a lost subscription are separated by a finite bounded wait: a subscription that keeps failing does not spin without pause, and no single wait grows without limit.
- The user of the library can stop the stream at any moment — while waiting for the next event, while waiting before another attempt, and while the stream is being consumed — and the stop takes effect promptly: the subscription ends at the daemon, no further event is presented, and the open connection is released.
- The library repeats no event of a closed subscription on its own and carries no state over from one subscription to the next, so the user of the library sees each event once per subscription and, after a fresh subscription, only what that subscription sent.
- When the daemon closes an accepted stream or the connection breaks while the user of the library has not stopped it, a fresh subscription is opened with no action by that user and the following events keep arriving until the stop.
- Repeated restoration attempts are separated by a finite bounded wait: a subscription that keeps failing does not spin without pause and no single wait exceeds the bound.
- A stop requested while waiting for the next event, while waiting before another attempt, or while the stream is being consumed ends the subscription promptly, releases the open connection and presents no further event.
- No event of a closed subscription is repeated on the library's own initiative, so the user sees each event once per subscription and receives after a fresh subscription only what the new subscription sent.

### 4. Reporting a refused subscription and an unavailable daemon
- A subscription the daemon refuses — for instance an unknown project, an unacceptable credential, disabled or unprotected remote access, or an unsupported contract version — ends the stream with a clear failure presented to the user of the library that keeps the daemon's own reason and message, so the user can tell those causes apart; a refusal is never presented as an empty, silently ended or successful stream.
- A refusal is reported once and not retried; a stream that cannot be opened because no daemon answers yields a clear failure that the daemon is unavailable; in neither case does the library start, stop or report on the daemon, and automatic re-subscription applies only to a subscription the daemon had already accepted.
- A refused subscription — an unknown project, an unacceptable credential, disabled or unprotected remote access, or an unsupported contract version — ends the stream with a clear failure that keeps the daemon's own reason and message, never as an empty or silently ended stream.
- A refusal is reported once and not retried, and a counterpart that does not answer yields a clear failure that the daemon is unavailable; in neither case does the library start, stop or report on the daemon.

## End-to-end Scope

—

## Scope Boundaries

- Opening the daemon's live work-event stream through the published contract, for every project or scoped to one named project.
- Delivering the daemon's subscription acknowledgement before any event of that subscription.
- Delivering the daemon's current state of each project in scope before any further event of that project and after every new subscription.
- Delivering subsequent events as they happen, in the order the daemon sent them, as structured values that keep their attribution.
- Opening a fresh subscription on its own when an accepted subscription's connection is lost, and presenting a fresh state snapshot before any further event.
- A user-controlled stop of the stream that takes effect promptly.
- Reporting a refused subscription and an unreachable daemon as clear failures instead of an empty or silently ended stream.
- Tests of this library for this capability, exercised against a locally served counterpart that speaks the published contract.
- Streaming the partial output of a running operation; that is the other streaming capability and its own task.
- Establishing a connection to a local or remote daemon, including trusted local access and access tokens; that belongs to the connection task.
- Invoking other operations of the contract, owner questions and answers, and request interruption; those belong to their own tasks.
- Protocol version checking as a capability of every operation; only a subscription refused because the contract version is not supported is in scope here.
- Packaging and installation of the library, and its user documentation; those are separate tasks.
- Proving the stream against a running real daemon in the engine repository's declared end-to-end set; that is the separate end-to-end task of the engine repository.
- Any change to the daemon, the engine or the published contract.
- Starting, stopping, reporting on or otherwise managing the daemon's life cycle, or reaching the engine by any path other than the published contract.

## Risks

- The stream has no terminal outcome of its own, so a refusal and an ordinary end must be told apart carefully; taking a refusal for an ordinary end would produce exactly the silent empty stream the requirement forbids.
- A subscription the daemon accepts and then closes at once could make restoration repeat without pause; the bounded wait and the prompt stop are the guard against that.
- A synchronous consumer of a long-lived stream can accumulate what arrives instead of presenting it while the work is running, which looks correct to a check that only inspects the end result.
- A connection closed by something in between looks like a healthy stream ending; continuity then rests entirely on restoration with a fresh snapshot, so a weak path there looks like a frozen client.
- The contract gives a subscriber that fell behind no replay; the library must not present a snapshot and later events as complete history, and a claim of completeness would be wrong.
- Ending a stream that is waiting for an event is easy to get wrong: a stop that only takes effect when the next event arrives breaks the prompt-stop requirement.
- Refusal, version incompatibility and daemon unavailability overlap with sibling library work; inconsistent reporting there would give users contradictory failures across the same library.
- Events carry many fields across kinds; a reader that keeps only the fields it knows would silently lose information the user needs.

## Open Questions

- None.

## Assumptions

- Automatic restoration applies to a subscription the daemon had already accepted and whose connection was then lost; opening a stream against a daemon that does not answer fails to the user of the library rather than retrying silently.
- A refusal is a definite answer from the daemon and ends the stream, including when the fresh subscription opened during restoration is refused; such a refusal ends the stream with its stated reason instead of retrying indefinitely.
- The bounded wait between restoration attempts is short and capped; a bounded interval that never grows without limit satisfies the requirement.
- Ending the stream is the user's action; abandoning consumption of the stream also ends the subscription, without the library managing the daemon.
- A stop requested while the stream is being consumed is the supported way to end a stream that is waiting for an event.
- Because the contract replays nothing to a subscriber that falls behind, an unnoticed gap can only be closed by a fresh subscription and snapshot; the library therefore reports events as they arrive and makes no completeness claim.
- The locally served counterpart used by this task's tests is an instrument of the library's own testing, not evidence about the real daemon.

## Related Documents

- FORGEL.md
- AGENTS.md
- README.md
- Engine repository documentation of the published daemon API contract (live work-event stream, errors, compatibility version)

## Revision History

- 1.0.0 — Initial specification of the library's live work-event stream with restoration and a fresh state snapshot.
- 1.1.0 — Grouped requirements and acceptance into four cohesive work packages of at most four acceptance criteria each, and restated every requirement, acceptance criterion, constraint, goal, story, risk and assumption as behaviour without implementation detail or test commands.


## Summary

Aligned the SDK's live work-event stream with the published daemon API contract and fixed the contract-speaking test peer. `sdk/events.py` now reads the contract's actual frames: the snapshot is an `event` frame whose `event` field is the string `snapshot`, delivered one per project in scope, and yielded as a `ProjectState` exposing the project's active work (`work`), `tasks`, `releases` and every other field the daemon sent; ordinary events carry their kind in the frame-level `event` field with `project`/`release`/`task`/`stage` at frame level, and `WorkEvent.kind` reads that field while preserving all fields. Subscription refusals delivered inside the accepted HTTP 200 NDJSON response as `result` frames with `ok: false` (for example an unknown project reported as `operation_failed` and an unsupported contract version reported as `version_mismatch`) are now raised as the corresponding structured failures keeping the daemon's code and message, alongside HTTP-level refusals; refusals are reported once and never retried, restoration still opens a fresh subscription with a fresh project state after a bounded wait, and stopping remains prompt. Removed the invented `WorkEventSnapshot` wrapper from the public exports and updated `Client.work_events` and module docstrings. Rewrote `tests/test_work_events.py` so its local socket peer serves the published contract: snapshot frames as `event:"snapshot"` with `work`/`tasks`/`releases` and frame-level attribution, ordinary events with kind in `event` at frame level, and refusals as in-stream `result` frames for unknown project and version mismatch while credential and remote-access refusals remain HTTP error responses. `python3 -m unittest tests.test_work_events -v` passes (18 tests); the related `tests.test_streaming` module also passes (22 tests).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `sdk/__init__.py`
- `sdk/client.py`
- `sdk/connection.py`
- `sdk/events.py`
- `tests/test_work_events.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_work_events", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_events", "tests.test_streaming", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_events"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_events", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_events", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_events", "tests.test_streaming"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_events", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_events", "-v"]` → exit 0

## Final Test Output

```
running tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried (0.160s)
FORGEL_TEST_EVENT {"duration": 0.159776, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon
passed tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053765, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once
passed tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once (0.259s)
FORGEL_TEST_EVENT {"duration": 0.258837, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure
passed tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure (0.054s)
running tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream
FORGEL_TEST_EVENT {"duration": 0.05449, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054636, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure
passed tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103675, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores
passed tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores (0.259s)
FORGEL_TEST_EVENT {"duration": 0.25949, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores", "type": "test_finish"}
running tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state (0.262s)
FORGEL_TEST_EVENT {"duration": 0.261675, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait
passed tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait (0.461s)
running tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state
FORGEL_TEST_EVENT {"duration": 0.461399, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state (0.261s)
FORGEL_TEST_EVENT {"duration": 0.26121, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection
passed tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055622, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt
passed tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt (0.156s)
FORGEL_TEST_EVENT {"duration": 0.155573, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt
passed tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt (0.155s)
FORGEL_TEST_EVENT {"duration": 0.155114, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent
passed tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054582, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent", "type": "test_finish"}
running tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge", "type": "test_start"}
passed tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057342, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query
passed tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query (0.092s)
running tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally
FORGEL_TEST_EVENT {"duration": 0.091992, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally", "type": "test_start"}
passed tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally (0.083s)
running tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution
FORGEL_TEST_EVENT {"duration": 0.082607, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution", "type": "test_start"}
passed tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075056, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution", "type": "test_finish"}

----------------------------------------------------------------------
Ran 18 tests in 2.659s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 18, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: sdk/events.py — Inspect the existing implementation that review rejected
- read_file: README.md — Check whether the contract is documented in this repository
- read_file: sdk/events.py — Read the rest of the rejected implementation
- read_file: tests/test_work_events.py — Inspect the test counterpart that invented the protocol
- read_file: tests/test_streaming.py — See the contract-speaking counterpart already used for the operation stream
- read_file: sdk/events.py — Read the remaining frame parsing and stream loop
- search_files: def _error_from_payload|def _check_reply_version|def _parse_object|def _malformed_reply|class OperationError|def _carried_version|class .*Error|class .*Failure @ sdk/client.py — Understand error mapping and version checks used by the frame reader
- search_files: "type": "result"|ok=False|"error":|operation_failed|version_mismatch @ tests/test_streaming.py — See how contract-speaking tests shape refusal result frames and error codes
- read_file: sdk/client.py — Read error classes and attributes
- read_file: sdk/client.py — Read version check and error payload parsing
- read_file: tests/test_streaming.py — See contract refusal shapes for failed results and version mismatch
- read_file: sdk/client.py — Read the work_events entry point on Client
- read_file: sdk/__init__.py — Check exported work-event types
- read_file: tests/test_work_events.py — Read the test counterpart and cases to adapt to the published contract
- read_file: tests/test_work_events.py — Read remaining tests for restoration, stop and refusal cases
- search_files: work_events|WorkEventStream @ sdk/client.py — Read how Client exposes the work-event stream
- read_file: sdk/client.py — Read Client.work_events definition
- read_file: tests/test_work_events.py — Read the rest of the tests before rewriting them to the published contract
- read_file: tests/test_work_events.py — Read the remaining refusal and stop tests
- read_file: tests/test_work_events.py — Read the final test cases
- search_files: WorkEventSnapshot|work_events|ProjectState @ . — Find all references to the work-event public types
- search_files: def _get_stream @ sdk/connection.py — Check the streaming transport contract used by the event stream
- read_file: sdk/connection.py — Verify streaming transport behavior and content-type handling
- edit_file: sdk/events.py
- edit_file: sdk/events.py
- edit_file: sdk/events.py
- edit_file: sdk/events.py
- edit_file: sdk/events.py
- edit_file: sdk/events.py
- edit_file: sdk/events.py
- edit_file: sdk/events.py
- edit_file: sdk/events.py
- edit_file: sdk/events.py
- edit_file: sdk/__init__.py
- edit_file: sdk/__init__.py
- edit_file: sdk/client.py
- search_files: WorkEventSnapshot|_SNAPSHOT_FRAME|type.*snapshot|\"snapshot\" @ sdk — Ensure no leftover invented-protocol references remain in the SDK
- write_file: tests/test_work_events.py — Rewrite the test counterpart to serve the published contract frames and refusal result frames
- run: ['python3', '-m', 'unittest', 'tests.test_work_events', '-v'] — Run the updated work-event stream tests against the contract-shaped peer
- edit_file: tests/test_work_events.py
- edit_file: tests/test_work_events.py
- read_file: sdk/events.py — Verify the final frame helpers after edits
- read_file: sdk/events.py — Verify the final frame dispatch after edits
- run: ['python3', '-m', 'unittest', 'tests.test_work_events', 'tests.test_streaming'] — Confirm work-event tests pass after cleanup and the operation stream still passes
- edit_file: tests/test_work_events.py
- run: ['python3', '-m', 'unittest', 'tests.test_work_events', '-v'] — Final verification of the task's test module
