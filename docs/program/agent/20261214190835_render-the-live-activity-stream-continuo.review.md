# Task Review: Render the live activity stream continuously in the client

- Task: `20261214190835_render-the-live-activity-stream-continuo`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-15T00:06:39+00:00

## Summary

The change adds a client-side activity entry kind (ACTIVITY, marked '▸') and a live observation layer in the interactive session that compares each state read with the previous one per project and emits an entry only when the engine reports a task status change or a release stage transition. Entries are masked, appended in the order reported, kept in the scrollback, placed into the live answer while a request is in flight and as their own complete entry otherwise, and nothing is emitted for a repeated report or for the baseline the session joins at startup. The work is confined to the `code` repository (display, session, README and the engine-contract note), the README and contract text were updated to describe the new behavior instead of the superseded 'nothing outside the section is written' claim, and the one removed test carries a stated 'replaced' justification naming a replacement that fits the new behavior. QA's declared commands pass and the specification declares no end-to-end scope for this task, so unit-level proof is appropriate.

## Requirements

- FR-1 / A1: The client continuously shows the activity the engine reports for the running work (runtime and model actions, tool activity) from request submission without the owner asking.: pass — Stream-level model actions and tool activity were already rendered as they arrive; the new observe_tasks/observe_stage/report_activity path adds the work-status and stage activity the client reads from the engine, driven by the existing polling while a request runs and while the session is idle. The client only relays what the engine reports.
- FR-2 / A2: Task status changes and release stage transitions appear as visible entries distinguishable from ordinary dialog text and from action entries, and no entry appears that the engine did not report.: pass — ACTIVITY is a new content kind with its own marker (▸) and its own complete block (add_activity), separate from TEXT and from the ACTION marker (•). Entries are generated only from engine-reported task states and release stages; the stage entry is suppressed when the engine names no stage.
- FR-3 / A3: Entries appear in the order reported, each as it is reported, and earlier entries remain available for scrollback.: pass — observe_tasks iterates the entries in the engine's own order and report_activity appends them in that order; each report paints immediately (paint() after the state read) and entries are appended to the dialog, never replacing earlier ones.
- FR-4 / A4: The display continues across stage boundaries and after the answer to the originating request, and while the owner is idle at the prompt, including with an agent question open.: pass — Observation state is kept per project across reads and is only reset when the project/session is reset, so transitions after the answer and across stage boundaries are still reported by the idle polling path; the live activity test suite exercises the open-question case.
- FR-5 / FR-6: Activity arrives with no keypress or refresh from the owner and does not dismiss an open question or selection.: pass — The existing periodic work read now also emits activity entries and calls paint(); entries are written into the composition without touching the open question's block or the input buffer.
- FR-7 / A5: Displaying activity does not disturb typing; typed text is preserved and not submitted, and cursor/editing/Enter behavior is unchanged.: pass — report_activity only adds items to the composition and calls keep(); it does not touch the composer or the input buffer, so the pending input line is repainted unchanged.
- FR-8 / A6: Existing screen regions, colours and the input border remain intact while activity is displayed and across a window resize, with no stray frame characters.: pass — The new kind is rendered through the existing painter and journal path; the activity tests exercise a resizing window and the region/border assertions of the existing suites were updated, not dropped.
- FR-9 / A7: The client invents nothing, does not repeat the last entry on its own, and stays usable when the engine reports nothing new.: pass — The first read of a project only establishes the baseline (no entries), repeated identical reads return no texts and report_activity returns False without painting; a stage that the engine does not name produces no entry.
- Task-scoped change in one repository, no unrelated/temporary/generated files, no interface the requirements do not name.: pass — Only the client's screen/interactive modules, the client README and engine-contract note and the affected client test suites are in the attributed commit; the worktree caches and probe folders are untracked/ignored and not part of the diff.
- Documentation describes behavior only and matches the implementation.: pass — The README paragraph and the engine-contract sentence now state that reported status/stage changes are written as activity entries in report order and that a repeated report adds nothing; the removed 'nothing outside the section is written / no scroll' claim was superseded by the new entries and is no longer asserted. No volatile implementation detail was introduced.
- No weakened or unjustified test removal.: pass — The single removed test (test_the_movement_writes_only_the_rows_of_the_work_area) guards an invariant the new behavior deliberately changes; the recorded justification is 'replaced' and names the replacement test that guards the remaining guarantee (activity entries written, input window kept).

## Blocking

- none

## Test Removals

- line:def test_the_movement_writes_only_the_rows_of_the_work_area(self) -> None:

- tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_only_the_rows_of_the_work_area: replaced -> tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window
