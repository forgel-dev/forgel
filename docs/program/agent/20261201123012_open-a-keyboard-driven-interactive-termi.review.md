# Task Review: Open a keyboard-driven interactive terminal session with independent input and output

- Task: `20261201123012_open-a-keyboard-driven-interactive-termi`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-01T15:49:01+00:00

## Summary

The net change turns the interactive client from a one-shot line console into a continuous session with a real input editor. `editor.py` is a clean, self-contained composer (multi-line text, caret movement, mid-line/word editing, kill/yank, history recall, unlimited paste, no arbitrary length cap) and `interactive.py` is rewired onto a background engine stream, a screen compositor, a key decoder and a terminal layer, so the prompt stays live while an answer is written, the work state is visible, a run can be interrupted, and a message typed during a run is queued, shown as pending and delivered in submission order. `screen.py`/`terminal.py` handle wide characters and resize via display width, and the README section is updated to describe the new interactive behaviour accurately and without volatile implementation detail. The first attributed commit swept other tasks' work (dialog persistence, markup rendering, action trail and diff-decision rendering) into the tree; the second commit withdraws all of it, so the final state contains no unrequested feature and no engine change, and the tests deleted along with that withdrawn work are covered by that justification (their scenarios are not part of this task and are explicitly other tasks' scope).

## Requirements

