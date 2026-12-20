# Agent Run: Stream real-time work events over the daemon API

- Task: `20261219004119_stream-real-time-work-events-over-the-da`
- Status: `done`
- Repository: `main`
- Steps: 65
- Finished: 2026-12-20T05:33:36+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The stream is exposed on the existing daemon socket as the contract operation `subscribe`, with an optional `project` filter and no separate endpoint.
- A subscriber acknowledges with a `subscribed` frame followed by `event` frames; a subscription has no terminal result frame until the client disconnects.
- Delivery to a slow subscriber is best-effort: its oldest pending events are dropped rather than delaying the daemon or other subscribers.
- Main-loop client requests, owner messages and commands are recorded as runtime activity events so they appear in the stream in the same order as other work.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 65
- Estimated input tokens (all calls): 9608932
- Provider input/output tokens: 11918039 / 84221
- Provider cache hit/miss tokens: 11739264 / 178775
- Estimated prompt at the end: 197719 tokens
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

Implemented the daemon's live work-event stream as part of the versioned daemon API. The contract now defines a `subscribe` operation that acknowledges a subscriber with a `subscribed` frame and streams `event` frames carrying project, release, task and work-stage attribution. Events cover snapshots of current work, runtime/model/tool activities, continuing activity progress, task status and release stage transitions, and idle state. A late subscriber receives a snapshot of current state and recent recorded actions before live events; each subscriber has its own bounded queue and watcher so concurrent clients, disconnections and slow readers never block the daemon or running work. Client requests, commands and owner messages processed by the daemon main loop are recorded as runtime activities and appear in the stream. Version-incompatible subscriptions receive the structured `version_mismatch` result without disturbing the daemon or its work. Updated the standalone daemon API document to describe subscribing, event contents, ordering, snapshot-first delivery, disconnection behaviour and version compatibility.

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

## Final Test Output

```
......
----------------------------------------------------------------------
Ran 6 tests in 2.968s

OK

```

## Actions

