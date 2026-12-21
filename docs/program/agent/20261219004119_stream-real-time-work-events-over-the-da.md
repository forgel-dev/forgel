# Agent Run: Stream real-time work events over the daemon API

- Task: `20261219004119_stream-real-time-work-events-over-the-da`
- Status: `done`
- Repository: `main`
- Steps: 75
- Finished: 2026-12-21T00:18:04+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 75
- Estimated input tokens (all calls): 10131424
- Provider input/output tokens: 12497595 / 90154
- Provider cache hit/miss tokens: 12268928 / 228667
- Estimated prompt at the end: 58489 tokens
- State: not needed

## Specification (`docs/program/specs/20261219004119_stream-real-time-work-events-over-the-da.md`)

# Task Spec: Stream real-time work events over the daemon API

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stream real-time work events over the daemon API |
| Project | — |
| Task | `20261219004119_stream-real-time-work-events-over-the-da` |
| Plan | `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-19T00:41:19+00:00 |
| Source | Plan `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Clients that want to show live progress of daemon work currently have no way to learn what is happening while it happens, other than asking for status repeatedly or reading the engine's textual command output. The daemon API must carry a real-time stream of work events so a client can display the work continuously as it happens.

**Outcome:** The daemon exposes a live work-event stream as part of its documented, versioned daemon API. A client that subscribes receives events describing the actual model, tool and runtime actions and the state transitions of running work, continuously from the start of the work to its completion, without polling and without reading command output. The stream supports several concurrent clients, survives a client disconnecting without affecting the daemon or the running work, gives a late subscriber the current state before subsequent events, reports protocol-version incompatibility clearly, and is described in the standalone daemon API front so a third-party client author can build a subscriber.

## Product Intent

Forgel should expose one stable, documented daemon API as the single surface every client builds on. Part of that contract is a live event stream that carries real progress and replies while work happens, so Forgel Code, an SDK and a future third-party client can show the actual work in real time instead of polling or reading command output.

## User Experience

An owner or a third-party client author connects a client to the running daemon and sees the work move: the model and tool actions being taken, the tasks changing status and the release changing stage, streamed continuously from the moment work starts until it ends, with no need to ask for status. If the client connects in the middle of work, it first learns the current state of that work and then follows the live events. If several clients are connected, all see the same stream, and one closing its connection affects neither the others nor the running work. A client speaking an incompatible protocol version is told clearly that the versions do not match rather than failing obscurely.

## Roadmap

—

## Goals

- A client can follow running work in real time over the daemon API without polling or reading command output.
- The stream carries the actual model, tool and runtime actions and the state transitions of tasks and releases.
- Several clients can subscribe at once and a disconnecting or slow client never harms the daemon or the running work.
- A late subscriber receives the current state first and then live events.
- Protocol-version incompatibility is reported clearly without stopping the daemon.
- The stream is described in the standalone daemon API front well enough for a third-party client author to implement a subscriber.

## Non-Goals