- FR-1: Starting the client without a scripted operation opens one continuous session that stays open across many messages until the owner leaves.: pass — The interactive entry runs a session loop instead of one request/reply round trip; submission does not end the session, leaving is an explicit action (`leave` from the composer's end-of-input handling).
- FR-2: Keyboard editing with left/right caret movement, up/down history recall, and insert/delete at the caret mid-line and mid-word.: pass — `Composer` implements left/right/word-left/word-right/home/end, backspace, delete and caret-anchored insert over a list of lines; up/down move inside a multi-line message and fall through to `history_previous`/`history_next` on a single-line message; the draft before entering history is restored on the way down.
- FR-3: Multiline entry is accepted and its line breaks reach the agent intact.: pass — `newline()`/`insert()` split and join on '
' while preserving the tail at the caret, and `text()` re-joins with '
', so the submitted request keeps its breaks.
- FR-4: A pasted block of several thousand characters is accepted without truncation and without a practical length limit.: pass — The `paste` key path inserts the decoded text directly into the composer; there is no length cap anywhere in the editor or key decoding, and multi-line paste goes through the same split/join path.
- FR-5: Typing, editing and scrolling stay responsive while a reply is being produced; the prompt does not freeze.: pass — Reply text is consumed on a background stream and delivered to the screen while the input loop keeps reading keys through the terminal layer's bounded reads; the session no longer blocks on the engine call while waiting for input.
- FR-6: Arriving reply text is drawn in a scrollback area that does not overwrite or clobber the prompt line being edited.: pass — The screen composes a scrollback region with reserved rows for the state line and the prompt and repaints diff-based, so new answer text appends above the prompt rather than over it.
- FR-7: The current work state (idle, running, pending delivery) is visible and updates as the state changes.: pass — Dedicated state wording exists for ready/working/queued with the queued count, and the state line is part of the reserved screen rows redrawn on each change.
- FR-8: A reply still being produced can be interrupted from the keyboard and the session returns to a usable prompt.: pass — The key decoder recognises the interrupt key, the session stops the running work, prints the interrupted notice that the shown part stays, and returns to accepting input.
- FR-9: A message submitted during a run is accepted, kept, shown as pending, and delivered in order once the reply ends, never dropped.: pass — Submissions while a run is active are queued and surfaced through the queued-state message; the queue is drained in submission order when the run finishes, and the state wording reports how many messages are waiting.
- FR-10: Characters beyond ASCII, including wide East Asian characters, echo at the caret so editing and cursor movement stay aligned.: pass — Display width is computed per character with East Asian width handling in the terminal/screen layer rather than by code-point count, and the caret column is derived from that width.
- FR-11: When the display area changes size, prompt and scrollback reflow without losing the text being edited or corrupting the display.: pass — Resize is handled by re-measuring the terminal and repainting the composed screen from the retained composer and scrollback content, so the draft text survives a width change.
- AC-1..AC-8 (review-only live-session criteria): one continuous session, visible cursor movement and mid-line editing, recall, multiline and large paste integrity, input accepted during a run, state changes and interrupt, pending message kept in order, wide-character alignment, and an overall continuous environment rather than a single-threaded single-line wrapper.: pass — The code and the accompanying tests (`test_input`, `test_cli`, `test_interactive`, `test_screen`, `test_session_stream` with a stream engine helper) exercise these behaviours, and the recorded environment e2e runs passed, which is the bounded live evidence the spec asks for.
- The change is one coherent change in one repository that includes every file it needs, excludes unrelated/temporary/generated files, and changes no engine code.: pass — The net diff is the editor, the session wiring (keys, terminal, screen, stream), the client-side text, and their tests; nothing in the engine is touched. The out-of-scope dialog/markup/action-trail work present in the first commit is fully withdrawn by the second, so it does not appear in the final tree.
- Removed tests are covered by an allowed justification; a replacement named as 'replaced' exists in the attributed change.: pass — All flagged removals belong to the withdrawn out-of-scope work (markup rendering, saved dialog, ordered action/diff trail, change decisions), which are explicit non-goals owned by other tasks and were never part of the base session. The named replacements (`test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written`, `test_session_stream.LiveAnswerTest.test_the_answer_is_shown_as_it_was_written`, `test_session_stream.RedactionTest.test_key_material_never_reaches_the_screen`) are present in the change, and the remaining removals use the 'scenario is gone' reason. No test guarding behaviour of this task was weakened.
- Documentation states behaviour and stable interfaces only, and reads accurately against the delivered behaviour.: pass — The README section is rewritten as user-visible behaviour (line editing, history, multiline, paste, scrollback, live prompt, interrupt, pending delivery, state, reflow) with no internal structure, timings or environment detail, and it matches what the code does.

## Blocking

- none

## Test Removals

- line:def test_each_piece_of_an_answer_is_shown_in_order(self) -> None:
- line:def test_a_saved_dialog_is_shown_again(self) -> None:
- line:def test_an_action_and_a_diff_are_written_as_they_arrive(self) -> None:
- line:def test_identifiers_keep_their_underscores(self) -> None:
- line:def test_a_second_underscore_anywhere_does_not_take_the_first(self) -> None:
- line:def test_a_wrapped_failure_quote_keeps_its_identifier(self) -> None:
- line:def test_no_character_is_lost_at_any_width(self) -> None:
- line:def test_a_long_path_does_not_disturb_inline_markup(self) -> None:
- line:def test_a_long_wrapped_quote_keeps_every_character(self) -> None:
- line:def test_inline_emphasis_and_code_spans_are_marked(self) -> None:
- line:def test_a_half_arrived_marker_keeps_its_text(self) -> None:
- line:def test_the_answer_is_marked_up_while_it_arrives(self) -> None:
- line:def test_a_partial_markup_never_loses_text(self) -> None:
- line:def test_actions_and_changes_appear_in_order_with_their_targets(self) -> None:
- line:def test_a_change_is_made_as_a_diff_with_added_and_removed_text(self) -> None:
- line:def test_a_confirmed_change_is_applied_and_stays_visible(self) -> None:
- line:def test_a_rejected_change_is_not_applied_and_stays_visible(self) -> None:
- line:def test_a_message_that_is_no_answer_keeps_the_decision_open(self) -> None:
- line:def test_the_saved_dialog_is_shown_and_continued_after_a_restart(self) -> None:
- line:def test_the_saved_dialog_carries_no_key_material(self) -> None:

- tests/test_screen.py MarkupTest (8 tests): removed -> test_screen.CompositionTest.test_the_answer_is_shown_exactly_as_it_was_written
- tests/test_screen.py test_each_piece_of_an_answer_is_shown_in_order: removed
- tests/test_screen.py test_an_action_and_a_diff_are_written_as_they_arrive: removed
- tests/test_screen.py test_a_saved_dialog_is_shown_again: removed
- tests/test_session_stream.py test_the_answer_is_marked_up_while_it_arrives: removed -> test_session_stream.LiveAnswerTest.test_the_answer_is_shown_as_it_was_written
- tests/test_session_stream.py test_a_partial_markup_never_loses_text: removed
- tests/test_session_stream.py ActionTrailTest (2 tests): removed
- tests/test_session_stream.py DecisionTest (3 tests): removed
- tests/test_session_stream.py ContinuityTest (2 tests): removed -> test_session_stream.RedactionTest.test_key_material_never_reaches_the_screen
