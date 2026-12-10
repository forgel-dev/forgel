# Task Review: Insert pasted multi-line text without sending it

- Task: `20261210103630_insert-pasted-multi-line-text-without-se`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-10T13:56:13+00:00

## Summary

The change is coherent in structure — bracketed-paste mode is enabled on the terminal and switched off on exit, marked pastes are decoded into one paste key whose CR/CRLF line breaks are normalised to text, the README states the no-paste-signal limitation the specification demands, and tests/test_paste.py adds both session-level and pseudo-terminal runs — but the heuristic that treats an unmarked paste as content is applied to *every* read, including in a terminal that does mark pastes, and it converts any line break that is not the last key of a read into inserted text. A genuine keystroke sequence in which the owner presses Enter and keeps typing (or presses an editing key) within the same ~0.1 s read is therefore swallowed: the message the owner sent is never sent, the Enter becomes a newline inside the input window and the following characters are appended to it. That is exactly the 'owner's own Enter stops sending' behaviour the task forbids (FR-6, FR-7, AC-7), and the delivered verification never feeds an Enter followed by further keys, so it cannot fail on that regression either (FR-11, AC-8).

## Requirements

- FR-1 A pasted block whose text contains line breaks appears in the input window exactly as pasted, every line in order, and nothing is sent at the moment of the paste.: pass — Marked pastes are decoded into a single paste key carrying the whole block (CR/CRLF normalised to line breaks) and dispatched as ordinary input content; the new tests read the stand-in engine's own record to show nothing was sent.
- FR-2 When the terminal marks a pasted block as a paste, no line break inside it sends, including a trailing one and a block of only line breaks.: pass — Terminal.enter writes \x1b[?2004h and the decoder accumulates until \x1b[201~, so no break of a marked block ever reaches the send path; the block-ending-break case is covered by the new marked-paste tests.
- FR-3 A pasted block of arbitrary size — many lines, a very long line, or a block delivered in several pieces — is inserted complete, with no truncation, reordering or lost character.: pass — For marked pastes the decoder keeps the unfinished block in `pending` across feeds, so a block split across reads is not acted on until PASTE_END arrives; no length limit is introduced.
- FR-4 Pasted text is ordinary input content, editable at any position with its line breaks kept where pasted.: pass — The block is inserted through the existing composer, so the existing editing keys act on it; the new edit-before-send tests drive that path.
- FR-5 The input window shows the pasted lines and keeps showing them, correct and in place, until the owner acts.: pass — The composer already renders multi-line content and nothing in the change redraws or clears it after a paste.
- FR-6 When no suggestion list is open, the owner's own Enter sends the whole composed text exactly as it did before this change.: fail — read_keys applies is_pasted_block/as_pasted to every read: if one read holds a line break that is not its final key, all its line breaks become inserted text. Typing 'hello', pressing Enter and continuing to type 'hi' within the read window turns that Enter into a newline — the message is never sent and 'hello\nhi' stays in the input window, unlike before this change.
- FR-7 Arrow keys and the other editing keys keep their existing behaviour, on a pasted block and when nothing is pasted; the paste handling does not take over a key the owner presses on their own.: fail — The heuristic takes over the owner's own Enter in the same read-followed-by-keys situation, and it does so even in a terminal that marks pastes, where the client can in fact tell a paste (PASTE_START) from typing; nothing guards the heuristic behind the absence of a paste signal.
- FR-8 In a terminal that gives no separate signal for a paste, interior breaks of the pasted text are content, a break that ends the pasted text is the owner's send, and the client makes no claim to tell a paste from typing there.: pass — The documented and implemented behaviour matches this limitation (break not last in the read is content, a final break sends), and the wording claims nothing more than that. The defect reported under FR-6/FR-7 is that the same guess is also applied where the terminal does give a signal.
- FR-9 The client's user-facing description of pasting states that where the terminal gives no paste signal, a line break ending the pasted text is taken as the owner's own send.: pass — README's pasting paragraph says exactly that the terminal that gives no separate signal cannot be told apart from typing and that a line break ending the pasted text is taken as the owner's own send.
- FR-10 A paste made while the client is waiting for a reply waits in the input window for the next message.: pass — Keys are read while a request runs and the paste goes to the composer rather than to the running exchange; the new tests cover the wait-for-the-next-message case.
- FR-11 The real-terminal verification covers pasting a multi-line block and fails when a paste sends, loses part of the block, or when the owner's own Enter stops sending.: fail — The pseudo-terminal tests feed an Enter that stands alone (and pastes that are injected as terminal byte sequences), so they cannot fail on the case this change actually breaks: an Enter followed by further keys in the same read, where the owner's send is silently swallowed.
- AC-1/AC-2 Pasting at least two lines, and a block ending with a line break, leaves every line visible, the client not waiting and nothing sent.: pass — Covered by the new marked-paste tests, judged on the screen and on the engine's record.
- AC-3 After such a paste, pressing Enter sends exactly one message containing the whole block with its line breaks.: pass — Covered for an Enter that arrives on its own; the block is sent once with its interior breaks.
- AC-4 A position in an earlier pasted line can be edited and nothing is sent.: pass — The pasted-line-edit test drives caret movement into an earlier line and typing, and checks nothing was sent.
- AC-5 A block of many lines and of very long lines arrives complete, with nothing truncated and nothing sent.: pass — The large-block test asserts the complete text in the input window and no send.
- AC-6 Reading the client's user-facing description confirms the no-paste-signal limitation is stated.: pass — README states the limitation plainly, and no test reads that documentation.
- AC-7 With nothing pasted, arrows still move within the input and Enter still sends the typed text, exactly as before this change.: fail — An Enter followed by any further key in the same read is converted into input content, so the owner's typed text is no longer sent at that Enter; the new no-paste test only exercises an isolated Enter and arrows.
- AC-8 The real-terminal verification fails when a paste sends, when part of a pasted block is lost, or when the owner's own Enter stops sending.: fail — It fails on a paste that sends and on lost lines, but not on the owner's Enter stopping to send, which is the regression this diff introduces; no scenario feeds a break followed by further keys.
- No unrelated, temporary, debug or generated files are committed, and no test is weakened or removed without justification.: pass — The attributed change touches only CHANGELOG.md, README.md and three product modules plus the new test module; the removed test names between this task's own commits are replaced by the named tests present in the final file.

## Blocking

- forgel_code/keys.py is_pasted_block/as_pasted, applied unconditionally from forgel_code/interactive.py read_keys: any line break that is not the final key of one terminal read is rewritten into inserted text. Typing a message, pressing Enter and continuing to type within the same ~0.1 s read turns the owner's Enter into a newline, so the composed text is never sent and keeps growing in the input window — before this change that Enter sent the text. This happens in every terminal, including one that marks pastes and where the client can tell pasting from typing, and it violates FR-6, FR-7 and AC-7. The delivered pseudo-terminal verification only exercises an Enter that stands alone, so it cannot fail on this regression (FR-11, AC-8).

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
