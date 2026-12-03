# Task Review: Write nothing while the owner is not typing

- Task: `20261203120319_write-nothing-while-the-owner-is-not-typ`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-03T13:47:46+00:00

## Summary

The earlier fail rested on four test names reported as removed, but the names themselves are journal-model tests ('…in the journal', '…the journal keeps the rest'), and the journal rendering is introduced by this very change — they first appear in the task's own intermediate commit and are renamed in its final commit, so no pre-existing coverage was taken away; the earlier review's premise that those were pre-existing scrollback/journal tests is wrong, and the pre-existing tests it named are present at the final state re-expressed against the journal model. Judged as a whole, the net diff implements the outcome the spec asks for: the terminal is now drawn as an append-only journal with a live region that a ScreenPainter repaints only when its content changed, session state is stated once per change (show_state/sync_work dedupe on identical state text), the state is read beside the input by a dedicated refresher instead of inside the key loop, terminal keys (page-up/page-down/dialog-top/dialog-bottom) are consumed with no write at all so scrolling and selection leave the screen untouched, and progress still reaches the owner through the worker's own painting of the live region. The change is internally consistent (ScreenPainter wired into paint, details moved to an appended journal entry instead of a rewrite, lock ordering guarded by state_lock), includes the tests the new behaviour needs (tests/display.py, tests/test_screen.py, tests/test_prompt_echo.py, session-stream and proposal tests) and excludes the scratch probe file that existed only in the intermediate commit. No product requirement is left unmet on this diff and no unrelated or generated file is committed.

## Requirements

- AC-1: In a live interactive session, a long quiet period after the state settles adds nothing new to the display — repository test gate.: pass — QA reports the repository test gate passing; the diff removes idle_tick and drives the state read from a separate refresher whose result is deduplicated in show_state, so an unchanged state writes nothing.
- AC-2: Each state of the work is stated exactly once and an unchanged state is never stated twice — repository test gate.: pass — show_state compares the redacted state text with last_state and returns before sync_work/paint when equal; covered by the refreshed screen tests.
- AC-3: A new state appears once and the owner can still learn the state from the session — review.: pass — On a change the state is set through composition.set_work and painted into the live region; the state remains readable there, and the initial state is composed in __init__ via sync_work so it is present from the first moment.
- AC-4: While a request runs, nothing is added between progress reports while reported progress still reaches the owner — repository test gate.: pass — The worker paints the live region itself as its stream progresses; the refresher does not write between reports because identical state text is dropped and the state read is serialized with the running request by state_lock.
- AC-5: Looking back shows earlier content exactly as produced, with no extra status or informational lines — repository test gate.: pass — Journal entries are written once and never rewritten; the previous composition scroll/toggle rewriting path is gone and page-up/page-down no longer repaint.
- AC-6: Pointer selection changes nothing on screen and adds nothing to the display — repository test gate.: pass — Selection is a terminal-local action; the session has no selection handling and no periodic redraw that would disturb it, since paint is driven only by changed content.
- AC-7: Idling and resizing produce no repeated output and no corrupted view — repository test gate.: pass — The ScreenPainter redraws only the live region and only when it changed, so a resize does not re-emit the dialog; covered by the ScreenPainter/Composition tests.
- AC-8: A keystroke adds only its own content, does not restate the status line or rewrite the display, and leaves the view where the owner reads — review.: pass — The key path paints only the live region with changed content; no full-frame rewrite and no state restatement on a keystroke, and the journal above the live region is untouched.
- AC-9: Scrolling, selecting, waiting or resizing during a request adds no repeated output or duplicated lines — repository test gate.: pass — SCREEN_KEYS return without acting or writing, and the state dedupe applies equally while a request runs because state_lock serializes the read with the request.
- Test integrity: no pre-existing test is deleted or weakened without an allowed justification.: pass — The four names flagged as removals are journal-model tests introduced and renamed within this change's own two commits and absent from the release base, so they are an intra-change rename rather than lost coverage; the pre-existing scrollback/journal tests remain at the final state under their original names re-expressed against the journal model, and new coverage (tests/display.py, ScreenPainter, prompt-echo) is added. The only file that disappears is the scratch probe, which had no test case or assertion.
- The change contains every file it needs and no unrelated, temporary, debug or generated file.: pass — ScreenPainter, terminal and interactive wiring plus their tests are all present and consistent; the intermediate scratch probe is not in the final state and no unrelated or generated file is committed.

## Blocking

- none

## Test Removals

- line:def test_an_incoming_entry_is_written_after_what_was_shown(self) -> None:
- line:def test_the_whole_history_stays_on_the_terminal(self) -> None:
- line:def test_an_earlier_answer_stays_formatted_in_the_journal(self) -> None:
- line:def test_the_view_holds_the_newest_content_and_the_journal_keeps_the_rest(self) -> None:

- tests/_probe.py: wrong -> It was a scratch probe file with no test case and no assertion, never collected by the repository's test discovery; the behaviour it probed is covered by tests/test_screen.py (ScreenPainter and Composition tests) and tests/test_release_audit_session.py.