- The SDK in its own repository
- Rewriting Forgel Code on the SDK
- The new Telegram bot in its own repository
- Removal of the legacy built-in Telegram bot, which is a separate task of this release
- User questions and answers over the API, which is a separate task of this release
- Interruption of an in-flight request over the API, which is a separate task of this release
- Real end-to-end verification of the whole daemon API, which is the final verification task of this release
- Any Telegram bot delivery mode other than the bot itself fetching messages and relaying answers as they arrive
- Changes to the release, planning or review process
- Adding a web interface or any further client surface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A separate documented daemon API layer is created from the current client-engine interaction implementation, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | User decision log, D-111 and D-117 |
| — | The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations work through the daemon API. | User decision log, D-112 |
| — | The machine-readable parameterised CLI commands are no longer the client's entry point: client operations go through the daemon API and the SDK, and the CLI is left with the daemon's life-cycle operations. | User decision log, D-118 |
| — | The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | User decision log, D-066 |
| — | The client must show a persistent, live-updating indicator of the current action while a request is processed so it never looks frozen. | User decision log, D-070 |
| — | User messages and all CLI commands are processed inside the daemon's single main loop; the CLI only forwards the call. | User decision log, D-120 and D-109 |
| — | The engine may be changed in this work if that is required to achieve the goal. | User decision log, D-121 and D-022 |
| — | End-to-end rules are binding: every scenario has a deterministic verifiable outcome (change the criterion or delete the scenario with justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | User decision log, D-122 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-123 and D-023 |

## Functional Requirements

- **FR-1**: R1: The daemon exposes one live work-event stream through the daemon API, so a connected client learns about work as it happens without asking for status repeatedly and without reading the engine's textual command output.
- **FR-2**: R2: Events are delivered to a subscribed client continuously while work runs, from the beginning of the work to its completion, not only after the work finishes.
- **FR-3**: R3: The stream carries events describing the actual actions of models and of the runtime at every work stage, and the transitions between states such as task status changes and release stage changes.
- **FR-4**: R4: Each event identifies the project, release, task and work stage it belongs to, so a client can attribute it and filter it by project.
- **FR-5**: R5: A client that subscribes while work is already running first receives the current state of that work and then receives the subsequent events, so it never observes an incomplete picture.
- **FR-6**: R6: Several clients may subscribe to the stream at the same time and each receives the same live events; one client subscribing or disconnecting never affects another client or the running work.
- **FR-7**: R7: A client disconnecting, or being unable to consume events as fast as they arrive, never blocks or slows the daemon or the running work; the daemon keeps running the work and keeps the stream available to remaining and later clients.
- **FR-8**: R8: The stream is part of the versioned daemon API: a client whose protocol version is incompatible is told clearly that the versions are incompatible instead of failing obscurely, and that refusal never stops the daemon or the running work.
- **FR-9**: R9: The standalone daemon API front describes the event stream so a third-party client author can implement a subscriber from that description alone, without reading engine code.
- **FR-10**: R10: The event stream leaves existing daemon behaviour unchanged: the daemon's own life cycle (starting, stopping and checking status) remains a direct command-line operation of the engine, and client operations continue to be performed through the daemon API.
- **FR-11**: R11: The stream reports the work that is actually executed inside the daemon's single main loop, including user messages and commands processed there, so the events match what the daemon really does.

## User Stories

- As a client author, I want to subscribe to a live work-event stream over the daemon API so that my client can show work in progress as it happens instead of polling for status.
- As a client that connects while work is already running, I want to receive the current state of that work before the live events so that I never show an incomplete picture.
- As a daemon operator, I want a slow or disconnecting client to never block the daemon or the running work so that one client cannot stall the studio.

## Acceptance Criteria

- **AC-1**: A1: While work runs, a connected client receives events describing it from start to completion without asking the daemon for status and without reading command output, as demonstrated by the repository's test gate.
- **AC-2**: A2: Events observed during a run name the project, release, task and stage, and include the actual model actions, tool actions and runtime actions together with task status changes and release stage changes, as demonstrated by the repository's test gate.
- **AC-3**: A3: A client that subscribes while work is already running receives the current state of that work first and then the subsequent events, as demonstrated by the repository's test gate.
- **AC-4**: A4: Two clients subscribed at the same time both receive the live events, and when one disconnects the other client and the running work continue and the work completes, as demonstrated by the repository's test gate.
- **AC-5**: A5: A client that declares an incompatible protocol version receives a clear statement that the versions are incompatible, and the daemon and the running work continue unaffected, as demonstrated by the repository's test gate.
- **AC-6**: A6: Review of the standalone daemon API front finds the event stream described completely: how a client subscribes, what the events carry, their ordering, the state received first by a late subscriber, disconnection behaviour and version compatibility.
- **AC-7**: A7: Existing daemon operations, the direct life-cycle operations and the work handled inside the daemon's main loop behave as before, and that work appears in the stream, as demonstrated by the repository's test gate.

## Work Packages

### 1. Live delivery and content of work events
- R1: The daemon exposes one live work-event stream through the daemon API, so a connected client learns about work as it happens without asking for status repeatedly and without reading the engine's textual command output.
- R2: Events are delivered to a subscribed client continuously while work runs, from the beginning of the work to its completion, not only after the work finishes.
- R3: The stream carries events describing the actual actions of models and of the runtime at every work stage, and the transitions between states such as task status changes and release stage changes.
- R4: Each event identifies the project, release, task and work stage it belongs to, so a client can attribute it and filter it by project.
- A1: While work runs, a connected client receives events describing it from start to completion without asking the daemon for status and without reading command output, as demonstrated by the repository's test gate.
- A2: Events observed during a run name the project, release, task and stage, and include the actual model actions, tool actions and runtime actions together with task status changes and release stage changes, as demonstrated by the repository's test gate.

### 2. Subscriber lifecycle: late join, concurrency and disconnection
- R5: A client that subscribes while work is already running first receives the current state of that work and then receives the subsequent events, so it never observes an incomplete picture.
- R6: Several clients may subscribe to the stream at the same time and each receives the same live events; one client subscribing or disconnecting never affects another client or the running work.
- R7: A client disconnecting, or being unable to consume events as fast as they arrive, never blocks or slows the daemon or the running work; the daemon keeps running the work and keeps the stream available to remaining and later clients.
- A3: A client that subscribes while work is already running receives the current state of that work first and then the subsequent events, as demonstrated by the repository's test gate.
- A4: Two clients subscribed at the same time both receive the live events, and when one disconnects the other client and the running work continue and the work completes, as demonstrated by the repository's test gate.
- A5: A client that declares an incompatible protocol version receives a clear statement that the versions are incompatible, and the daemon and the running work continue unaffected, as demonstrated by the repository's test gate.

### 3. Versioned contract and its written front
- R8: The stream is part of the versioned daemon API: a client whose protocol version is incompatible is told clearly that the versions are incompatible instead of failing obscurely, and that refusal never stops the daemon or the running work.
- R9: The standalone daemon API front describes the event stream so a third-party client author can implement a subscriber from that description alone, without reading engine code.
- A6: Review of the standalone daemon API front finds the event stream described completely: how a client subscribes, what the events carry, their ordering, the state received first by a late subscriber, disconnection behaviour and version compatibility.

### 4. Preserved daemon behaviour and faithfulness of the stream
- R10: The event stream leaves existing daemon behaviour unchanged: the daemon's own life cycle (starting, stopping and checking status) remains a direct command-line operation of the engine, and client operations continue to be performed through the daemon API.
- R11: The stream reports the work that is actually executed inside the daemon's single main loop, including user messages and commands processed there, so the events match what the daemon really does.
- A7: Existing daemon operations, the direct life-cycle operations and the work handled inside the daemon's main loop behave as before, and that work appears in the stream, as demonstrated by the repository's test gate.

## End-to-end Scope

—

## Scope Boundaries

- Real-time work-event stream as part of the documented daemon API in the engine repository
- Events describing actual model actions, tool actions, runtime actions and state transitions of tasks and releases
- Attribution of events to project, release, task and work stage
- State snapshot delivered first to a client that subscribes while work is already running
- Multiple concurrent subscribers and safe handling of client disconnection or slow consumption
- Protocol-version compatibility reporting for the stream and clear mismatch reporting
- Description of the stream within the standalone daemon API front
- Consistency with the daemon's single main loop, where user messages and commands are processed
- The SDK in its own repository
- Rewriting Forgel Code on the SDK
- The new Telegram bot in its own repository
- Removal of the legacy built-in Telegram bot, which is a separate task of this release
- User questions and answers over the API, which is a separate task of this release
- Interruption of an in-flight request over the API, which is a separate task of this release
- Real end-to-end verification of the whole daemon API, which is the final verification task of this release
- Any Telegram bot delivery mode other than the bot itself fetching messages and relaying answers as they arrive
- Changes to the release, planning or review process
- Adding a web interface or any further client surface

## Risks

- A very large number of events or a slow subscriber could overwhelm the daemon if the stream is not decoupled from the work; the requirement that a client never slows or blocks the daemon is the main correctness risk.
- Ordering and attribution of events could be lost or duplicated if the stream is fed from several places; the events must match what the daemon actually did during its running work.
- A client subscribing mid-run could see a late or partial picture; delivering the current state first and then live events is the mitigation.
- The version compatibility statement could be forgotten for the stream and the client and daemon could drift silently later.
- The written description could state temporary implementation detail; the documentation rules require stable behaviour only.
- This task declares no end-to-end run of its own; the real verification of the stream is carried by the final verification task of the release, so the stream must be reachable there.

## Open Questions

- None.

## Assumptions

- The way the stream is delivered to a local client is an implementation choice and is not prescribed by this specification.
- The stream is served by the daemon that is already running; this task does not change how the daemon is started, stopped or checked.
- Events are attributed to the project the work belongs to, and a client without a selected project can still see every event that arrives, consistent with the existing no-project mode of the client.
- Events for one work item arrive in the order in which the daemon performed the work.
- The live real end-to-end verification of the whole daemon API is performed by the final verification task of this release; this task is proven by the repository's test gate plus review of the written contract.
- Existing client operations and existing daemon behaviour are preserved; only the stream is added by this task.

## Related Documents

- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- program.yaml
- environment.yaml

## Revision History

- 1.0.0 - initial specification of the real-time work-event stream over the daemon API.
- 1.1.0 - grouped requirements and acceptance into cohesive work packages and removed implementation detail from product-behaviour statements.
- 1.2.0 - restated the Telegram delivery-mode non-goal in product terms with no delivery-mechanism detail.


## Summary

Fixed the hub lock/close deadlock in the daemon event stream and covered it with tests. In DaemonEventStream.subscribe the hub closed state is checked under the lock, the subscriber is registered and started only while the lock is held, and a subscriber rejected because the hub is already closed is closed after the lock is released, so its unregistration callback never re-acquires the held lock. Hub close and subscription are now mutually safe: a rejected subscriber is never left registered, and a subscriber registered before close is closed by the hub. Added ClosedHubTest with a test subscribing to an already closed hub (fails on the deadlock via a bounded thread wait) and a test racing concurrent subscriptions against hub close, asserting no thread hangs, the hub retains no subscribers and every socket is closed. The task test suite passes (11 tests).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `src/forgel/daemon_api.py`
- `src/forgel/event_stream.py`
- `src/forgel/forwarding.py`
- `src/forgel/preemption.py`
- `tests/test_daemon_event_stream.py`

## Commands

- `["git", "status", "--short"]` → exit 0
- `["git", "ls-files", "src/forgel", "tests", "docs/daemon-api.md"]` → exit 0
- `["wc", "-l", "docs/daemon-api.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "tests.test_command_forwarding", "tests.test_owner_message_interruption", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/event_stream.py", "src/forgel/daemon_api.py", "src/forgel/forwarding.py", "src/forgel/preemption.py", "tests/test_daemon_event_stream.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream.ClosedHubTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_event_stream"]` → exit 0

## Final Test Output

```
running tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_start"}
passed tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029586, "status": "passed", "test": "tests.test_daemon_event_stream.BoundedDeliveryTest.test_events_held_for_a_client_are_bounded_and_keep_the_newest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_start"}
running tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers
passed tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090636, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_closing_the_hub_while_subscribing_never_hangs_or_registers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_start"}
running tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang
passed tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018717, "status": "passed", "test": "tests.test_daemon_event_stream.ClosedHubTest.test_subscribing_to_a_closed_hub_does_not_hang", "type": "test_finish"}
running tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_start"}
passed tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion (0.507s)
FORGEL_TEST_EVENT {"duration": 0.506567, "status": "passed", "test": "tests.test_daemon_event_stream.LiveDeliveryTest.test_work_events_arrive_live_from_start_to_completion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_start"}
running tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every
passed tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every (0.894s)
FORGEL_TEST_EVENT {"duration": 0.893714, "status": "passed", "test": "tests.test_daemon_event_stream.ProjectScopeTest.test_one_project_scope_sees_only_that_project_and_all_sees_every", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_start"}
running tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events
passed tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events (0.371s)
FORGEL_TEST_EVENT {"duration": 0.371321, "status": "passed", "test": "tests.test_daemon_event_stream.RejoinTest.test_a_returning_client_receives_current_state_then_new_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events (0.352s)
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client
FORGEL_TEST_EVENT {"duration": 0.352129, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_late_subscriber_receives_current_state_before_live_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_start"}
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client (0.524s)
FORGEL_TEST_EVENT {"duration": 0.523528, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_a_slow_subscriber_never_blocks_work_or_another_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_start"}
running tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running
passed tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running (0.472s)
FORGEL_TEST_EVENT {"duration": 0.472372, "status": "passed", "test": "tests.test_daemon_event_stream.SubscriberLifecycleTest.test_two_subscribers_and_one_disconnecting_keep_work_running", "type": "test_finish"}
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_start"}
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly (0.207s)
FORGEL_TEST_EVENT {"duration": 0.206965, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_an_incompatible_version_on_the_stream_is_reported_clearly", "type": "test_finish"}
running tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_start"}
passed tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream (0.542s)
FORGEL_TEST_EVENT {"duration": 0.541639, "status": "passed", "test": "tests.test_daemon_event_stream.VersionAndMainLoopTest.test_main_loop_messages_and_commands_appear_in_the_stream", "type": "test_finish"}

----------------------------------------------------------------------
Ran 11 tests in 4.009s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 11, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: src/forgel/event_stream.py
- read_file: tests/test_daemon_event_stream.py
- search_files: class (ProgressWatch|AllProjectsWatch)|def (attach|start|stop) @ src/forgel/progress.py
- read_file: src/forgel/progress.py
- edit_file: src/forgel/event_stream.py — Avoid closing a subscriber while holding the hub lock and make close/subscribe mutually safe
- search_files: class FrameReader @ src/forgel/forwarding.py
- read_file: src/forgel/forwarding.py
- edit_file: tests/test_daemon_event_stream.py — Add regression tests for closed-hub subscription and the close/subscribe race
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_event_stream.ClosedHubTest', '-v'] — Verify the deadlock fix with the new closed-hub tests
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_event_stream'] — Run the task test suite to confirm the stream still passes end to end
