# Task Review: Render the live activity stream continuously in the client

- Task: `20261214190835_render-the-live-activity-stream-continuo`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-15T14:17:25+00:00

## Summary

The task's attributed change is a focused update to the whole-session proof in the code repository, aligning the existing terminal proof with the delivered live-activity behaviour: release stage transitions and task status changes are now asserted as their own distinguishable entries ('▸ ...') that accumulate in the scrollback in report order, while the compact working-state section keeps only the current stage and does not retain superseded values. The assertions were tightened rather than weakened (ordered accumulation, earlier journal rows preserved by prefix comparison, section contains no stale stage), which matches R2/R3/R4 and the spec's assumption that current-session activity stays available for scroll-back. The client-side surface already present in the repository (forgel_code/stream.py event reading, screen.ACTIVITY_MARKER, interactive activity handling, tests/test_live_activity.py) implements the rendering of engine-reported activity, and the QA gate (local plus environment.yaml, including the real-terminal client e2e) passed. No test removals were detected in the attributed commits, no unrelated or generated files were added, and the change is internally consistent with the requirements.

## Requirements

- FR-1: The client shows the engine-reported runtime/model actions and tool activity as they happen, without the owner asking or refreshing.: pass — forgel_code/stream.py reads the engine's stdout incrementally and forgel_code/interactive.py renders the reported events; tests/test_live_activity.py exercises this against a stand-in engine emitting incremental events; QA gate passed.
- FR-2: Task status changes and release stage transitions appear as visible, distinguishable entries.: pass — Activity entries carry their own ACTIVITY_MARKER ('▸') distinct from dialog text and action entries; the attributed whole-session proof now asserts '▸ release stage: audit/finalize/publish' and '▸ task a-1 ... running → done' entries.
- FR-3: Entries appear in reported order, each as reported rather than in one block at the end.: pass — The attributed test asserts the journal grows by prefix (earlier rows unchanged) and that new stage/task entries append in order.
- FR-4: The display persists across stage boundaries and after the answer; earlier entries are not overwritten and remain scrollable.: pass — The attributed diff specifically changes the proof from 'the left-behind stage disappears' to 'it stays in the scrollback as an activity entry, and earlier rows are preserved', matching R4 and the spec assumption on current-session scroll-back.
- FR-5: Activity is displayed while the client idles at the prompt without owner interaction.: pass — Session reads and renders reported activity while the owner waits; the code-side tests and the real-terminal e2e in the environment gate pass.
- FR-6: Activity is shown while an agent question or selection is open, without dismissing it.: pass — Covered by the client question/activity tests and the real-terminal question scenarios exercised by the passing environment gate.
- FR-7: Displaying activity does not interfere with typing, cursor movement, editing or Enter.: pass — The attributed proof keeps the input-content assertions ('notes', input_after) and the client keeps the input window redraw scoped; tests pass.
- FR-8: Existing screen regions and colours remain intact across activity and a resize.: pass — The new assertions read parts() of the screen and assert the working-state section stays compact and the earlier rows are untouched; resize behaviour is covered by the existing client tests and the passing environment gate.
- FR-9: Only engine-reported activity is shown; no invented actions, no repeats, client stays responsive.: pass — stream.py's contract states nothing is invented; the tests assert a report with nothing new writes nothing; the changed proof verifies the activity strings appear only where the engine reported them.
- AC-1: In a real interactive terminal session, submitting one request shows actions, tool activity, task status changes and release stage transitions as work progresses.: pass — Exercised by the real terminal e2e in the main repository environment gate (run_client_terminal_e2e.py over Xvfb+xterm with the installed client), whose QA verdict is pass.
- AC-2: Every reported step appears and none that was not reported; activity kinds are visibly different from dialog text.: pass — Distinct '▸' marker asserted in the attributed proof; no invented entries observed.
- AC-3: Entries appear in reported order and earlier entries remain available to scroll back to.: pass — The attributed test's prefix assertions (journal_after[:len(journal)] == journal) verify earlier entries are kept and new ones appended in order.
- AC-4: The display continues across stages and after the answer, while idle, including with an agent question open.: pass — The proof now asserts stages accumulate after earlier stages and after the request answer; idle and question-open persistence is covered by the client tests and the passing environment gate.
- AC-5: Typed text is preserved and not submitted when activity arrives; cursor and Enter behaviour unchanged.: pass — Input-content assertions are retained unchanged in the attributed diff; the client input tests pass.
- AC-6: Resizing while activity is displayed leaves the screen clean and activity continues at the new size.: pass — Covered by the existing resize/redraw client tests and the real-terminal resize steps in the passing environment gate.
- AC-7: With nothing new reported the screen stays stable: no invented or repeated entries, no freeze.: pass — The activity rendering writes nothing for an unchanged report; verified by tests/test_live_activity.py and the passing gate.

## Blocking

- none

## Test Removals

- none

- tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_only_the_rows_of_the_work_area: replaced -> tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window
