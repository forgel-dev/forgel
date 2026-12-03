# Task Review: Write nothing while the owner is not typing

- Task: `20261203120319_write-nothing-while-the-owner-is-not-typ`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-03T13:02:49+00:00

## Summary

The change rewrites the client's screen into a written-once journal plus a live region that is redrawn only when it changes, drops the repeated status output on idle/scroll/select/resize and takes the periodic state re-read off the input path, which is what the specification asks for; the QA gate and the real end-to-end environment checks pass and the diff contains no unrelated or debug files. It nevertheless fails on process grounds: the attributed commits delete a set of scenario tests that covered the internal dialog scrolling and history behaviour (test_an_incoming_entry_does_not_move_a_scrolled_back_view, test_entries_arrive_without_touching_the_input_or_the_scroll, test_the_whole_history_scrolls_back_past_the_screen, test_scrolling_back_keeps_an_earlier_answer_formatted, test_moving_back_and_returning_to_the_live_tail) without a valid justification. The only supplied justification addresses tests/_probe.py and describes it as a scratch file with no assertions that was never run as a test, which cannot apply to these def test_… functions; the specification's own Risk section names exactly this — weakening or deleting existing checks so the new behaviour looks green — and 'replaced' is only acceptable when the replacement is named and present, which is not the case here. The functional and acceptance requirements of the specification themselves are satisfied, but the removal of the existing checks is a blocking defect under the review criteria.

## Requirements

- FR-1/AC-1: an unchanged state adds nothing to the display during a long quiet period (test gate).: pass — show_state returns early when the state text is unchanged, and the ScreenPainter only redraws the live region when it differs; QA test gate passes.
- FR-2/AC-2: each state is stated once and never repeated while unchanged (test gate).: pass — show_state's early return plus the change-tracking in the painter mean the state is drawn only on change; QA test gate passes.
- FR-3/AC-3: a new state appears once and the owner can still learn the state of the work (review).: pass — The state region keeps the state visible and the show_state path draws again only when the text differs.
- FR-4/AC-4: while a request runs nothing new is added between progress reports (test gate).: pass — work() holds state_lock for the whole request, so the background reader cannot update between progress reports; the progress itself is still delivered by the stream; QA test gate passes.
- FR-5/AC-5: looking back through earlier output adds no status lines and shows the earlier content (test gate).: pass — The journal is written once and never rewritten; test_the_view_holds_the_newest_content_and_the_journal_keeps_the_rest verifies order preservation; QA test gate passes.
- FR-6/AC-6: pointer selection changes nothing on screen (test gate).: pass — Nothing triggers a redraw without a change, so a selection is not overwritten; QA test gate passes.
- FR-7/AC-7: idling and resizing produce no repeated output or corrupted view (test gate).: pass — Paint is skipped when nothing changed; QA test gate passes.
- FR-8/AC-8: typing adds only the typed content and does not restate the status line (review).: pass — Typing goes through the composer and paint; the status line is only re-drawn via show_state, which short-circuits an unchanged state.
- FR-9/AC-9: terminal actions during a request add no repeated output (test gate).: pass — SCREEN_KEYS are ignored, dispatch does not paint for them, and the state read is excluded while work holds state_lock; QA test gate passes.
- No unrelated, temporary, debug or generated files in the change.: pass — The attributed diff contains only client code and tests; the worktree is clean and there are no escalated files.
- Every file the task needs is present and the change is internally consistent.: pass — The new ScreenPainter is exported and used by interactive.py, and the tests reference the same surface consistently.
- Existing checks are not weakened or deleted without an allowed justification.: fail — Five scenario tests around the dialog's own scrolling and history were removed without a 'removed' or 'replaced' justification naming a replacement; the only supplied justification is for the unrelated tests/_probe.py and calls it a scratch file with no assertions that was never run as a test, which cannot describe these def test_… functions. The specification's own Risk section names this exact failure mode.

## Blocking

- The attributed commits delete five existing scenario tests (test_an_incoming_entry_does_not_move_a_scrolled_back_view, test_entries_arrive_without_touching_the_input_or_the_scroll, test_the_whole_history_scrolls_back_past_the_screen, test_scrolling_back_keeps_an_earlier_answer_formatted, test_moving_back_and_returning_to_the_live_tail) without a valid 'removed' or 'replaced' justification, and the developer's only justification covers tests/_probe.py, describing it as a scratch file with no assertions that was never run as a test — which does not fit these pytest test functions. The specification's Risk section anticipates removing existing checks so that the new behaviour looks green, and an unjustified removal is a blocking defect.

## Test Removals

- line:def test_an_incoming_entry_does_not_move_a_scrolled_back_view(self) -> None:
- line:def test_entries_arrive_without_touching_the_input_or_the_scroll(self) -> None:
- line:def test_the_whole_history_scrolls_back_past_the_screen(self) -> None:
- line:def test_scrolling_back_keeps_an_earlier_answer_formatted(self) -> None:
- line:def test_moving_back_and_returning_to_the_live_tail(self) -> None:

- tests/_probe.py: wrong -> The scratch probe was a temporary debug script left by a superseded task: it had no assertions, was not named or run as a test and was imported by nothing. Its scenarios are covered by tests/test_release_audit_session.py.