- bash: ls docs/program/agent/ | grep stream-real-time | head -20; echo ---; wc -l docs/program/agent/20261219004119_stream-real-time-work-events-over-the-da.transcript.jsonl; echo ---; git status --short | head -40 — Inspect prior attempt artifacts and working tree state
- bash: ls src/forgel/ | head -80; echo ---; wc -l docs/daemon-api.md docs/engine-behaviour.md — List engine source modules and docs
- list_files — List engine modules to locate daemon API code
- run: ['git', 'status', '--short'] — Check working tree state left by previous attempt
- run: ['git', 'ls-files', 'src/forgel', 'tests', 'docs/daemon-api.md'] — List tracked engine source and tests
- run: ['wc', '-l', 'docs/daemon-api.md'] — Check size of daemon API doc
- read_file: src/forgel/daemon_api.py
- read_file: docs/daemon-api.md
- read_file: src/forgel/daemon.py
- read_file: src/forgel/live.py
- read_file: src/forgel/activity.py
- search_files: daemon_api @ src/forgel — Find where daemon API is served
- search_files: api_version|validate_request|result_frame @ src/forgel — Find API serving implementation
- read_file: src/forgel/forwarding.py
- read_file: src/forgel/progress.py
- read_file: src/forgel/daemon.py
- read_file: tests/test_daemon_api.py
- search_files: activity\.(begin|step|action|transition)\( @ src/forgel — Find where work actions and transitions are journaled
- search_files: class Test|def test_ @ tests/test_daemon_api.py — Review existing daemon API tests
- read_file: src/forgel/tasks.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/preemption.py
- search_files: stream|subscribe|event @ src/forgel *.py — Locate existing stream/subscription concepts
- read_file: tests/test_daemon_api.py
- read_file: tests/test_activity_stream.py
- read_file: tests/test_daemon_api.py
- run: ['python3', '-c', "import re,pathlib\nfor p in ['src/forgel/agent.py','src/forgel/coding_agent.py','src/forgel/planner.py','src/forgel/release_train.py','src/forgel/specs.py','src/forgel/task_qa.py','src/forgel/task_review.py','src/forgel/controller.py']:\n    t=pathlib.Path(p).read_text()\n    n=t.count('work='); m=t.count('work_id=')\n    print(p, 'work=',n, 'work_id=',m)"] — Check whether activity records carry work attribution
- read_file: src/forgel/activity.py
- search_files: work= @ src/forgel *.py — Check activity work attribution usage
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/preemption.py
- read_file: src/forgel/client_cli.py
- search_files: _running_daemon|run_daemon\( @ tests — Find existing daemon loop test patterns
- read_file: tests/test_daemon.py
- read_file: tests/test_owner_message_interruption.py
- read_file: tests/test_command_forwarding.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- search_files: ^STAGES|STAGES = @ src/forgel/state.py — Inspect work stage names
- search_files: stage="[^"]+" @ src/forgel *.py — Collect activity stage names used across engine
- search_files: assertEqual\(set\(|keys\(\)|event\] @ tests/test_progress.py — Check existing progress event contract assertions
- search_files: "event":|event\[|assertEqual\(.*event @ tests/test_activity_stream.py — Check activity stream event assertions
- search_files: execute_request\(|serve_pending\(|take_pending_request\(|DaemonRequestServer\( @ tests — Find tests interacting with daemon request server internals
- search_files: API_VERSION|CLIENT_OPERATIONS|OPERATIONS|subscribe|stream @ docs/daemon-api.md — Check current doc references
- read_file: src/forgel/session.py
- search_files: def resolve_project|def list_projects|workspace @ src/forgel/projects.py — Inspect project resolution helpers
- search_files: def project_for|project_for|project-for @ src/forgel — Find folder-to-project resolution helper for command attribution
- search_files: ^def (list_tasks|latest_task|get_task|next_pending_task|active_task|current_task) @ src/forgel/tasks.py — Inspect task listing helpers for snapshot
- search_files: ^def (list_releases|load_release|active_release|current_release) @ src/forgel/release_train.py — Inspect release listing helpers for snapshot
- read_file: src/forgel/tasks.py
- read_file: src/forgel/release_train.py
- search_files: def active_release|current release|def current_release|def active_work @ src/forgel/release_train.py — Find active release helper
- search_files: db_path|ledger.sqlite3|state_dir @ src/forgel/config.py — Confirm ledger path under engine home
- read_file: src/forgel/project_resolution.py
- read_file: tests/test_daemon_api.py
- read_file: tests/test_daemon_api.py
- search_files: api_version|API_VERSION|supported_versions @ tests — Find all tests asserting contract version
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/task_qa.py
- search_files: journal_path|activity\.jsonl|read_new @ tests — Check tests asserting activity journal contents
- search_files: serve_pending|DaemonRequestServer|forwarding\.forward @ tests/test_activity_stream.py — Check if activity stream tests use daemon request server
- read_file: tests/test_activity_stream.py
- read_file: tests/test_daemon_command_surface_gate.py
- search_files: CLIENT_OPERATIONS|daemon_api\.OPERATIONS|COMMAND_OPERATION|base client operations @ tests — Find tests constraining operation set
- read_file: src/forgel/project_resolution.py
- read_file: src/forgel/tasks.py
- search_files: class Ledger|def __init__|def close|def __enter__ @ src/forgel/ledger.py — Check Ledger lifecycle API
- read_file: src/forgel/projects.py
- read_file: tests/test_activity_stream.py
- read_file: tests/test_owner_message_interruption.py
- read_file: src/forgel/artifacts.py
- read_file: src/forgel/tasks.py
- read_file: tests/test_command_forwarding.py
- edit_file: src/forgel/daemon_api.py — Add the stream subscription operation to the daemon API contract
- edit_file: src/forgel/daemon_api.py — Declare the stream subscription parameters
- edit_file: src/forgel/daemon_api.py — Provide stream acknowledgement and event frame builders in the contract
- write_file: src/forgel/event_stream.py — Implement the real-time work-event stream hub, attribution and snapshots
- edit_file: src/forgel/forwarding.py — Wire the daemon event stream into the request server
- edit_file: src/forgel/forwarding.py — Create the event stream hub with the request server
- edit_file: src/forgel/forwarding.py — Keep subscribed connections open while closing ordinary ones
- edit_file: src/forgel/forwarding.py — Handle stream subscription requests separately from one-shot operations
- read_file: src/forgel/forwarding.py
- edit_file: src/forgel/forwarding.py — Record daemon-handled requests in the activity journal for the stream
- edit_file: src/forgel/forwarding.py — Finish the recorded request action and close subscribers with the server
- edit_file: src/forgel/preemption.py — Keep a stream connection open when a subscription is accepted at a step boundary
- edit_file: docs/daemon-api.md — Introduce the event stream in the daemon API document
- edit_file: docs/daemon-api.md — State that the stream belongs to the documented contract version
- edit_file: docs/daemon-api.md — List the stream frames in the reply frame table
- edit_file: docs/daemon-api.md — List the stream frames in the reply frame table
- edit_file: docs/daemon-api.md — Document the live work-event stream contract for client authors
- read_file: src/forgel/release_train.py
- search_files: ^def release_tasks|^def release_path @ src/forgel/release_train.py — Check release helpers needed by save_release
- search_files: class ProjectLayout|def detect|self\.control|self\.root|def artifact @ src/forgel/layout.py — Understand project layout paths for test context and control repo
- read_file: src/forgel/layout.py
- write_file: tests/test_daemon_event_stream.py — Add tests for the live work-event stream acceptance criteria
- edit_file: tests/test_daemon_event_stream.py — Avoid asserting an empty operation field on an unvalidated request
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_event_stream', '-v'] — Run the new event stream tests
- edit_file: tests/test_daemon_event_stream.py — Assert the runtime action brackets the agent's answer in stream order
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_event_stream', '-v'] — Re-run the new event stream tests
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', 'tests.test_command_forwarding', 'tests.test_owner_message_interruption', '-v'] — Run existing daemon, forwarding and preemption tests affected by the change
- search_files: class ScriptedModelClient @ src/forgel/model.py — Check scripted model client behavior for a real work stream test
- read_file: src/forgel/model.py
- edit_file: docs/daemon-api.md — Align the activity event description with what the stream emits
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_event_stream'] — Confirm the new tests still pass after the doc adjustment
- read_file: Makefile
- search_files: create_project|Ledger\(|projects\. @ tests/test_command_forwarding.py — Check whether existing forwarding tests use a project ledger
- search_files: DaemonRequestServer|serve_pending|execute_request @ tests — Ensure no other existing tests touch changed daemon server paths
- edit_file: docs/daemon-api.md — Clarify the timestamp sentence in the stream documentation
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel/event_stream.py', 'src/forgel/daemon_api.py', 'src/forgel/forwarding.py', 'src/forgel/preemption.py', 'tests/test_daemon_event_stream.py'] — Verify the changed modules compile cleanly
