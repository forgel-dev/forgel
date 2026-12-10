# Task Review: Insert pasted multi-line text without sending it

- Task: `20261210103630_insert-pasted-multi-line-text-without-se`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-10T14:08:18+00:00

## Summary

The change is coherent, well tested and honestly documented: bracketed-paste mode is requested and released with the keyboard, a marked paste becomes one editable key carrying \r/\r\n-normalised text, marked terminals never send on a block's line breaks, the README/CHANGELOG state the limitation, and tests/test_paste.py drives the real client on a pseudo-terminal over both the stand-in engine's record and the real engine, with the real-terminal cases the acceptance names. The removed tests are replaced and the named replacements exist (QA's run is green), no documentation-reading test was added, and no unrelated or generated file is committed (.pytest_cache is untracked/ignored). One requirement is nevertheless not met: FR-8 defines the behaviour of a terminal that gives no separate signal for a paste, but the implementation only applies the no-signal handling when the terminal actively answers the mode query with state 0 (Terminal.marks_pastes() returns True while paste_marks is None, and InteractiveSession.read_keys then returns the keys unchanged). A terminal without bracketed-paste support that does not implement the mode query — the typical such terminal — delivers a pasted block as plain keystrokes and its interior line breaks are dispatched as sends, i.e. the very defect this task fixes, although FR-8 requires those interior breaks to be inserted as content (only the trailing break being the owner's send). Minor, non-blocking: keys.is_pasted_block() is no longer used by product code after the final iteration and survives only for the tests.

## Requirements

- FR-1/AC-1: a pasted multi-line block appears in the input window in order and nothing is sent at the paste (terminal that marks pastes).: pass — The decoder turns a bracketed block into one 'paste' key with the whole text; the real-terminal tests assert every line is visible and no message was handed to the engine.
- FR-2/AC-2: with a marked paste no line break of the block sends, including a trailing one and a block of only breaks.: pass — A marked block yields a single 'paste' key, so no 'enter' key exists for its breaks; covered by the pty tests.
- FR-3/AC-5: a block of any practical size (many lines, very long line, several pieces) is inserted complete without truncation.: pass — The decoder accumulates a started block until PASTE_END and normalises CR/CRLF; a large many-long-lines case is exercised on the real client.
- FR-4/AC-4: pasted text is ordinary editable content with its line breaks kept.: pass — The block is inserted as content at the caret and the pty test edits an earlier pasted line without sending.
- FR-5: the input window keeps showing the pasted lines correctly until the owner acts.: pass — Covered by the screen assertions of the paste tests.
- FR-6/AC-3/AC-7: the owner's own Enter sends the whole composed text, and arrows/editing keys are unchanged (nothing pasted).: pass — Keys the owner presses are returned untouched when the terminal marks pastes; the pty tests send a multi-line block with one Enter and check arrows and Enter with nothing pasted.
- FR-7: paste handling does not take over keys the owner presses on their own.: pass — Only bracketed blocks and unmarked reads are transformed; a lone key read and non-tty input pass through unchanged.
- FR-8: in a terminal that gives no separate signal for a paste, interior breaks of a pasted block are inserted as content and only a trailing break is the owner's send.: fail — interactive.read_keys applies the no-signal handling only when Terminal.marks_pastes() is False, and marks_pastes() returns True while the terminal has not answered the mode query. A terminal that gives no paste signal and does not implement the query therefore sends on the first interior line break of a paste, contrary to FR-8's first clause; the tests only exercise the explicitly answering ('marks=False') terminal.
- FR-9/AC-6: the client's user-facing description states that a line break ending the pasted text is the owner's own send where the terminal gives no separate paste signal.: pass — README and CHANGELOG state the limitation plainly in the pasting paragraph; read by review, no test added for it.
- FR-10: a paste made while a reply is arriving waits in the input window for the next message.: pass — Handled by the input path and covered by the paste tests.
- FR-11/AC-8: real-terminal verification covers a multi-line paste and fails when a paste sends, part of the block is lost, or the owner's Enter stops sending.: pass — tests/test_paste.py starts the real client on a pseudo-terminal over both the stand-in engine record and the real engine, with paste, trailing-break, editing, large-block and no-paste-send scenarios.
- No weakened or deleted verification without a named replacement.: pass — Each removed test has a stated replacement that is present in the attributed change; QA's task test command is green.
- No automated check that reads a documentation file is added.: pass — The new tests read code, the stand-in engine and terminal bytes only; README/CHANGELOG are left to review.
- The change contains every file it needs and no unrelated, temporary, debug or generated file.: pass — CHANGELOG, README, interactive.py, keys.py, terminal.py and tests/test_paste.py are the coherent change set; .pytest_cache is not committed and the worktree is clean.

## Blocking

- FR-8 is not met: forgel_code/interactive.py only applies as_pasted() when Terminal.marks_pastes() returns False, and forgel_code/terminal.py returns True while no answer to the paste-mode query has arrived, so a terminal that gives no separate paste signal and does not answer the query (a terminal without bracketed paste and without the query) has the interior line breaks of a pasted block dispatched as sends — the defect this task fixes — instead of being inserted as content.

## Test Removals

- line:def test_a_line_break_that_ends_what_arrived_stays_the_owners_send(self) -> None:
- line:def test_breaks_that_arrive_as_ordinary_keystrokes_send_nothing(self) -> None:
- line:def test_a_two_line_paste_carrying_one_break_sends_nothing(self) -> None:
- line:def test_the_rest_of_a_block_a_piece_ended_at_a_break_is_still_content(self) -> None:
- line:def test_the_send_after_the_paste_is_over_carries_the_block_once(self) -> None:
- line:def test_breaks_that_arrive_as_ordinary_keystrokes_do_not_send_either(self) -> None:
- line:def test_a_two_line_paste_carrying_one_break_waits_for_the_owner(self) -> None:

- tests/test_paste.py::PastedKeysTest::test_a_line_break_that_ends_what_arrived_stays_the_owners_send: replaced -> tests/test_paste.py::PastedKeysTest::test_a_line_break_that_arrives_alone_stays_the_owners_send
- tests/test_paste.py::PasteFillsTheInputWindowTest::test_breaks_that_arrive_as_ordinary_keystrokes_send_nothing: replaced -> test_breaks_inside_what_arrived_are_content_and_send_nothing and test_a_break_that_ends_the_pasted_text_is_the_owners_send
- tests/test_paste.py::PasteFillsTheInputWindowTest::test_a_two_line_paste_carrying_one_break_sends_nothing: replaced -> test_breaks_inside_what_arrived_are_content_and_send_nothing
- tests/test_paste.py::PasteFillsTheInputWindowTest::test_the_rest_of_a_block_a_piece_ended_at_a_break_is_still_content: replaced -> test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send
- tests/test_paste.py::SendByTheOwnerTest::test_the_send_after_the_paste_is_over_carries_the_block_once: replaced -> test_the_send_after_the_paste_carries_the_block_once
- tests/test_paste.py::RealTerminalPasteTest::test_breaks_that_arrive_as_ordinary_keystrokes_do_not_send_either: replaced -> test_without_a_paste_signal_the_lines_fill_the_window
- tests/test_paste.py::RealTerminalPasteTest::test_a_two_line_paste_carrying_one_break_waits_for_the_owner: replaced -> test_a_pasted_block_fills_the_window_and_waits_for_the_owner, test_a_block_that_ends_with_a_break_waits_for_the_owner, test_a_pasted_line_is_edited_before_it_is_sent, test_a_large_block_of_long_lines_arrives_complete and test_nothing_pasted_still_moves_and_sends_as_before
