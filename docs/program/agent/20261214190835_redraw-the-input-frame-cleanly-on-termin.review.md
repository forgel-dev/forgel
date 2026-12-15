# Task Review: Redraw the input frame cleanly on terminal resize

- Task: `20261214190835_redraw-the-input-frame-cleanly-on-termin`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-15T00:40:32+00:00

## Summary

The attributed change is a small, focused fix in the Forgel Code client's terminal layer plus a real-PTY test. Terminal.size() now asks the actual output terminal for its window size through its own file descriptor and no longer clamps the reported size to an artificial 20x6 minimum, so narrow and short windows are laid out for the size they really have instead of being painted at a larger size that overflowed the window and left frame fragments and duplicated borders; the previous fallback is kept when there is no terminal descriptor. The existing resize test helper gains a descriptor hook so the session can be exercised against a real kernel window size, and new tests set a real window size with TIOCSWINSZ and verify the reported size, the single complete frame and the preserved typed text across narrow, short and larger sizes. No tests were removed or weakened, no unrelated code was touched, the change is internally consistent and QA plus the declared end-to-end gate passed.

## Requirements

- FR-1 / AC-1: after a terminal size change the input area is exactly one complete bordered box with every corner and edge once and no fragments left from the previous layout.: pass — Terminal.size() now reports the real window size and the artificial minimum that forced a larger-than-window layout is gone; the resize tests (NewSizeTest and the new RealWindowSizeTest) assert the single top/bottom border with no residue.
- FR-2 / AC-2: the clean layout holds when growing and shrinking and at narrow, short and large sizes, with no missing, duplicated or truncated border and no row wider than the window.: pass — Removing the 20x6 clamp is exactly what allows the layout to follow narrow and short windows; the new test drives sizes down to 6x3 and up to 40x16 and asserts every painted row fits within the reported columns.
- FR-3 / AC-3: after a resize settles, no stray frame characters, partial borders, duplicated corners or misplaced fragments remain, including below the input area.: pass — The no_residue helper asserts that only the single framed window carries side characters and that nothing is left below the closing border; existing cases for damaged rows above and below the window still pass.
- FR-4 / AC-5: a resize during active work, streaming output or progress keeps a single complete input border, the current work visible and the distinct region colours.: pass — The change does not touch composition, streaming or region colours; existing tests resize while an answer is still arriving and assert the clean layout with the work section present.
- FR-5 / AC-4: typed input, including multi-line and wrapped text, and the cursor position are preserved across resizes without loss or duplication.: pass — The new test types text, resizes through several sizes and asserts the composer text is unchanged and the input area holds the same text; the editor and layout logic were not modified, so cursor mapping is unchanged from the already tested behaviour.
- FR-6 / AC-6: a rapid burst of size changes settles into a clean, stable screen for the final size with no recurring redraws or reprinted status.: pass — Size is now read from the real terminal on each read of the size, so the session follows the final size; the resize suite exercises successive size sequences and asserts a stable clean end state.
- FR-7 / AC-7: resize behaviour is proven in a real interactive terminal session with real resize events, and stray fragments or duplicated borders fail the verification.: pass — The declared environment end-to-end gate (real terminal stack) passed with exit 0, and the unit suite asserts the absence of residue as a hard failure condition.
- Scope and non-goals: no unrelated code, generated or temporary files, no new features, no change to palette, layout, streaming, task list or release mechanics.: pass — Only forgel_code/terminal.py and tests/test_resize_redraw.py are attributed; the diff is limited to the size query and its test coverage.
- Real external interface: the terminal size must come from the real terminal the client draws on, not a simulated or hard-coded value.: pass — The implementation uses the genuine operating-system window-size query on the output stream's descriptor and the new test sets a genuine kernel window size through the pty.

## Blocking

- none

## Test Removals

- none


