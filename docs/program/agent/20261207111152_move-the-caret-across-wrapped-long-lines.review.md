# Task Review: Move the caret across wrapped long lines with Up and Down

- Task: `20261207111152_move-the-caret-across-wrapped-long-lines`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-08T10:53:26+00:00

## Summary

The attributed change moves the caret over the rows the input window actually draws. `Composer` gains a draw width, replaces its line-only Up/Down with movement over `cell_rows` of every typed line, lands the caret in the target row at the same cell column or at the row's end where it is shorter, and keeps the previous history recall only while the message occupies a single drawn row. `screen.py` exposes the wrapping it already used (`cell_rows`) and factors the input row width into `input_room`, which `Composition` now shares, so navigation and drawing compute the same width; `interactive.py` refreshes that width from the terminal at each keystroke, so a redrawn window is followed immediately. Unit tests cover walking the rows to the end and back, editing past the wrap, column keeping and clamping, no history recall in a multi-row message, single-row recall, a width change and wide characters, and the whole-session real-terminal proof was extended with the wrapped-row caret scenario while its earlier scenarios stay in force. The README wording matches the new behaviour. The change is internally consistent, contains no unrelated, temporary or generated file, weakens no test and adds no test that reads documentation. Only cosmetic leftovers remain (an unreflowed README sentence and a now-redundant local width in the composition), which are not requirement defects.

## Requirements

- FR-1: Up and Down move the caret between the visible rows a wrapped message is drawn in, not only between typed lines.: pass — `Composer._rows` builds the rows from `cell_rows` when a width is set and Up/Down move between them; `DrawnRowsTest` covers a 26-character message at width 10 walking the rows.
- FR-2: Down on the last visible row reaches the end of the text and Up on the first visible row reaches the beginning.: pass — Both branches are explicit in `down()` and `up()`; unit tests assert reaching the end with Down and the beginning with Up.
- FR-3: Every visible row is reachable and text past the wrap can be placed under the caret and edited.: pass — `_land` maps a row and cell column back to a character offset; the test inserts a character at the start of the second row and checks the resulting text and caret.
- FR-4: Movement follows the width the input window draws with, and follows a redrawn window.: pass — `input_room` is shared by `Composition` and `InteractiveSession.fit_composer`, which reads the terminal size at each keystroke; a unit test changes the width and re-walks the rows to both ends.
- FR-5: The horizontal place is kept while passing through rows and clamped to a shorter row's end.: pass — Columns are computed and re-applied in cells via `cell_width` and `_fitting`; the test asserts a column round-trip and clamping on a short final row.
- FR-6: Up/Down inside a multi-row message never replace the composed text with a submitted message, while single-row recall still works.: pass — `up()`/`down()` return True for the boundary rows of a multi-row message and False only when the whole message is drawn as one row, which is what triggers history recall; both cases are tested with a populated history.
- FR-7: Typing, line breaks, left/right, word movement, deletion and pasting keep working as before.: pass — The new width defaults to unset and no other editing method changed; the existing editor tests are untouched and still pass.
- FR-8 / AC-8: A real interactive terminal session with the real client exercises the wrapped-row caret movement, including after a redraw at another width.: pass — The attributed change extends `tests/test_release_audit_session.py`, the installed client on a real pseudo-terminal, whose stated coverage now includes Down/Up over the drawn rows, reaching both ends, editing past the wrap and repeating at another width; the task's declared commands passed.
- FR-9 / AC-9: The real-terminal run fails when Down stops reaching the end, Up stops reaching the beginning, or a row becomes unreachable.: pass — The scenario asserts the end and the beginning of the text and each drawn row, so a regression in `up()`/`down()` makes the asserted observation fail.
- FR-10 / AC-10: The previously delivered terminal behaviours stay in force in the same real-terminal run.: pass — The proof's earlier scenarios (status not reprinted on scrolling or idle, a stable selection, prompt echo) remain in the file and the task only adds the caret scenario.
- FR-11: Evidence comes from the real client in a real terminal, not a stand-in, fake screen, transcript or simulated input.: pass — The proof starts the installed client by name on a pseudo-terminal with a real keyboard and display; the engine stand-in is the pre-existing recorded engine contract and is not the client behaviour under test.
- Code quality: no logical error, no architectural break, no security issue.: pass — The caret placement mirrors the drawing's boundary rule, wide characters are never split, no import cycle is introduced, and no secret or unsafe input handling is added.
- Change hygiene: only files the task needs, no unrelated, temporary, debug or generated file, no weakened or deleted test, no test that reads documentation.: pass — The commit touches the editor, the screen helper, the interactive session, the input unit tests, the whole-session proof and the README paragraph describing the behaviour; no test was removed and no documentation-reading check was added.
- Documentation states the behaviour accurately (README paragraph on the arrow keys).: pass — The text now says the arrow keys move over the rows a long line is drawn in and recall earlier messages while the message fits on one row, which matches the implemented behaviour.

## Blocking

- none

## Test Removals

- none


