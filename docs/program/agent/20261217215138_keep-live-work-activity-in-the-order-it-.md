# Agent Run: Keep live work activity in the order it happened

- Task: `20261217215138_keep-live-work-activity-in-the-order-it-`
- Status: `done`
- Repository: `code`
- Steps: 38
- Finished: 2026-12-17T22:07:28+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Ordering is established from the order entries reach the client, as the specification's assumption allows; no engine-side timestamps are added.
- Answer text streaming is left as before per R5; the ordering guarantee applies to status entries (task changes, tool activity, release-stage changes) named in R1 and R3.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 38
- Estimated input tokens (all calls): 3741753
- Provider input/output tokens: 4603366 / 45423
- Provider cache hit/miss tokens: 4490496 / 112870
- Estimated prompt at the end: 126579 tokens
- State: not needed

## Specification (`docs/program/specs/20261217215138_keep-live-work-activity-in-the-order-it-.md`)

# Task Spec: Keep live work activity in the order it happened

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep live work activity in the order it happened |
| Project | — |
| Task | `20261217215138_keep-live-work-activity-in-the-order-it-` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-17T21:51:58+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the client's live view of running work, status entries of different kinds — task changes, tool activity and release-stage changes — do not reliably appear in the order they actually occurred, and later updates can move or reorder entries that were already shown, so the owner cannot follow the work as it happened and the newest state may appear before older ones.

**Outcome:** Every status entry shown in the client's live work view appears in the order in which it actually occurred, stays in that order as later entries arrive, and the newest state is always presented after the older ones, while the resting status may still summarise the current state and the client's live-activity unit tests pass green.

## Product Intent

The owner watches a release move forward in the client in real time without asking: the real actions of the models and the runtime, the task status changes and the release stage transitions arrive continuously (D-066, D-039), and the live view must read as a truthful chronological account of that work rather than a collection that reshuffles itself.

## User Experience

While work runs, the owner sees task changes, tool activity and release-stage changes appear in the order they happened; each new entry is added after the ones already seen and nothing that was already shown jumps to another position. When the work settles, the view may summarise the current state (current task, last completed, next in queue, current release stage) without the history of that summary appearing out of order.

## Roadmap

—

## Goals

- The live work view of the client shows its entries in the order they actually occurred.
- Once an entry is shown it keeps its position as later entries arrive, so the newest state is always after the older ones.
- Entries of different kinds that arrive for the same answer are interleaved in occurrence order, not grouped by kind.
- The resting status can still summarise the current state without disturbing the shown order.
- The client's live-activity unit tests remain green and unweakened.

## Non-Goals

- Changing which entries the engine emits, their content, their wording or the moment they are emitted
- Changing the compact project-scoped work state section at start (current task, last completed with count, next in queue with count)
- Adding a new kind of live entry or a new state source
- Changing the live indicator that a request is being processed
- Changing the interactive project scope modes or the task list view
- Touching the engine repository or its message stream contract
- Adding any limit, buffer bound or drop rule that discards live entries

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-066: The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | Owner message, item 1 of 'Новые замечания в работу' |
| — | D-039: The client must show current progress on the task or release in real time. | Owner message, item 3 of the second remarks batch |
| — | D-070: The client must show a persistent, live-updating indicator of the current action while a request is processed. | Owner message, item 5 |
| — | D-032: Startup must not print the entire history of completed tasks; a dedicated section of at most two rows shows the current task, the last completed with a count and the next task in the queue with a count. | Owner message 'Замечания по Forgel Code', item 1 |
| — | D-002: The client is a thin UI over the engine's parameterized commands and does not call the model, read project files or run checks itself. | User, 2026-11-16 18:31 |
| — | D-019: Verification must be a full end-to-end run in a real terminal covering the main usage scenarios. | Owner message, 2026-12-02 |
| — | D-023: Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | Owner message on the README test |

## Functional Requirements

- **FR-1**: R1: Every status entry shown in the client's live work view — a task change, a tool activity and a release-stage change alike — is presented in the order in which it actually occurred, and the newest state is always presented after the older ones.
- **FR-2**: R2: Entries that have already been shown keep their relative position as later entries arrive: a later update never inserts an entry before an earlier one and never reshuffles entries that are already displayed.
- **FR-3**: R3: When a task change, a tool activity and a release-stage change all arrive for the same answer, the live view lists all three in the order they happened, with the release-stage change appearing after the entries that preceded it.
- **FR-4**: R4: When the work settles, the resting status may still summarise the current state without disturbing the order in which the entries that led to it were shown.
- **FR-5**: R5: The live work view keeps its existing behaviour apart from the ordering: entries still appear on their own while work runs without the owner asking, the same kinds of entry carry the same content as before, and the client's existing unit tests covering live activity keep passing with none removed or weakened.

## User Stories

- As the owner watching a release, I want task changes, tool activity and release-stage changes to appear in the order they happened, so that I can follow the work as it progresses.
- As the owner watching a release, I want entries that were already shown to stay where they are as new ones arrive, so that the newest state is always below the older ones and the view never appears to jump back.
- As the owner reading the settled view, I want the resting status to still tell me the current state, so that the summary stays useful without hiding the order of steps that produced it.

