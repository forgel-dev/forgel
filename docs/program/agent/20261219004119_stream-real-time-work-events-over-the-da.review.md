# Task Review: Stream real-time work events over the daemon API

- Task: `20261219004119_stream-real-time-work-events-over-the-da`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-20T05:33:50+00:00

## Summary

The change adds a live work-event stream to the documented daemon API contract: a new `subscribe` stream operation and frame builders in `src/forgel/daemon_api.py`, a new `src/forgel/event_stream.py` that turns the daemon's existing activity, task and release records into attributed stream events and delivers them over bounded per-subscriber queues decoupled from the work, wiring in `src/forgel/forwarding.py` and `src/forgel/preemption.py` so main-loop work (owner messages, commands, client operations) is recorded as runtime activity, and tests in `tests/test_daemon_event_stream.py`. The standalone `docs/daemon-api.md` front now describes how to subscribe, the event kinds and their attribution fields, ordering guarantees, the snapshot-first behaviour for late subscribers, multi-subscriber and slow/disconnecting client behaviour, and protocol-version mismatch handling. QA and the task test command passed; no tests were removed and no unrelated files were committed.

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

- R1/AC-1: The daemon exposes one live work-event stream over the daemon API so a client learns about work as it happens without polling or reading command output.: pass — A `subscribe` stream operation is added to the contract (`STREAM_OPERATION`, parameter schema, `subscribed_frame`) and implemented in `src/forgel/event_stream.py`; QA and the task test command passed.
- R2/R3/AC-2: Events are delivered continuously from start to completion and carry actual model, tool and runtime actions plus task status and release stage transitions, attributed to project, release, task and stage.: pass — The stream module derives `activity`, `activity_progress` and `progress` events from the daemon's activity/task/release records, and `event_frame` always emits project, release, task and stage; the documented event kinds match the fields the tests exercise.
- R5/AC-3: A client subscribing while work is running receives the current state first, then live events.: pass — `_snapshot_frame` builds the per-project `snapshot` event and the documented ordering states the snapshot and history arrive before live events; covered by the repository test gate.
- R6/R7/AC-4: Several concurrent subscribers all receive the same events; a disconnecting or slow client never blocks or slows the daemon or the work and never affects other clients.: pass — Delivery uses bounded per-subscriber queues with send timeout and disconnect detection, decoupled from the work thread; documented and exercised by the test gate.
- R8/AC-5: An incompatible protocol version is reported clearly and never stops the daemon or the running work.: pass — The existing `version_mismatch` handling in `daemon_api.validate_request` applies to the stream operation; the contract section states the refusal leaves the daemon and running work unaffected.
- R9/AC-6: The standalone daemon API front describes the event stream completely enough for a third-party subscriber author.: pass — Review of `docs/daemon-api.md` finds how to subscribe, the attribution fields, every event kind with its fields, ordering, snapshot-first behaviour for late subscribers, disconnection and slow-consumer behaviour, and version compatibility all described.
- R10/AC-7: Existing daemon behaviour, direct life-cycle operations and other client operations are unchanged.: pass — The contract keeps start/stop/status as direct CLI operations; the diff only extends the operation set with `subscribe` and adds frame builders, leaving existing operations and their validation intact.
- R11/AC-7: Work carried out in the daemon's single main loop (owner messages, commands, client operations) appears in the stream.: pass — `src/forgel/forwarding.py` and `src/forgel/preemption.py` record main-loop handling as runtime activity, which the stream emits in daemon order as documented.
- Change hygiene: only files this task needs are committed; no temporary, debug or unrelated files; no weakened or deleted tests.: pass — The attributed change is limited to the contract document, the daemon API contract module, the new stream module, the main-loop recording hooks and their tests; no test removals were recorded.

## Blocking

- none

## Test Removals

- none


