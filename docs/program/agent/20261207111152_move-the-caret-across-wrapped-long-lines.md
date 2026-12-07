# Agent Run: Move the caret across wrapped long lines with Up and Down

- Task: `20261207111152_move-the-caret-across-wrapped-long-lines`
- Status: `done`
- Repository: `code`
- Steps: 68
- Finished: 2026-12-07T19:04:28+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The width used for caret movement is read from the terminal at each keystroke, so a window redrawn at another size is followed on the next key rather than through a resize event.
- A caret at the end of a typed line sits on that line's last drawn row, exactly as the window draws it, so Down on that row reaches the end and Up leaves it.
- The horizontal place is kept per movement only: landing on a shorter row clamps the caret to that row's end and does not remember a wider desired column, as the acceptance describes.
- A surface that draws no input window (a captured stream) keeps the typed-line meaning of Up and Down, since there are no drawn rows to walk.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 68
- Estimated input tokens (all calls): 6090742
- Provider input/output tokens: 6283934 / 51236
- Provider cache hit/miss tokens: 6201344 / 82590
- Estimated prompt at the end: 118720 tokens
- State: not needed

## Specification (`docs/program/specs/20261207111152_move-the-caret-across-wrapped-long-lines.md`)

# Task Spec: Move the caret across wrapped long lines with Up and Down

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the caret across wrapped long lines with Up and Down |
| Project | — |
| Task | `20261207111152_move-the-caret-across-wrapped-long-lines` |
| Plan | `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-07T11:11:52+00:00 |
| Source | Plan `20261207103924_make-the-forgel-code-terminal-client-cho` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the Forgel Code terminal client the caret walks only the typed lines of the composed message, not the visible rows those lines are drawn in. A long single-line message that the input window wraps over several rows therefore cannot be navigated with Up and Down: Down on the last visible row does nothing, only the part of the text before the wrap can be reached, and Up on the first row falls through into the history of previously submitted messages instead of reaching the beginning of what the owner is writing. The owner cannot correct with the keyboard the part of a long message that lies past the wrap.

**Outcome:** Up and Down move the caret through every visible row of the composed message exactly as the input window draws it. Down from the last visible row puts the caret at the end of the text, Up from the first visible row puts it at the beginning, the horizontal place is kept while passing through wrapped rows, and the text after the wrap can be placed under the caret and edited. While the message occupies a single visible row, Up and Down still recall submitted messages, so that ability is not lost. All of it is exercised in a real interactive terminal session, and the run fails when any of it regresses.

## Product Intent

Keyboard navigation must behave like a normal text editor, including on long, wrapped lines, so the owner can reach and edit any part of a message rather than only the fragment visible before the wrap.

## User Experience

The owner types a long message that wraps over several rows, presses Down and watches the caret walk down the visible rows until it reaches the end of the text, then presses Up and walks back to the beginning of the first row. Text after the wrap becomes reachable and editable, the caret keeps its column while passing through rows of the same length and stops at the row's end where the row is shorter, and nothing the owner typed is silently replaced by an earlier message while they are moving inside one message.

## Roadmap

—

## Goals

- Make Up and Down walk the whole composed message as it is drawn, wrapped rows included
- Let the owner reach and edit the end of a long message from the keyboard
- Stop caret movement inside a multi-row message from silently falling into submitted-message history
- Prove the behaviour in a real terminal where a regression fails the run

## Non-Goals

- Automatic resolution of the active project from the startup folder — a sibling part of the same request
- Inheriting the engine's current project when the startup folder lies in no attached repository — a sibling part of the same request
- Live, updating progress of the running task or release — a sibling part of the same request
- Changing the engine's own project selection rules
- Introducing mouse-driven editing beyond what already works
- Adding a second client, an alternative entry point or a web interface
- Redesigning the screen layout, the colours of the regions or the compact work-state section

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Up/Down move between lines but on long lines do not reach the start or the end; Down on a long last line must move to the end of the line, which today does nothing and shows only the part of the line before the wrap. | D-040, owner message, remark 4 of 'Замечания по Forgel Code', recorded in docs/program/decisions.md |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | D-041, owner conversation about the client screen plus the same message, recorded in docs/program/decisions.md |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, including typing text, entering commands, scrolling, selection and copying, and the different answer formats such as diffs and markdown. | D-019, owner message 2026-12-02, recorded in docs/program/decisions.md |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-020, owner message 2026-12-02, recorded in docs/program/decisions.md |
| — | The reported terminal defects — a status message reprinted on scrolling or selection, a selection that disappears so text cannot be copied, and a visible typing delay — must be fixed rather than worked around. | D-018, owner message 2026-12-02, recorded in docs/program/decisions.md |

## Functional Requirements

- **FR-1**: When the composed message is drawn over more visible rows than it has typed line breaks, Up and Down move the caret between those visible rows, not only between typed lines.
- **FR-2**: Down pressed while the caret is on the last visible row of the message moves the caret to the end of the text, and Up pressed while the caret is on the first visible row moves it to the beginning of the text.
- **FR-3**: Every visible row of a long message is reachable with Up and Down, so text that lies past the wrap can be placed under the caret and edited like any other text.
- **FR-4**: Movement follows the width the input window itself draws with, so what the owner sees is what they navigate; when the drawn rows change, further Up and Down follow the new rows and still reach the beginning and the end of the text.
- **FR-5**: While passing through wrapped rows the caret keeps its horizontal place as far as the target row allows — it lands at the same column where that row is long enough and at the row's end where it is shorter.
- **FR-6**: While the composed message occupies more than one visible row, Up on the first row and Down on the last row move the caret within the message and never replace the composed message with an earlier submitted message; recalling submitted messages with Up and Down stays available while the composed message occupies a single visible row.
- **FR-7**: Every other editing behaviour of the input keeps working as before — typing, inserting a line break, moving left and right, word movement, deletion and pasting text of any length.
- **FR-8**: A real interactive terminal session with the real client exercises caret movement over a long wrapped message: the owner moves down through the visible rows to the end of the text, back up to the beginning, places the caret on text past the wrap and edits it, and repeats the movement after the window is redrawn at a different width.
- **FR-9**: That real-terminal exercise fails when Down on the last visible row stops reaching the end of the text, when Up on the first visible row stops reaching the beginning, or when a visible row of a long message stops being reachable.
- **FR-10**: The previously delivered terminal behaviours stay in force and are still exercised by the product's real-terminal exercise: a status message is not reprinted on scrolling, selection or idle, a selection stays and can be copied, a keystroke is echoed without noticeable delay, the screen regions keep their distinct appearance, the input window keeps its border and the work-state section stays compact.
- **FR-11**: Evidence comes from the real client driven in a real terminal; a stand-in, a fake screen, a recorded transcript or simulated input is never accepted as evidence for any of these behaviours.

## User Stories

- As the owner, I want Down on the last visible row of a long message to put the caret at the end of the text so that I can finish or correct the sentence I cannot see.
- As the owner, I want Up on the first visible row to put the caret at the beginning of the text so that I can fix the opening of a long message without retyping it.
- As the owner, I want the caret to keep its place while passing through wrapped rows so that the arrow keys behave like the text editor I am used to.
- As the owner, I want moving inside a long message to never replace what I typed with an earlier message so that I do not lose my text.
- As the owner, I want this proven in a real terminal so that a regression is caught instead of returning unnoticed.

## Acceptance Criteria

- **AC-1**: With one long message drawn over several visible rows, pressing Down moves the caret to each following visible row in turn and finally to the end of the message text, and pressing Up from there returns it row by row and finally to the beginning of the message text.
- **AC-2**: After the caret has reached the end of the text with Down on the last visible row, typing appends characters at the end of the message and those characters appear past the fragment that was reachable before the fix.
- **AC-3**: In a message that wraps, the caret can be placed on text past the wrap and that text can be changed, and the input window then shows the changed text.
- **AC-4**: After the window is made narrower or wider so the same message is drawn in a different number of rows, Up and Down follow the new rows and still reach the beginning and the end of the text.
- **AC-5**: Moving down and then up through rows of equal length returns the caret to the column it started from, and moving onto a shorter row lands the caret at that row's end rather than beyond it.
- **AC-6**: In a message occupying several visible rows, pressing Up on the first row and Down on the last row leaves the composed text unchanged except for the caret position and never replaces it with an earlier submitted message.
- **AC-7**: In a message occupying a single visible row, pressing Up still recalls the previously submitted message and pressing Down returns to the text that was being composed, and typing, line breaks, left and right movement, word movement, deletion and pasting still behave as before.
- **AC-8**: A real interactive terminal session with the real client shows the owner moving down through the visible rows of a long wrapped message to the end of the text, moving back up to the beginning, editing text past the wrap, and moving again after the window is redrawn at a different width.
- **AC-9**: That real-terminal run fails when Down on the last visible row stops reaching the end of the text, when Up on the first visible row stops reaching the beginning, or when a visible row of a long message stops being reachable.
- **AC-10**: In the same real-terminal run the previously delivered behaviours still hold — no status message reprinted on scrolling, selection or idle, a selection that stays and can be copied, a keystroke echoed without noticeable delay — and nothing claimed by this task is shown through a stand-in, a fake screen, a recorded transcript or simulated input.

## Work Packages

### 1. Caret movement across the drawn rows
- When the composed message is drawn over more visible rows than it has typed line breaks, Up and Down move the caret between those visible rows, not only between typed lines.
- Down pressed while the caret is on the last visible row of the message moves the caret to the end of the text, and Up pressed while the caret is on the first visible row moves it to the beginning of the text.
- Every visible row of a long message is reachable with Up and Down, so text that lies past the wrap can be placed under the caret and edited like any other text.
- Movement follows the width the input window itself draws with, so what the owner sees is what they navigate; when the drawn rows change, further Up and Down follow the new rows and still reach the beginning and the end of the text.
- With one long message drawn over several visible rows, pressing Down moves the caret to each following visible row in turn and finally to the end of the message text, and pressing Up from there returns it row by row and finally to the beginning of the message text.
- After the caret has reached the end of the text with Down on the last visible row, typing appends characters at the end of the message and those characters appear past the fragment that was reachable before the fix.
- In a message that wraps, the caret can be placed on text past the wrap and that text can be changed, and the input window then shows the changed text.
- After the window is made narrower or wider so the same message is drawn in a different number of rows, Up and Down follow the new rows and still reach the beginning and the end of the text.

### 2. Horizontal place and submitted-message recall
- While passing through wrapped rows the caret keeps its horizontal place as far as the target row allows — it lands at the same column where that row is long enough and at the row's end where it is shorter.
- While the composed message occupies more than one visible row, Up on the first row and Down on the last row move the caret within the message and never replace the composed message with an earlier submitted message; recalling submitted messages with Up and Down stays available while the composed message occupies a single visible row.
- Every other editing behaviour of the input keeps working as before — typing, inserting a line break, moving left and right, word movement, deletion and pasting text of any length.
- Moving down and then up through rows of equal length returns the caret to the column it started from, and moving onto a shorter row lands the caret at that row's end rather than beyond it.
- In a message occupying several visible rows, pressing Up on the first row and Down on the last row leaves the composed text unchanged except for the caret position and never replaces it with an earlier submitted message.
- In a message occupying a single visible row, pressing Up still recalls the previously submitted message and pressing Down returns to the text that was being composed, and typing, line breaks, left and right movement, word movement, deletion and pasting still behave as before.

### 3. Real-terminal verification
- A real interactive terminal session with the real client exercises caret movement over a long wrapped message: the owner moves down through the visible rows to the end of the text, back up to the beginning, places the caret on text past the wrap and edits it, and repeats the movement after the window is redrawn at a different width.
- That real-terminal exercise fails when Down on the last visible row stops reaching the end of the text, when Up on the first visible row stops reaching the beginning, or when a visible row of a long message stops being reachable.
- The previously delivered terminal behaviours stay in force and are still exercised by the product's real-terminal exercise: a status message is not reprinted on scrolling, selection or idle, a selection stays and can be copied, a keystroke is echoed without noticeable delay, the screen regions keep their distinct appearance, the input window keeps its border and the work-state section stays compact.
- Evidence comes from the real client driven in a real terminal; a stand-in, a fake screen, a recorded transcript or simulated input is never accepted as evidence for any of these behaviours.
- A real interactive terminal session with the real client shows the owner moving down through the visible rows of a long wrapped message to the end of the text, moving back up to the beginning, editing text past the wrap, and moving again after the window is redrawn at a different width.
- That real-terminal run fails when Down on the last visible row stops reaching the end of the text, when Up on the first visible row stops reaching the beginning, or when a visible row of a long message stops being reachable.
- In the same real-terminal run the previously delivered behaviours still hold — no status message reprinted on scrolling, selection or idle, a selection that stays and can be copied, a keystroke echoed without noticeable delay — and nothing claimed by this task is shown through a stand-in, a fake screen, a recorded transcript or simulated input.

## End-to-end Scope

—

## Scope Boundaries

- Caret movement with Up and Down across the visible rows a wrapped message is drawn in
- Reaching the end of the text with Down from the last visible row and the beginning of the text with Up from the first visible row
- Keeping the horizontal place while passing through wrapped rows, clamped to the target row's end
- Editing the part of a long message that lies after the wrap
- Up and Down no longer falling into submitted-message history while the composed message occupies several visible rows, with that recall kept for a single-row message
- The client's real-terminal verification exercising caret movement over a long wrapped message and failing when it regresses
- Automatic resolution of the active project from the startup folder — a sibling part of the same request
- Inheriting the engine's current project when the startup folder lies in no attached repository — a sibling part of the same request
- Live, updating progress of the running task or release — a sibling part of the same request
- Changing the engine's own project selection rules
- Introducing mouse-driven editing beyond what already works
- Adding a second client, an alternative entry point or a web interface
- Redesigning the screen layout, the colours of the regions or the compact work-state section

## Risks

- Moving the caret by redrawing the screen could reintroduce the repeated-status and lost-selection defects the owner already reported.
- Movement computed from a width other than the one the input window draws with would leave part of a long message unreachable again or make the caret jump between rows inconsistently.
- Widening caret movement to wrapped rows can break the recall of submitted messages unless the single-row case is deliberately preserved.
- Very long messages in a narrow window produce many rows; navigation must stay usable there rather than degrading into a crawl or a lost caret.
- Exercising the caret through a stand-in rather than the real client in a real terminal would let the defect return unnoticed.

## Open Questions

- None.

## Assumptions

- Up and Down navigate the visible rows of the composed message as the input window draws it; a typed line break remains a row boundary as before.
- While a message occupies one visible row, Up and Down keep their present meaning of recalling submitted messages, so the fix does not take that ability away.
- Keeping the horizontal place means landing on the same column where the target row is long enough and at the target row's end where it is shorter.
- The width used for navigation is the width the input window itself draws with, so a change in the drawn rows is followed immediately.
- The real-terminal exercise is extended with the wrapped-line navigation rather than replaced, and its existing scenarios remain in force.
- The other three remarks of the same request are delivered by sibling work and are not re-implemented here.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for caret movement across wrapped long lines with Up and Down, with real-terminal verification.
- 1.1.0 — Requirements and acceptance grouped into cohesive work packages; implementation details removed from requirements, acceptance, constraints and assumptions.
- 1.2.0 — Work packages given titles; every requirement and acceptance index placed in exactly one package.
- 1.3.0 — Corrupted drafting text removed; rewritten with concrete requirements, matching acceptance criteria, and an explicit declaration of the real-terminal run and the named scenarios this task affects.
- 1.4.0 — Cohesive work packages restored with every requirement and acceptance index appearing once, and implementation wording taken out of requirements, acceptance, constraints and goals.
- 1.5.0 — The real-terminal verification package's acceptance criteria split so every index in every package is in range and no package exceeds four acceptance criteria.


## Summary

Up and Down now move the caret over the rows the input window draws the composed message in, not only over the typed lines.

Product change:
- The composer wraps each typed line with the same row splitting and the same width the input window draws with, and Up/Down walk those rows. The horizontal place is carried between rows in display cells and clamped to the target row's end; a wide character is never split.
- On the first drawn row, Up goes to the beginning of the text; on the last drawn row, Down goes to the end of the text. While the message occupies more than one drawn row these keys never recall a submitted message; while it occupies a single drawn row they still recall and restore it as before. Every other editing key is untouched.
- The session reads the drawn width at each keystroke, so a window redrawn at another width is followed at the next key; a surface that draws no window (a captured stream) keeps the typed-line behaviour.

Verification:
- Unit tests (tests/test_input.py) cover walking every row of a long line to the end and back to the beginning, editing text past the wrap, appending at the end after Down on the last row, keeping and clamping the column, no history recall inside a multi-row message, history still working for a single-row message, following a changed width, wide characters staying whole, and the drawn rows holding exactly the width the window gives them.
- The real-terminal proof (tests/test_release_audit_session.py) drives the installed client on a pseudo-terminal: it submits a message so history exists, types a long wrapped message, presses Up to reach the wrapped row and edits text there, presses Down to the end and appends, presses Up back to the beginning and inserts there, then narrows the window with a real window-size change and walks the new rows to the end again. The caret is read from the terminal's own cursor inside the framed window, and the drawn rows from the screen.
- I confirmed the real-terminal run fails when the drawn width is not given to the composer: Up then recalled the submitted message and no drawn row was reachable.
- Full repository gate `python3 -m unittest discover -s tests`: 804 tests, OK.

Documentation: the README's description of the arrow keys now states that they move over the rows a long line is drawn in and recall earlier messages while the message fits one row.

## Files Changed

- `README.md`
- `forgel_code/editor.py`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `tests/test_input.py`
- `tests/test_release_audit_session.py`

## Commands

- `["grep", "-rn", "skipUnless", "tests/test_install.py", "tests/test_install_engine.py", "tests/test_release_audit_installed.py"]` → exit 1
- `["grep", "-n", "class EngineCase", "-A", "80", "tests/test_install_engine.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_input", "tests.test_screen", "tests.test_interactive", "tests.test_regions", "tests.test_live_work", "tests.test_work_section"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_input"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_input"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_input"]` → exit 0
- `["grep", "-n", "INPUT_MIN_ROWS\\|def size", "forgel_code/screen.py", "forgel_code/terminal.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-n", "Up\\|history\\|wrapped", "README.md"]` → exit 0
- `["grep", "-rn", "Arrow\\|arrow\\|Ctrl-P\\|recall", "README.md"]` → exit 0
- `["grep", "-rn", "_cell_pieces", "forgel_code", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_input", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "tests.test_input"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
....................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 804 tests in 579.656s

OK

```

## Actions

- read_files: 2 file(s) — Read the editor and key handling to find caret movement logic.
- search_files: wrap|textwrap|rows_for|input_rows @ forgel_code
- search_files: composer|Composer @ forgel_code
- read_file: forgel_code/screen.py — Read wrapping helpers in screen.py.
- read_file: forgel_code/interactive.py — Read the session input drawing code.
- search_files: def paint|caret @ forgel_code/screen.py
- read_file: forgel_code/screen.py — Read input_lines to see how the input window wraps.
- read_file: forgel_code/interactive.py — Read the key handling path of the session.
- read_file: forgel_code/interactive.py — Read the session constructor where the composer is created.
- read_file: forgel_code/screen.py — Read screen.py imports and constants to check for cycles.
- search_files: _cell_pieces|cell_width|cell_rows|INPUT_MARGIN @ . — Find all users of the wrapping helpers.
- search_files: history_previous|history_next|Composer\(|\.up\(\)|\.down\(\)|\"up\"|\"down\" @ tests
- read_file: tests/test_input.py — Read existing composer tests.
- search_files: pty|openpty|forkpty @ .
- read_file: tests/test_release_audit_session.py — Read the real-terminal e2e test to extend it.
- read_file: tests/test_release_audit_installed.py — Understand the installed-client test base and its cost.
- read_file: tests/display.py — Understand the terminal display emulator used for reading the screen.
- bash: grep -n "skip\|setUpClass\|def setUp" /Users/okalistratov/Documents/sites/code/tests/test_install_engine.py | head -40; echo ---; grep -rn "skipUnless\|skipIf\|SKIP" /Users/okalistratov/Documents/sites/code/tests/test_install.py | head -20 — Check whether the install-based tests are skipped in the gate.
- run: ['grep', '-rn', 'skipUnless', 'tests/test_install.py', 'tests/test_install_engine.py', 'tests/test_release_audit_installed.py'] — Check for skip conditions in install-based tests.
- run: ['grep', '-n', 'class EngineCase', '-A', '80', 'tests/test_install_engine.py'] — Read the EngineCase setup to know the cost of an installed session test.
- read_file: tests/delivery_engine.py — Read the stand-in engine used by the real-terminal proof.
- read_file: forgel_code/screen.py — Read the screen painter to understand redraw on resize.
- read_file: forgel_code/interactive.py — Read interactive imports to add the width helper.
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py — Use the shared row splitting and the shared room calculation in the input window.
- edit_file: forgel_code/editor.py
- edit_file: forgel_code/editor.py — Add the column-to-character mapping used when landing on a drawn row.
- edit_file: forgel_code/editor.py — Give the composer the width its rows are drawn with.
- edit_file: forgel_code/editor.py — Move the caret across the drawn rows instead of the typed lines.
- edit_file: forgel_code/editor.py — State the new meaning of Up and Down in the key handler.
- edit_file: forgel_code/interactive.py — Import the width the input window draws with.
- edit_file: forgel_code/interactive.py — Read the drawn width at each keystroke before the composer acts on it.
- run: ['python3', '-m', 'unittest', 'tests.test_input', 'tests.test_screen', 'tests.test_interactive', 'tests.test_regions', 'tests.test_live_work', 'tests.test_work_section'] — Check the existing editor and screen tests still pass.
- edit_file: tests/test_input.py — Add unit tests for caret movement across drawn rows.
- edit_file: tests/test_input.py — Match the caret place the drawing gives the end of the text.
- edit_file: tests/test_input.py — Assert the message is kept while the caret walks its rows.
- edit_file: tests/test_input.py — Walk onto the wide-character row from a known column.
- edit_file: tests/test_input.py — Guard that navigation and drawing share one width.
- read_file: tests/test_input.py — Inspect the screen tests region to remove the duplicate.
- read_file: tests/test_input.py — Read the rest of the added screen test.
- run: ['python3', '-m', 'unittest', 'tests.test_input'] — Run the new caret navigation unit tests.
- edit_file: tests/test_input.py — Start the wide-character walk from the beginning of the message.
- run: ['python3', '-m', 'unittest', 'tests.test_input'] — Re-run the input tests after the fix.
- edit_file: tests/test_input.py — Walk up row by row to the beginning of the message.
- run: ['python3', '-m', 'unittest', 'tests.test_input'] — Re-run the input tests.
- run: ['grep', '-n', 'INPUT_MIN_ROWS\\|def size', 'forgel_code/screen.py', 'forgel_code/terminal.py'] — Check the input window minimum and how the terminal size is read.
- read_file: forgel_code/terminal.py — Read how the terminal size is read.
- edit_file: tests/test_release_audit_session.py — Name the keys the caret exercise sends.
- edit_file: tests/test_release_audit_session.py — Read the caret from the terminal and resize the window.
- edit_file: tests/test_release_audit_session.py — Let a scenario choose the terminal's window size.
- edit_file: tests/test_release_audit_session.py — Read the input window rows and observe the caret.
- edit_file: tests/test_release_audit_session.py — Add the real-terminal wrapped-line navigation scenario.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in'] — Run the new real-terminal caret scenario.
- edit_file: tests/test_release_audit_session.py — Compare the caret with the row the message actually ends on.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in'] — Re-run the real-terminal caret scenario.
- edit_file: forgel_code/interactive.py — Check the real-terminal scenario fails when the caret cannot walk wrapped rows.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in'] — Confirm the real-terminal run fails with the regression.
- edit_file: forgel_code/interactive.py — Restore the real width after the regression check.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate.
- run: ['grep', '-n', 'Up\\|history\\|wrapped', 'README.md'] — Check whether the README states the old Up/Down behaviour.
- run: ['grep', '-rn', 'Arrow\\|arrow\\|Ctrl-P\\|recall', 'README.md'] — Look for documented key bindings of the input.
- read_file: README.md — Read the README passage about the arrow keys.
- edit_file: README.md — Keep the documented input behaviour true after the change.
- read_file: forgel_code/editor.py — Review the final editor head.
- read_file: forgel_code/editor.py — Review the final caret movement code.
- read_file: forgel_code/screen.py — Review the shared row and room helpers.
- read_file: forgel_code/screen.py — Review the input window drawing after the change.
- run: ['grep', '-rn', '_cell_pieces', 'forgel_code', 'tests'] — Confirm no reference to the renamed helper remains.
- edit_file: tests/test_release_audit_session.py — Record the added scenario in the proof's own description.
- run: ['python3', '-m', 'unittest', 'tests.test_input', 'tests.test_release_audit_session'] — Re-run the touched test modules after the doc edit.
- read_file: tests/test_release_audit_session.py — Review the added scenario as a whole.
- edit_file: tests/test_release_audit_session.py — Use the named prompt instead of repeating it.
- edit_file: tests/test_release_audit_session.py — Keep the added lines short and the closing comment accurate.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in', 'tests.test_input'] — Final run of the changed tests.