## Acceptance Criteria

- **AC-1**: A1: When a task change, a tool activity and a release-stage change all arrive for the same answer, the live view lists them in the order they happened, with the release-stage change after the entries that preceded it.
- **AC-2**: A2: Subsequent updates do not reorder entries that were already shown; entries already displayed keep their relative position as new ones are added after them.
- **AC-3**: A3: The final resting status may still summarise the current state, and the entries that led to it remain in the order they were shown.
- **AC-4**: A4: The client unit suite covering live activity runs green, with no live-activity test removed, skipped or weakened.

## Work Packages

### 1. All requirements
- R1: Every status entry shown in the client's live work view — a task change, a tool activity and a release-stage change alike — is presented in the order in which it actually occurred, and the newest state is always presented after the older ones.
- R2: Entries that have already been shown keep their relative position as later entries arrive: a later update never inserts an entry before an earlier one and never reshuffles entries that are already displayed.
- R3: When a task change, a tool activity and a release-stage change all arrive for the same answer, the live view lists all three in the order they happened, with the release-stage change appearing after the entries that preceded it.
- R4: When the work settles, the resting status may still summarise the current state without disturbing the order in which the entries that led to it were shown.
- R5: The live work view keeps its existing behaviour apart from the ordering: entries still appear on their own while work runs without the owner asking, the same kinds of entry carry the same content as before, and the client's existing unit tests covering live activity keep passing with none removed or weakened.
- A1: When a task change, a tool activity and a release-stage change all arrive for the same answer, the live view lists them in the order they happened, with the release-stage change after the entries that preceded it.
- A2: Subsequent updates do not reorder entries that were already shown; entries already displayed keep their relative position as new ones are added after them.
- A3: The final resting status may still summarise the current state, and the entries that led to it remain in the order they were shown.
- A4: The client unit suite covering live activity runs green, with no live-activity test removed, skipped or weakened.

## End-to-end Scope

—

## Scope Boundaries

- Ordering of the live work view entries in the client: the order in which they are displayed and the stability of that order as more entries arrive
- All three kinds of live entry: task changes, tool activity and release-stage changes
- The transition from the live entries to the resting summary of the current state when work settles
- The client's unit tests covering live activity
- Changing which entries the engine emits, their content, their wording or the moment they are emitted
- Changing the compact project-scoped work state section at start (current task, last completed with count, next in queue with count)
- Adding a new kind of live entry or a new state source
- Changing the live indicator that a request is being processed
- Changing the interactive project scope modes or the task list view
- Touching the engine repository or its message stream contract
- Adding any limit, buffer bound or drop rule that discards live entries

## Risks

- If an entry's occurrence time is not carried with it and the engine can deliver a later-occurring entry before an earlier-occurring one, the client alone cannot recover the true order; the specification then relies on arrival order, which must be recorded as a gap rather than papered over.
- A summary refresh that rebuilds the live section could reorder or replace already-shown entries; the implementation must distinguish appending a new entry from restating the current status.
- Grouping entries by kind (all task changes, then all tool activity, then all release-stage changes) would satisfy the appearance of a list but break the occurrence order and must be rejected.
- Adding a de-duplication or buffer bound while fixing ordering would silently drop live entries and contradict the rule that no limit or counter interrupts the flow.
- A fix that only orders the unit-test fixtures but not the displayed live view would pass A4 while leaving the real terminal experience unchanged; the named terminal scenario exercises the real client.

## Open Questions

- None.

## Assumptions

- Each live entry carries the information needed to place it at the point in time it occurred, or, where it does not, arrival at the client follows the occurrence order; therefore ordering can be established from what the client already receives without new engine data.
- The client already renders live entries as they arrive; the defect is that entries of different kinds and later snapshots are inserted or reordered rather than appended in occurrence order.
- The resting summary of the current state is a separate, later status of the view and may summarise the current state without being treated as a live entry.
- Entries of different kinds that arrive together belong to the same answer and keep the order in which they occurred relative to one another.

## Related Documents

- docs/engine-contract.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification of live work activity ordering in the client


## Summary

The live work view now keeps status entries in the order they occurred. In the journal painter, a status entry (a task change, tool activity or release-stage change) that arrives while an earlier tool action is still awaiting its outcome is held behind that action instead of being written ahead of it, and held entries are written in occurrence order once what stands ahead of them has settled. Entries already written are never rewritten, moved or duplicated. Added tests covering task change → tool activity → stage change in one answer, tool activity arriving before a task change, already-shown entries keeping their position as later entries arrive, and the resting section summarising the current state without reordering the entries. Existing live-activity suites (test_live_activity, test_actions, test_live_work, test_in_flight_indicator) still pass unchanged.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `forgel_code/screen.py`
- `tests/test_live_order.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_live_activity", "tests.test_live_work", "tests.test_actions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_order", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_order", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_order", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_order", "tests.test_live_activity", "tests.test_actions", "tests.test_live_work", "tests.test_in_flight_indicator"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_order"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_order"]` → exit 0

