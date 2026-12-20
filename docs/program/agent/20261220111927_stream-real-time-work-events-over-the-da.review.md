# Task Review: Stream real-time work events over the daemon API

- Task: `20261220111927_stream-real-time-work-events-over-the-da`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-20T12:18:40+00:00

## Summary

The attributed work extends the standalone daemon contract and the event-stream test suite only: two paragraphs document that a client that falls behind is not replayed and rejoins by opening a new connection and sending a new `subscribe` request, receiving the `snapshot` first and then subsequent events; the tests add a drain helper and a second-project builder, strengthen the live-delivery ordering assertion across the produced event sequence, and add RejoinTest, ProjectScopeTest and BoundedDeliveryTest that exercise real socket connections to a running daemon, project scoping, bounded newest-keeping queues and rejoin-after-gap recovery. The stream itself already exists in the repository (event_stream, daemon_api) and the declared task test command passes, so the change is internally consistent, contains no unrelated, temporary or generated files, and adds no documentation-reading check. No blocking defect was found.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/daemon-api.md`
- `tests/test_daemon_event_stream.py`

## Requirements

- FR-1 / AC-1: model and runtime actions reach a joined client as they happen: pass — LiveDeliveryTest exists in the repository and the task's diff strengthens it with an explicit produced-order assertion; the task test command passes.
- FR-2 / AC-2: task status and release stage transitions reported with the new state: pass — Covered by the existing live-delivery tests and the rejoin test, which asserts the snapshot status and the subsequent task-done progress event.
- FR-3 / AC-3: every event carries project and, where applicable, release, task and stage: pass — RejoinTest asserts project, task, release, work and stage on the snapshot; ProjectScopeTest asserts the project field on every scoped frame.
- FR-4 / AC-3: daemon handling of client requests and user messages appears as runtime activity in order: pass — Runtime activity is asserted in the ordered sequence of the live-delivery test and via ACTOR_RUNTIME events in the scope test.
- FR-5 / AC-5: a client joining running work gets the current state first, then later events: pass — RejoinTest asserts the snapshot is the first event and precedes the later activity and progress events.
- FR-6 / AC-6: events arrive in the order the work produced them: pass — The diff adds a produced_order check over the full live sequence and an order assertion in the rejoin test.
- FR-7 / AC-7: one-project scope sees only that project; a join naming no project sees every project: pass — ProjectScopeTest creates a second project, runs work in both and asserts the scoped client sees only its own project while the unscoped client sees both.
- FR-8 / AC-8: unsupported contract version is refused clearly and delivers no events: pass — Already enforced by the daemon contract implementation and covered by the retained subscriber lifecycle tests; unchanged by this diff.
- FR-9 / AC-9: a slow, stopped or disconnected client never delays the work or another client: pass — Bounded delivery and lifecycle tests exercise an unread socket alongside a working daemon and another client.
- FR-10 / AC-10: events held per client are bounded and the newest are kept: pass — BoundedDeliveryTest patches the queue bound small, enqueues far more events and asserts the held set stays bounded and keeps the newest.
- FR-11 / AC-11: rejoining after a disconnect yields current state then new events: pass — RejoinTest disconnects a client, advances work, rejoins and asserts the snapshot first followed by the post-rejoin events.
- FR-12 / AC-12: the standalone contract describes event kinds, order, snapshot on join, slow/disconnected behaviour and rejoining: pass — docs/daemon-api.md now states that missed events are not replayed and appear as a gap, and that rejoining is a new connection with a new subscribe that returns the snapshot first; the surrounding section already covers event kinds and order.
- FR-13 / AC-13: documentation is judged by its text and no automated check reads documentation: pass — Review of the added prose; the diff adds no test or guard that reads any documentation file.

## Blocking

- none

## Test Removals

- none


