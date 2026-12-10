# Task Review: Insert pasted multi-line text without sending it

- Task: `20261210103630_insert-pasted-multi-line-text-without-se`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-10T18:31:52+00:00

## Summary

The change implements the task coherently: the client now asks its terminal for the bracketed-paste marking, parses the DECRPM answer, and records a block that arrives marked, so a marked paste becomes one `paste` key whose CR/CRLF line breaks are normalised to content and never a send (trailing break and break-only block included); in a terminal that gives no paste signal the fallback in `keys.py` turns a line break followed by further text in the same read into content while a line break that ends what arrived stays the owner's Enter, and arrows/Enter are left untouched whenever the terminal is known to mark pastes or there is no tty. Pasted text lands in the existing `Composer` as ordinary multi-line content, so it is editable at any position, has no length bound, and a paste while an answer runs simply waits in the window. The README's pasting description states the limitation for terminals without a paste signal (AC-6), the CHANGELOG records the behaviour, and `tests/test_paste.py` drives the real client on a pseudo-terminal both over the stand-in engine's own record and over the real engine, asserting that a paste sends nothing, that no line is lost, and that the owner's Enter still sends — the removed tests each have a named replacement present in the delivered module. One non-blocking observation: the same CHANGELOG/README hunks also carry documentation of the resize-redraw behaviour, which belongs to another task of this release; it is documentation text only, consistent with the shipped product, and does not affect this task's contract.

## Requirements

- FR-1: a pasted block with line breaks appears in the input window exactly as pasted and nothing is sent at the moment of the paste (AC-1): pass — A marked block is decoded into a single `paste` key with the full text and inserted at the caret by the existing Composer; no send path is entered. AC-1 is exercised over the real client on a pty with the stand-in engine's record showing no message.
- FR-2: in a terminal that marks pastes no line break of the block sends, including a trailing break and a block of only line breaks (AC-2): pass — The whole block stays one `paste` key up to PASTE_END and `pasted_text` normalises CR/CRLF to newline content, so no interior or trailing break is ever a send; AC-2 is covered by a real-terminal scenario.
- FR-3: an arbitrary-size paste — many lines, a very long line, a block arriving in pieces — is inserted complete (AC-5): pass — The decoder accumulates until PASTE_END without a size cap and the Composer has no length limit; the large-block real-terminal scenario is present.
- FR-4: pasted text is ordinary editable content, editable at any position with line breaks kept (AC-4): pass — Pasted text goes through the same Composer as typing; the real-terminal scenario edits an earlier pasted line and asserts nothing was sent.
- FR-5: the input window shows the pasted lines in place until the owner acts: pass — Rendering of multi-line composed text is the pre-existing path and is unchanged by this diff; the paste only changes content.
- FR-6/AC-3/AC-7: the owner's own Enter still sends the whole composed text, and arrows keep their behaviour: pass — Keys are handed over untouched when the terminal is known to mark pastes or is not a tty, and in the fallback a line break that ends what arrived remains the owner's Enter; arrow/Enter behaviour with nothing pasted is asserted in the real-terminal scenarios.
- FR-8: in a terminal without a paste signal, interior breaks are content, a break ending the pasted text is the owner's send, and no claim is made to distinguish paste from typing: pass — Implemented as the documented fallback over the keys of one read; the client records a marked block as proof of marking so the fallback stops once the terminal has shown it marks pastes.
- FR-9/AC-6: the client's user-facing description of pasting states the no-signal limitation: pass — Read by review: the README interactive section states that a terminal without a separate paste signal cannot be told apart from typing and that a break ending the pasted text is taken as the owner's own send; no test reads documentation.
- FR-10: a paste made while the client waits for a reply waits for the next message: pass — Paste input only fills the Composer; the send path is unchanged, so nothing is attached to the running exchange.
- FR-11/AC-8: the real-terminal verification covers pasting and fails on a sending paste, a lost line or a broken owner Enter: pass — tests/test_paste.py starts the real client on a pseudo-terminal, drives it as the terminal does and reads the engine's own record; the failure modes named in AC-8 are asserted, and the task test command passes.
- Removed tests carry an allowed justification with a present replacement: pass — Eight removals are justified as 'replaced' and each names its replacement; the delivered test module contains the rewritten scenarios (interior break as content, break ending the text as send, block ending in a break waits, edit before send, large block complete, nothing pasted still moves and sends).
- No unrelated, temporary, debug or generated files; no documentation-reading tests added: pass — Only CHANGELOG.md, README.md and the three client modules plus the paste test module are committed; no doc-reading test was added. The CHANGELOG/README hunks additionally document the already-shipped resize redraw, noted as a non-blocking observation.

## Blocking

- none

## Test Removals

- line:def test_a_line_break_that_ends_what_arrived_stays_the_owners_send(self) -> None:
- line:def test_breaks_that_arrive_as_ordinary_keystrokes_send_nothing(self) -> None:
- line:def test_a_two_line_paste_carrying_one_break_sends_nothing(self) -> None:
- line:def test_the_rest_of_a_block_a_piece_ended_at_a_break_is_still_content(self) -> None:
- line:def test_the_send_after_the_paste_is_over_carries_the_block_once(self) -> None:
- line:def test_breaks_that_arrive_as_ordinary_keystrokes_do_not_send_either(self) -> None:
- line:def test_a_two_line_paste_carrying_one_break_waits_for_the_owner(self) -> None:
- line:def test_an_unanswered_terminal_is_taken_at_its_word(self) -> None:

- tests/test_paste.py::PastedKeysTest::test_a_line_break_that_ends_what_arrived_stays_the_owners_send: replaced -> tests/test_paste.py::PastedKeysTest::test_a_line_break_that_arrives_alone_stays_the_owners_send
- tests/test_paste.py::PasteFillsTheInputWindowTest::test_breaks_that_arrive_as_ordinary_keystrokes_send_nothing: replaced -> test_breaks_inside_what_arrived_are_content_and_send_nothing and test_a_break_that_ends_the_pasted_text_is_the_owners_send
- tests/test_paste.py::PasteFillsTheInputWindowTest::test_a_two_line_paste_carrying_one_break_sends_nothing: replaced -> test_breaks_inside_what_arrived_are_content_and_send_nothing
- tests/test_paste.py::PasteFillsTheInputWindowTest::test_the_rest_of_a_block_a_piece_ended_at_a_break_is_still_content: replaced -> test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send
- tests/test_paste.py::SendByTheOwnerTest::test_the_send_after_the_paste_is_over_carries_the_block_once: replaced -> test_the_send_after_the_paste_carries_the_block_once
- tests/test_paste.py::RealTerminalPasteTest::test_breaks_that_arrive_as_ordinary_keystrokes_do_not_send_either: replaced -> test_without_a_paste_signal_the_lines_fill_the_window
- tests/test_paste.py::RealTerminalPasteTest::test_a_two_line_paste_carrying_one_break_waits_for_the_owner: replaced -> test_a_pasted_block_fills_the_window_and_waits_for_the_owner, test_a_block_that_ends_with_a_break_waits_for_the_owner, test_a_pasted_line_is_edited_before_it_is_sent, test_a_large_block_of_long_lines_arrives_complete and test_nothing_pasted_still_moves_and_sends_as_before
