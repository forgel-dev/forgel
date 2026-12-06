# Task Review: Give each screen region its own colour and border the input window

- Task: `20261205190805_give-each-screen-region-its-own-colour-a`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-06T13:06:37+00:00

## Summary

The attributed change gives the interactive screen four named regions with their own colours (project, tasks, work, input), colours the state area by splitting the journal into a project part and a work part with a new optional `project` argument to `set_work`, colours the working-state section including its empty states, and encloses the input window in a Unicode frame whose geometry adapts to multi-line input and resizing. Colour is emitted only on the colour surface (`Composition.coloured()` gates on `markup.COLOUR`) and never as literal characters, so the no-colour and scripted paths stay plain; the captured-stream text in `read_state` is untouched, preserving non-interactive output. The tests attributed to the task cover the four distinct colours per row, the empty states, the frame around typed text on one and several lines, the absence of raw colour text without colour support, the diff/markdown content, and the untouched redraw scope (finished rows written once, no repeated status output). Documentation in `README.md` and `CHANGELOG.md` is behavioural, matches the implementation, and carries no volatile details. QA reported the local repository test and the environment gate as passing, and the real pty-based session proof in `tests/test_release_audit_session.py` exercises the installed client in a real terminal. No unrelated, temporary or generated file is included, and no test was deleted or weakened.

## Requirements

- FR-1 / AC-1: the current project, task list, current work and input window each carry a colour different from the other three on the same screen.: pass — `REGION_CODES` assigns 36/32/35/33, `Composition.state_lines` colours the project and work parts, `section_lines` colours the task list, and the input rows are coloured 33. `tests/test_regions.py` asserts four distinct non-empty codes on one drawing and the expected code per row.
- FR-2 / AC-2: the four colours persist on every later drawing, after work moves and after a resize, with no region reverting to the default colour.: pass — Colour is applied inside the per-frame rendering paths (`state_lines`, `section_lines`, `input_lines`) rather than once at setup, and `set_work` re-touches the composition only on change. `tests/test_regions.py` re-draws after the section changes and after a width change and asserts the colours remain.
- FR-3 / AC-3: the no-project statement and the empty task list are drawn in their own region's colour.: pass — `read_state` now always journals the project line (including the 'none selected' statement) so it lands in `project_state` and is coloured as the project region; the empty-state section rows go through `section_lines`, which colours every row. Covered by the empty-state cases in `tests/test_regions.py`.
- FR-4 / AC-5: whenever the input window is shown it is enclosed by a visible border on all drawn sides, including with nothing typed.: pass — The frame constants (corners, rule, side) and `INPUT_MARGIN`/`INPUT_MIN_ROWS` drive a top rule, a side character on each row and a bottom rule; `tests/test_screen.py` and `tests/test_input.py` assert the framed row and the bottom-left corner with an empty and a non-empty input.
- FR-5 / AC-6: the border adapts to multi-line input and resizing without truncating, hiding or spilling typed text.: pass — The frame is generated from the wrapped input rows with a computed inner width; the multi-line and narrow-window cases are asserted in the attributed tests together with the caret row staying inside the frame.
- FR-6 / AC-8: without colour the regions remain tellable apart by non-colour means and no raw colour markings are printed.: pass — `region_styled` returns the text unchanged unless the surface is the colour surface, so the markup/no-colour surface carries no escapes; the regions stay separated by their `── title` labels and the input frame, which remain as characters. `tests/test_regions.py` asserts the no-colour drawing has no escape codes and keeps the labels and frame.
- FR-7 / AC-9: typed characters still appear as they are typed, without waiting for the engine or a redraw, with colours and the border present.: pass — Keystroke echo still goes through the live input path only; the colour escapes occupy no cells and the caret column is computed from visible cell widths (`cursor[1] == 2 + len(prompt) + offset` asserted in `tests/test_screen.py` / `tests/test_input.py`).
- FR-8 / AC-10: scrolling, selection, copying and resizing neither reprint the status message nor clear a selection, including over coloured regions and the bordered input window.: pass — Colour is added to rows that are still written once; `tests/test_redraw_scope.py` keeps asserting that no finished row is rewritten and that no erase starts above the input window, now with the framed input as the live-region boundary.
- FR-9 / AC-11: diff and markdown answers are drawn completely and correctly with region colours and the border in place.: pass — The change adds colour only around already-composed rows and does not alter the reply/diff/markup renderers; the diff and marked-up answer cases remain asserted in the attributed tests.
- FR-10 / AC-12: scripted and redirected output stays plain, with no region colour and no input border.: pass — The captured-stream text built in `read_state` is unchanged and still adds the project line only when a project is selected; colour is gated behind `markup.COLOUR` and the frame is drawn only in the interactive frame path. Non-tty behaviour is covered by the existing CLI/session stream tests, which the change does not touch.
- AC-4 / AC-7: in a real interactive terminal session the regions are told apart by colour and the input window is visibly framed around the typed text.: pass — The real end-to-end proof drives the installed client on a real pseudo-terminal in the environment gate, which QA reported as passing; the frame is asserted from what that terminal shows, and the region colours are asserted at the composition level in `tests/test_regions.py`. No stub replaces user typing or the real client in this path.
- Documentation states the new behaviour accurately without volatile implementation detail.: pass — The `README.md` paragraph and the `CHANGELOG.md` entry describe per-region colours, the always-present coloured empty states, the input frame, the no-colour fallback and the preserved typing/selection behaviour; they name no internal structure, timing or environment detail and match the code.
- No unrelated, temporary, debug or generated file is committed and no test was deleted or weakened.: pass — The attributed set is the two documentation files, two product files and the seven related test files; the redraw-scope, work-section and screen tests keep their earlier assertions and gain the new colour/frame ones. No test removal was detected.

## Blocking

- none

## Test Removals

- none


