# Task Review: Redraw the client screen cleanly after a terminal resize

- Task: `20261210103630_redraw-the-client-screen-cleanly-after-a`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-10T14:49:32+00:00

## Summary

The attributed change lays the client's live region out again for the window's settled size: the painter now remembers the size it drew for, treats a changed width or height as a full re-lay-out of the working-state section, question, suggestions and framed input window, and `LogPainter.resize` continues only the unfinished turn while never re-emitting rows that were already written, so finished dialogue stays the terminal's. Narrow and short windows are handled by giving the prompt way to the message and by removing the minimum-row floor so the frame shrinks with the screen, keeping every drawn row exactly the window's width. The added unit tests cover growth, shrinking, repeated and narrow/short resizes, retained typed text and caret, and the untouched finished rows; CHANGELOG and README describe the behaviour in text, with no new automated check reading documentation. The declared real-terminal resize scenario in the environment gate passed, the task test command passed, no test was deleted and no unrelated file was committed.

## Requirements

- FR-1 Live-region redraw for new width and height on growth, shrink and repeated resizes: pass — `ScreenPainter.size` records the last laid-out size and a mismatch forces a full re-lay-out; `LogPainter.resize` re-lays out the unfinished turn for the new width.
- FR-2 Nothing stale at the bottom after resizing: pass — On a resize the live part is redrawn from its own first row and everything below it is cleared, so no previous-layout frame character survives.
- FR-3 The live region stays inside the screen at every size; regions give way when space is short: pass — `input_border`/`input_row` build exactly-width rows, `_input_head` drops the prompt in narrow windows, and the minimum-row floor is replaced by `min(rows, max(0, height - 1))`.
- FR-4 After a resize the input window keeps its border, the typed text and a visible cursor, and typing/sending work: pass — The frame is drawn from the same constants, composed text and caret are passed unchanged by the redraw, and the caret column is clamped to the window width.
- FR-5 Only the live region is laid out again; finished rows are never rewritten, reprinted or duplicated: pass — `LogPainter.resize` closes the growing row and continues from the matched prefix instead of writing earlier rows again; the identity block is not redrawn.
- FR-6 A resize during an arriving answer neither restarts, duplicates nor cuts off text; later output continues at the new width: pass — The rendered rows are re-computed at the new width, rows already written are counted as kept and only the unmatched tail is continued.
- FR-7 After a resize scrolling and selecting over finished dialogue do not reprint a status line or draw over the selection; selected text can be copied: pass — The redraw is confined to the live region below the finished rows; an unchanged size still writes nothing, so selection is untouched.
- FR-8 After a resize typing, arrow movement and Enter behave as before: pass — Input handling paths are unchanged by the diff; only the drawing of the input window changed.
- AC-1 Growing, shrinking and repeated resizes leave the live region correct with no stale glyphs, frame fragments or misplaced text: pass — The declared real-terminal resize scenario in the environment gate passed, backed by the new resize unit tests.
- AC-2 At narrow and short sizes the live region stays inside the screen and the input remains usable: pass — Width-exact border and row helpers plus the removed minimum-row floor; covered by the narrow/short cases of the resize scenario and tests.
- AC-3 After a resize the input window shows its border, typed text and cursor, and the established region colours and working-state content stay correct: pass — Colour styling and the section/question content are produced by the unchanged code paths; appearance reviewed against the spec and unchanged except for fit.
- AC-4 Finished dialogue is not rewritten, reprinted or duplicated; scrollback and copy still work: pass — Only rows of the live part are drawn; the identity block is written once and finished rows are never re-emitted.
- AC-5 A resize with an answer or progress on screen does not restart, duplicate or cut off text; later output lands at the new width: pass — Handled by the journal resize continuation and exercised by the live-answer cases.
- AC-6 After a resize, scrolling/selection do not reprint a status line and typing, arrows and Enter behave normally: pass — No status line is written on a redraw, and the unchanged-input size guard keeps selection-safe behaviour; exercised by the terminal scenario.
- Non-goals respected: no redesign, no change to project modes, paste, questions, slash entry, the engine, or release auditing: pass — The diff touches only screen layout, the changelog and the README; no engine or command-surface change.
- Documentation is text and is not covered by an automated check: pass — CHANGELOG and README entries describe behaviour only, and the added test module reads no documentation file.
- No unrelated, temporary, debug or generated file is committed and no test is weakened or deleted: pass — Four attributed files, all needed; the worktree is clean and no test removal was detected.

## Blocking

- none

## Test Removals

- none


