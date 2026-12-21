# Task Review: Stream real-time work events over the daemon API

- Task: `20261219004119_stream-real-time-work-events-over-the-da`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T00:19:00+00:00

## Summary

The task adds a versioned live work-event stream to the daemon API: a `subscribe` operation with an acknowledgement frame and per-event frames carrying project/release/task/stage attribution, a new event-stream server that delivers snapshot-then-live events from the work's own records on bounded per-subscriber queues so slow or disconnecting clients never block work, runtime activity recording in the preemption and forwarding paths so main-loop work (owner messages, commands, client operations) appears in the stream, and a documented contract section in docs/daemon-api.md covering subscription, event kinds and fields, ordering, late-subscriber state, disconnection and version compatibility. Unit tests exercise the contract through real socket subscribers (streaming during work, attribution, late join, two concurrent subscribers with one disconnecting, version mismatch rejection, preserved daemon behaviour). The specification declares no end-to-end run for this task (carried by the release's final verification task), so the repository test gate plus review of the written contract is the declared proof; QA and the task test command passed and no tests were removed. Documentation describes stable behaviour and contracts without volatile implementation detail, and the diff adds no feature outside the specification's scope.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/daemon-api.md`
- `src/forgel/daemon_api.py`
- `src/forgel/event_stream.py`
- `src/forgel/forwarding.py`
- `src/forgel/preemption.py`
- `tests/test_daemon_event_stream.py`

## Requirements

- FR-1 / R1 / AC-1: The daemon exposes one live work-event stream through the daemon API so a client learns about work as it happens without polling or reading command output.: pass — New `subscribe` operation in daemon_api with a `subscribed` acknowledgement and `event` frames, served by event_stream; tests subscribe over a real socket and read events without issuing status requests.
- FR-2 / R2 / AC-1: Events are delivered continuously from the start of work to its completion, not only afterwards.: pass — Delivery is fed from the work's own records as it proceeds via bounded per-subscriber queues drained by a sender; tests read events while work runs and through completion.
- FR-3 / R3 / AC-2: The stream carries actual model, tool and runtime actions plus task status and release stage transitions.: pass — `activity`, `activity_progress` and `progress` event kinds sourced from the activity journal, task and release records; runtime actions are recorded by the forwarding and preemption paths.
- FR-4 / R4 / AC-2: Each event identifies project, release, task and work stage.: pass — `event_frame` always emits `project`, `release`, `task` and `stage`; the snapshot and progress/activity builders fill them from the active work; the contract table documents each field.
- FR-5 / R5 / AC-3: A late subscriber first receives the current state of running work, then subsequent events.: pass — A `snapshot` frame per in-scope project is emitted before live events, carrying tasks, releases and the active work; documented in the contract and exercised by tests.
- FR-6 / R6 / AC-4: Several clients can subscribe concurrently and share the same events; one subscribing or disconnecting never affects another or the work.: pass — Each subscriber holds its own queue and sender thread; tests subscribe two clients and verify both receive the events and that one disconnecting leaves the other and the work intact.
- FR-7 / R7 / AC-4: A slow or disconnecting client never blocks or slows the daemon or the work.: pass — Bounded queue that drops the oldest pending events, non-blocking enqueue and a send timeout on the sender; documented as behaviour ('may miss events it fell behind on').
- FR-8 / R8 / AC-5: The stream is versioned and an incompatible protocol version is reported clearly without stopping the daemon or the work.: pass — `subscribe` goes through the same `validate_request`/`version_mismatch` path as every operation; the contract states the mismatch behaviour; tests assert the structured `version_mismatch` and that the daemon keeps serving.
- FR-9 / R9 / AC-6: The standalone daemon API front describes the event stream completely so a third-party author can implement a subscriber.: pass — docs/daemon-api.md names the `subscribed` and `event` frame types, the `subscribe` request and its parameter, the attribution fields, every event kind with its fields, ordering guarantees, late-subscriber state, disconnection behaviour and version compatibility.
- FR-10 / R10 / AC-7: Existing daemon behaviour, the direct life-cycle operations and main-loop work are unchanged and appear in the stream.: pass — Start/stop/status remain direct commands outside the contract; tests confirm existing operations still work; the forwarding and preemption paths record runtime activities for main-loop work.
- FR-11 / R11 / AC-7: The stream reports the work actually executed inside the daemon's single main loop, including owner messages and commands.: pass — Runtime activities are appended to the project's activity journal from the preemption checkpoint and the request-serving path, so streamed events mirror what the daemon actually handled.
- Documentation rules: the contract states behaviour and stable interfaces, never volatile implementation details such as timings, bounds or internal structure.: pass — The added section describes frames, fields, ordering, snapshot-first, disconnection and version behaviour; queue bounds, send timeouts and attribution TTL live only in code comments, not in documentation.
- No tests were weakened or deleted, and no documentation-reading test was added.: pass — The attributed change adds a new test module; no test removals were reported and the documented contract is judged by review, not by an automated check.
- Scope: the change adds only the real-time event stream and no unrequested feature.: pass — The `subscribe` operation, the event-stream module, runtime activity recording needed for main-loop attribution, the contract section and their tests are all within the specification; user questions/answers, interruption APIs, the SDK, Forgel Code and the Telegram bot are untouched.

## Blocking

- none

## Test Removals

- none


