# Task Review: Keep live work activity in the order it happened

- Task: `20261217215138_keep-live-work-activity-in-the-order-it-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T22:08:01+00:00

## Summary

The change alters the live journal painter so that a status entry (an activity or another action) that arrives while an earlier action's outcome is still unknown is queued behind it instead of being written ahead of it, and the pending queue is now drained strictly in order (writing only the settled prefix and stopping at the first still-running started action). This fixes exactly the reordering defect the task describes: previously `_settle_pending` skipped a still-running action and wrote later entries immediately, so entries of different kinds and release-stage changes could appear before the work that actually preceded them. The new `tests/test_live_order.py` exercises the real client screen and session over a stub engine, driving task changes, tool activity and stage changes through one answer and asserting occurrence order and positional stability of already-shown entries, plus the resting state. The change is confined to the client, adds no new entry kinds or state sources, introduces no bound or drop rule, and removes or weakens no existing test.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `forgel_code/screen.py`
- `tests/test_live_order.py`

## Requirements

- R1: Every live status entry (task change, tool activity, release-stage change) is presented in the order it actually occurred, newest after older.: pass — Queued entries are appended in arrival order and `_settle_pending` now writes only a strict prefix of the pending list, so a later entry can no longer be written ahead of an earlier still-running action.
- R2: Entries already shown keep their relative position; later updates never insert before an earlier one.: pass — Written entries are gone from `self.pending`, and new entries are only appended to the tail of the queue, so already-shown rows are never rewritten or reordered.
- R3: A task change, a tool activity and a release-stage change arriving for the same answer are listed in occurrence order with the stage change after earlier entries.: pass — Both ACTION and ACTIVITY entries are held behind a live started action and released in queue order once it settles; the new client test drives this exact sequence through the real session and screen.
- R4: The resting status may summarise current state without disturbing the shown order.: pass — The resting state section is untouched and the journal rows are written once and never rewritten, so the summary cannot reorder them.
- R5: Existing live-work behaviour preserved (entries appear unprompted, same kinds carry the same content, existing live-activity unit tests keep passing, none removed or weakened).: pass — Content and rendering paths are unchanged for settled entries; the only behavioural change is holding status entries behind a pending action. No test was removed, skipped or weakened, and the added file is a new test module.
- A1: Task change, tool activity and release-stage change for one answer appear in order, stage change after preceding entries.: pass — Covered by `test_task_change_tool_activity_and_stage_change_keep_their_order`, which asserts strict ordering and uniqueness of each entry in the rendered screen.
- A2: Subsequent updates do not reorder already-shown entries.: pass — Queue append-only and prefix-drain semantics guarantee stability; exercised by the ordering assertions across multiple updates in the new tests.
- A3: Final resting status may summarise current state while entries keep their shown order.: pass — Entries that led to the resting state are written into the terminal journal in order and are not re-rendered when the status settles.
- A4: Client unit suite covering live activity runs green, with no live-activity test removed, skipped or weakened.: pass — QA reports the task test command passing and no removals were detected in the attributed commit.
- Change confined to the client repository; no new entry kind, state source, buffer bound, drop rule, or engine-contract change.: pass — Only `forgel_code/screen.py` and a new client test file are touched; no limit, deduplication, or engine-side change is introduced.

## Blocking

- none

## Test Removals

- none