## Final Test Output

```
....
----------------------------------------------------------------------
Ran 4 tests in 15.598s

OK

```

## Actions

- search_files: def report_action|def _live|self\.pending|_settle_pending|def add_live|live_entries|LIVE_ @ forgel_code — locate the live activity handling I edited
- recall — see what edits were applied in steps 30-31
- read_file: forgel_code/screen.py — read the action/activity reporting code
- read_file: forgel_code/screen.py — read the composition/pending block handling
- search_files: ^ACTION|^ACTIVITY|^TEXT|^PROPOSAL|^DETAIL|^ACTION_STARTED|^ACTION_DONE|^ACTION_NOT_COMPLETED @ forgel_code/screen.py — find item kinds
- search_files: ACTIVITY|report_activity|stage|live\(\)|def live|def add_answer|class Composition|def blocks|def item_lines @ forgel_code — find where activities and stage transitions are reported and composed
- search_files: report_action|report_activity\(|def live\(|def add_answer|class Composition|def add\( @ forgel_code — find report_action and Composition live methods
- read_file: forgel_code/interactive.py — read live follow loop
- read_file: forgel_code/interactive.py — read state/report activity code
- read_file: forgel_code/interactive.py — read event handling for actions/activity
- read_file: tests/test_live_activity.py — read existing live activity test
- read_file: tests/test_work_as_it_moves.py — read live work order test
- read_file: forgel_code/screen.py — read Composition class
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity', 'tests.test_live_work', 'tests.test_actions'] — see current test status for live activity behavior
- read_file: tests/test_live_work.py — read live work test
- read_file: tests/test_actions.py — read actions test to see existing ordering expectations
- read_file: forgel_code/screen.py — read painter setup and composition paint
- search_files: ScreenPainter|self\.painter|def paint\(self\)|def paint\( @ forgel_code — find how painter persists between paints
- read_file: forgel_code/interactive.py — read the paint method of InteractiveSession
- read_file: forgel_code/screen.py — read the rest of LogPainter and ScreenPainter
- search_files: sorted\(|\.sort\(|blocks\.insert|blocks\.append|items\.insert|items\.append @ forgel_code — look for reordering or insertion of entries
- search_files: def refresh|def read_reported_state|def settle\b|def finish|settle_section|refresh_state @ forgel_code/interactive.py — check refresh/settle flows in the session
- read_file: forgel_code/interactive.py — read refresh and read_reported_state
- read_file: forgel_code/interactive.py — read worker wait loop and submit flow
- search_files: def conversation|def item_lines|def answer_lines|def block_lines @ forgel_code/screen.py — read conversation rendering for ordering
- read_file: forgel_code/screen.py — read answer_lines_of and conversation
- read_file: forgel_code/interactive.py — read settle, show_state and keep
- read_file: forgel_code/interactive.py — read request finish path around settle_section
- search_files: def keep\(|def show_state|def notice\(|def settle_questions|def show_failure @ forgel_code/interactive.py — read keep, show_state, notice
- read_file: forgel_code/interactive.py — read keep and notice
- read_file: forgel_code/interactive.py — read state_snapshot and show_state
- search_files: \.blocks\s*=|\.items\s*=|del .*blocks|blocks\[.*\]\s*= @ forgel_code — find any place that rewrites composition blocks or items
- search_files: not_completed|abandon_actions|set_section|composition\.add|report_activity|observ @ forgel_code/interactive.py — check places that add live entries
- write_file: tests/test_live_order.py — add ordering tests for the live work view
- run: ['python3', '-m', 'unittest', 'tests.test_live_order', '-v'] — run the new ordering tests to see current failures
- read_file: forgel_code/interactive.py — check no-project activity ordering path
- edit_file: tests/test_live_order.py — strengthen the already-shown ordering assertion
- edit_file: tests/test_live_order.py — use the task change that arrives after the tool activity
- run: ['python3', '-m', 'unittest', 'tests.test_live_order', '-v'] — run updated ordering tests
- edit_file: tests/test_live_order.py — locate a row by fragment rather than exact equality
- edit_file: tests/test_live_order.py — compare row indices via helper
- edit_file: tests/test_live_order.py — compare row indices with assertLess
- run: ['python3', '-m', 'unittest', 'tests.test_live_order', '-v'] — rerun ordering tests after fixing assertions
- search_files: live work|live view|activity @ docs/engine-contract.md — check contract wording for live activity
- search_files: live work|live view|activity|order @ README.md — check README wording for live activity
- search_files: order in which|keeps its place|order they happened|kept in the order @ forgel_code/screen.py — confirm the ordering fix is present in the painter
- run: ['python3', '-m', 'unittest', 'tests.test_live_order', 'tests.test_live_activity', 'tests.test_actions', 'tests.test_live_work', 'tests.test_in_flight_indicator'] — verify the new ordering tests and existing live activity tests together
- search_files: started @ tests — check tests with started actions and streaming text
- edit_file: tests/test_live_order.py — drop an unused constant from the new test module
- run: ['python3', '-m', 'unittest', 'tests.test_live_order'] — final run of the new ordering tests
