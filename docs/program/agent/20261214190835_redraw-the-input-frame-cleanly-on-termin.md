# Agent Run: Redraw the input frame cleanly on terminal resize

- Task: `20261214190835_redraw-the-input-frame-cleanly-on-termin`
- Status: `done`
- Repository: `code`
- Steps: 69
- Finished: 2026-12-15T00:38:30+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Terminal size is read from the output stream's terminal descriptor so real window resizes are reflected even when size is not overridden; non-terminal streams keep the shutil fallback.
- Sizes are normalized to at least one cell per dimension; the previous 20-column and 6-row minimums are removed because every terminal size the window can take must be supported.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 69
- Estimated input tokens (all calls): 6816185
- Provider input/output tokens: 9044362 / 65221
- Provider cache hit/miss tokens: 8931584 / 112778
- Estimated prompt at the end: 123365 tokens
- State: not needed

## Specification (`docs/program/specs/20261214190835_redraw-the-input-frame-cleanly-on-termin.md`)

# Task Spec: Redraw the input frame cleanly on terminal resize

## Document Information

| Field | Value |
|-------|-------|
| Feature | Redraw the input frame cleanly on terminal resize |
| Project | — |
| Task | `20261214190835_redraw-the-input-frame-cleanly-on-termin` |
| Plan | `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T19:08:35+00:00 |
| Source | Plan `20261214184801_deliver-live-uninterrupted-visibility-of` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Resizing the Forgel Code terminal window still leaves stray frame fragments, duplicated input-box borders and misplaced characters on screen, including while the input area is being drawn. The client must keep the visible screen clean at any terminal size so the input area and running work remain readable.

**Outcome:** After any terminal window resize, including repeated resizes and resizes during active drawing or live work updates, the screen is laid out for the new size with exactly one complete input frame, no stray or duplicated border fragments, and the typed input and visible session state preserved. The behaviour is proven in a real interactive terminal session and fails on regression.

## Product Intent

Forgel Code is the owner's real interactive terminal client over the Forgel engine and must feel like Claude Code: its screen must stay clean and readable at any terminal size, and the input area must never break into stray or duplicated frame pieces while work is running.

## User Experience

The owner resizes the terminal mid-session, including while the input box is visible and while work or progress is being shown. The screen adapts to the new dimensions with one correctly drawn input box, no leftover frame characters or duplicated borders, and the typed input and visible work remain where the owner expects them.

## Roadmap

—

## Goals

- Remove all stray frame fragments, duplicated borders and misplaced characters caused by terminal resize.
- Guarantee exactly one complete input frame at every supported terminal size and during active drawing.
- Preserve typed input, cursor position and visible session state across resize.
- Keep resize behaviour proven in a real interactive terminal session with regression detection.

## Non-Goals

- Redesigning the screen's visual identity, palette, layout, border style, logo or version block.
- Changing live progress content or streaming behaviour delivered by the background runtime.
- Changing the bounded startup history, structured task list, task detail view or in-flight request indicator.
- Changing project modes, agent question interface, typed command entry, paste behaviour or other previously delivered client behaviour.
- Changing the background runtime's behaviour, outputs or release mechanics.
- Adding pagination, search or new task-list features.
- Changing release policy, publication flow or roadmap mechanics.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-067: Window resize must leave no frame artifacts; the input border must redraw cleanly. | Current owner message, item 2 |
| — | D-042: Bottom-of-screen artefacts on resize must be removed. | Owner message, item 1 (earlier resize remark) |
| — | D-035: The screen's regions — current project, task list, input window and current work — are made visibly distinct with different colours, and the input window has a border. | Owner message 'Замечания по Forgel Code', item 3 |
| — | D-071: Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | Earlier decisions D-019, D-020, D-051 |

## Functional Requirements

- **FR-1**: After a terminal size change, the screen is laid out for the new dimensions and the input area appears as exactly one complete bordered box with every corner and edge present once at the correct positions, without border fragments, duplicated edges or characters left from the previous layout.
- **FR-2**: The clean result holds for both growing and shrinking window sizes, and for narrow, short and large terminal sizes: no missing border, extra border, truncated frame or overlapping text.
- **FR-3**: Once a resize settles, no stray frame characters, partial borders, duplicated corners or edges, misplaced fragments or stale characters remain anywhere on the screen, in particular in and below the input area.
- **FR-4**: A resize that happens while a request is being processed, while output, progress or status is updating, or while other screen regions are visible leaves a clean final layout with a single complete input border, the distinct region colours intact and the current work still visible.
- **FR-5**: Resizing preserves the typed input exactly, including multi-line and wrapped text, keeps the cursor at its corresponding position within that text, and keeps the visible conversation and work state; text is not lost, duplicated, reset or moved to a wrong line.
- **FR-6**: A burst of window size changes settles into a clean screen for the final size and stays stable there, without further stray redraws, reprinted status output or recurring artifacts.
- **FR-7**: The resize behaviour is demonstrable in a real interactive terminal session with real resize events, and a regression that brings back stray fragments or duplicated input borders counts as a failure.

## User Stories

- As the owner, I want resizing the terminal mid-session to leave one clean input box with no stray frame fragments, so that I can keep working without visual corruption.
- As the owner, I want long multi-line input to remain intact and correctly wrapped after a resize, so that I do not lose or misplace what I typed.
- As the owner, I want the screen to stay clean while work and progress update during a resize, so that running work stays readable.
- As the owner, I want real-terminal verification to fail when resize artifacts return, so that this defect does not come back unnoticed.

## Acceptance Criteria

- **AC-1**: After a single window size change while the input area is visible and holds short text, the screen shows exactly one complete input box with every corner and edge once and no stray fragments or characters left from the previous layout.
- **AC-2**: After resizing to a narrow, a short and a larger size, and from a larger to a smaller size, the input box stays complete and within the visible screen with readable text and no truncated, missing or duplicated border.
- **AC-3**: Repeatedly resizing while the input area is being drawn or updated leaves no partial borders, duplicated corners or misplaced fragments once the final size is reached.
- **AC-4**: With a long multi-line input wrapped across several lines and the cursor in the middle of the text, resizing smaller and then larger keeps all typed text in order, wrapped for the new width, with the cursor at the corresponding text position and exactly one clean input box.
- **AC-5**: While work output, progress or status is updating, resizing keeps the current visible work shown at the new size, leaves the input border single and complete, removes stale lines and fragments, and keeps existing region colours distinct.
- **AC-6**: A rapid sequence of different window sizes ending at a known final size leaves the screen clean and stable at that size, preserves the typed input and visible history, and leaves no duplicated border or stray fragments anywhere, including at the bottom of the screen.
- **AC-7**: In a real interactive terminal session with real resize events, resizing while the input area is drawn and work is visible produces a clean final screen; if stray fragments or duplicated input borders appear, the verification fails.

## Work Packages

### 1. Clean input frame after a terminal resize
- After a terminal size change, the screen is laid out for the new dimensions and the input area appears as exactly one complete bordered box with every corner and edge present once at the correct positions, without border fragments, duplicated edges or characters left from the previous layout.
- The clean result holds for both growing and shrinking window sizes, and for narrow, short and large terminal sizes: no missing border, extra border, truncated frame or overlapping text.
- Once a resize settles, no stray frame characters, partial borders, duplicated corners or edges, misplaced fragments or stale characters remain anywhere on the screen, in particular in and below the input area.
- After a single window size change while the input area is visible and holds short text, the screen shows exactly one complete input box with every corner and edge once and no stray fragments or characters left from the previous layout.
- After resizing to a narrow, a short and a larger size, and from a larger to a smaller size, the input box stays complete and within the visible screen with readable text and no truncated, missing or duplicated border.
- Repeatedly resizing while the input area is being drawn or updated leaves no partial borders, duplicated corners or misplaced fragments once the final size is reached.

### 2. Typed input and visible state preserved across a resize
- Resizing preserves the typed input exactly, including multi-line and wrapped text, keeps the cursor at its corresponding position within that text, and keeps the visible conversation and work state; text is not lost, duplicated, reset or moved to a wrong line.
- With a long multi-line input wrapped across several lines and the cursor in the middle of the text, resizing smaller and then larger keeps all typed text in order, wrapped for the new width, with the cursor at the corresponding text position and exactly one clean input box.

### 3. Clean screen while work is live and through repeated resizes
- A resize that happens while a request is being processed, while output, progress or status is updating, or while other screen regions are visible leaves a clean final layout with a single complete input border, the distinct region colours intact and the current work still visible.
- A burst of window size changes settles into a clean screen for the final size and stays stable there, without further stray redraws, reprinted status output or recurring artifacts.
- While work output, progress or status is updating, resizing keeps the current visible work shown at the new size, leaves the input border single and complete, removes stale lines and fragments, and keeps existing region colours distinct.
- A rapid sequence of different window sizes ending at a known final size leaves the screen clean and stable at that size, preserves the typed input and visible history, and leaves no duplicated border or stray fragments anywhere, including at the bottom of the screen.

### 4. Resize proven in a real interactive terminal
- The resize behaviour is demonstrable in a real interactive terminal session with real resize events, and a regression that brings back stray fragments or duplicated input borders counts as a failure.
- In a real interactive terminal session with real resize events, resizing while the input area is drawn and work is visible produces a clean final screen; if stray fragments or duplicated input borders appear, the verification fails.

## End-to-end Scope

—

## Scope Boundaries

- Correct screen layout and redraw behaviour after terminal resize events in Forgel Code.
- A single complete input frame at any terminal width and height, including narrow and short windows.
- Clean screen after repeated or rapid resizes, including while the input area is being drawn or updated.
- Clean screen while active work, progress or status output is being shown.
- Preservation of typed input, cursor position within that input, and visible conversation or work state across resizes.
- Real-terminal verification of resize behaviour, including resizing while the input area is drawn.
- Redesigning the screen's visual identity, palette, layout, border style, logo or version block.
- Changing live progress content or streaming behaviour delivered by the background runtime.
- Changing the bounded startup history, structured task list, task detail view or in-flight request indicator.
- Changing project modes, agent question interface, typed command entry, paste behaviour or other previously delivered client behaviour.
- Changing the background runtime's behaviour, outputs or release mechanics.
- Adding pagination, search or new task-list features.
- Changing release policy, publication flow or roadmap mechanics.

## Risks

- Resize events can arrive in bursts and interleave with active rendering or streaming output, so a fix that only handles an idle screen can still leave fragments during active work.
- Reflowing long wrapped multi-line input without stale characters from the previous width can regress cursor placement or duplicate text if handled narrowly.
- Differences between terminal emulators in scrollback and redraw timing could hide the defect in one environment and reproduce it in another.
- A redraw fix can regress already delivered behaviours such as selection and copying, scrolling, distinct region colours or the visible work state.
- The real-terminal resize verification is defined at the program level while the fix is on the client's side, so the change must satisfy the existing verification without altering it.

## Open Questions

- None.

## Assumptions

- The remaining resize defect lies in the client's on-screen handling when the terminal size changes; the background runtime's behaviour and outputs stay as delivered.
- The real-terminal resize verification already defined for the program is the acceptance path for this task and is not modified by the task.
- Every terminal size the terminal can provide is supported; no new minimum size, layout mode or user configuration is introduced.
- The visual design, region colours and input border style stay as delivered; only their correctness at new sizes is in scope.
- The real-terminal verification uses the terminal stack the project already declares and requires no new external service or access.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for clean input-frame redraw on terminal resize in Forgel Code.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages and restated them as observable behaviour only.
- 1.2.0 — titled every work package explicitly.


## Summary

Removed the hidden minimum terminal-size clamp and made the client read the size of the terminal it actually draws on. Previously a real window narrower than 20 columns or shorter than 6 rows was still laid out at 20x6, so frame rows wrapped and left stray border fragments and duplicated edges. The client now honors every real terminal size (down to 1x1, with the existing screen layout already handling narrow and short dimensions), and resize redraws a single complete input frame at the actual size.

Added real-pty regression tests in tests/test_resize_redraw.py verifying that Terminal reports narrow and short window sizes unchanged and that a session resized through a real pty keeps exactly one complete frame inside the screen at narrow, short and restored sizes while preserving typed input. Existing resize and redraw tests pass.

## Files Changed

- `forgel_code/terminal.py`
- `tests/test_resize_redraw.py`

## Commands

- `["git", "status", "--short"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_redraw_scope"]` → exit 0
- `["git", "log", "--oneline", "-12"]` → exit 0
- `["git", "log", "--oneline", "--", "forgel_code/screen.py"]` → exit 0
- `["git", "log", "--oneline", "-5", "--", "tests/test_resize_redraw.py"]` → exit 0
- `["git", "show", "--stat", "1aeaabc"]` → exit 0
- `["git", "show", "--stat", "19cad9c"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_in_flight_indicator", "tests.test_live_activity", "tests.test_regions", "tests.test_identity_block", "tests.test_input", "tests.test_work_as_it_moves"]` → exit 0
- `["git", "show", "19cad9c", "--", "forgel_code/screen.py"]` → exit 0
- `["python3", "-c", "import pyte; print(pyte.__version__)"]` → exit 1
- `["python3", "-c", "import pexpect; print(pexpect.__version__)"]` → exit 1
- `["which", "xterm"]` → exit 0
- `["which", "script"]` → exit 0
- `["which", "Xvfb"]` → exit 0
- `["ls", "/opt/X11/bin"]` → exit 0
- `["python3", "-c", "import ctypes.util; print(ctypes.util.find_library('vterm'), ctypes.util.find_library('X11'))"]` → exit 0
- `["python3", ".tmp_probe/drive.py"]` → exit 0
- `["python3", ".tmp_probe/drive.py"]` → exit 1
- `["python3", ".tmp_probe/drive.py"]` → exit 0
- `["python3", ".tmp_probe/drive.py"]` → exit 0
- `["python3", ".tmp_probe/drive.py"]` → exit 0
- `["python3", ".tmp_probe/drive.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_screen"]` → exit 0
- `["python3", ".tmp_probe/fuzz.py"]` → exit 0
- `["python3", ".tmp_probe/ptycheck.py"]` → exit 137
- `["python3", ".tmp_probe/ptycheck.py"]` → exit 0
- `["python3", ".tmp_probe/ptycheck.py"]` → exit 0
- `["python3", ".tmp_probe/ptycheck2.py"]` → exit 0
- `["python3", ".tmp_probe/ptycheck2.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_redraw_scope"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_redraw_scope"]` → exit 0
- `["find", ".tmp_probe", "-maxdepth", "2", "-type", "f"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_redraw_scope", "tests.test_identity_block", "tests.test_paste", "tests.test_interactive"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_resize_redraw", "tests.test_redraw_scope"]` → exit 0

## Final Test Output

```
..................................................
----------------------------------------------------------------------
Ran 50 tests in 0.097s

OK

```

## Actions

- bash: git status --short; git log --oneline -5 — inspect repository state and recent history
- bash: wc -l forgel_code/*.py tests/test_resize_redraw.py tests/test_redraw_scope.py tests/test_screen.py — size up relevant files
- run: ['git', 'status', '--short'] — inspect working tree state
- read_files: 3 file(s) — read screen rendering and resize tests
- read_file: forgel_code/screen.py — read remainder of screen painter
- run: ['python3', '-m', 'unittest', 'tests.test_resize_redraw', 'tests.test_redraw_scope'] — run existing resize tests to find failures
- read_files: 2 file(s) — inspect terminal resize handling and display simulator
- search_files: resize|SIGWINCH|size_override|paint\( @ forgel_code — find resize code paths in the client
- search_files: SIGWINCH|signal\.|get_terminal_size|terminal\.size|size\(\) @ forgel_code/interactive.py — find how the session reacts to terminal size changes
- search_files: resize|winch|SIGWINCH @ tests — find existing resize coverage across tests
- read_file: forgel_code/interactive.py — read session paint implementation
- read_file: forgel_code/interactive.py — read main loop resize handling
- run: ['git', 'log', '--oneline', '-12'] — see recent commit history to understand delivered state
- search_files: pty|SIGWINCH|TIOCSWINSZ|pexpect|xterm @ tests — see how real terminal is exercised in unit tests
- search_files: resize|frame|border|fragment @ tests/test_interactive.py — check interactive tests for resize expectations
- read_files: 2 file(s) — inspect pty-based real-terminal tests
- read_file: pyproject.toml — check declared dependencies and Python version
- run: ['git', 'log', '--oneline', '--', 'forgel_code/screen.py'] — see history of screen module changes
- run: ['git', 'log', '--oneline', '-5', '--', 'tests/test_resize_redraw.py'] — see when resize tests were added
- run: ['git', 'show', '--stat', '1aeaabc'] — inspect prior resize fix commit
- run: ['git', 'show', '--stat', '19cad9c'] — inspect second prior resize fix commit
- run: ['python3', '-m', 'unittest', 'tests.test_in_flight_indicator', 'tests.test_live_activity', 'tests.test_regions', 'tests.test_identity_block', 'tests.test_input', 'tests.test_work_as_it_moves'] — run resize-related tests across modules
- search_files: def read_keys|def read_reported_beside_input|def read_state_beside_input|def start_worker|threading.Thread|def _worker|paint_lock @ forgel_code/interactive.py — inspect input loop and worker paint paths
- run: ['git', 'show', '19cad9c', '--', 'forgel_code/screen.py'] — see prior resize fix details and possible remaining gaps
- run: ['python3', '-c', 'import pyte; print(pyte.__version__)'] — check whether a terminal emulator library is available for real-terminal resize tests
- run: ['python3', '-c', 'import pexpect; print(pexpect.__version__)'] — check pty automation library availability
- run: ['which', 'xterm'] — check whether xterm is installed for realistic terminal testing
- run: ['which', 'script'] — check terminal tooling availability
- run: ['which', 'Xvfb'] — check virtual X server availability for real terminal testing
- run: ["which", "xdotool"] — check window resize tool availability
- read_file: forgel_code/interactive.py — read state/reported readers and read_keys timing
- read_file: forgel_code/interactive.py — read worker thread lifecycle and paint use
- run: ['ls', '/opt/X11/bin'] — list available X11 utilities for real terminal inspection
- run: ['python3', '-c', "import ctypes.util; print(ctypes.util.find_library('vterm'), ctypes.util.find_library('X11'))"] — check for a terminal emulation library to probe real resize behavior
- write_file: .tmp_probe/probe.py — create a probe to observe real xterm cursor behavior on resize
- write_file: .tmp_probe/drive.py — drive xterm under Xvfb to run the resize probe
- run: ['python3', '.tmp_probe/drive.py'] — probe real xterm resize behavior
- write_file: .tmp_probe/probe.py — make probe hold after resize for screenshot
- write_file: .tmp_probe/drive.py — capture xterm screen after resize and report text bands
- run: ['python3', '.tmp_probe/drive.py'] — observe whether xterm reflows explicit rows on shrink
- read_file: .tmp_probe/drive.py — fix xwd header parsing
- edit_file: .tmp_probe/drive.py — correct xwd header field count
- run: ['python3', '.tmp_probe/drive.py'] — parse screenshot to see screen rows after shrink
- edit_file: .tmp_probe/drive.py — locate dark text pixels inside the xterm window
- run: ["python3", ".tmp_probe/drive.py"] — inspect screenshot text bands after shrink
- run: ['python3', '.tmp_probe/drive.py'] — inspect screenshot text bands after shrink
- edit_file: .tmp_probe/drive.py — detect dark text inside the light xterm window bounds
- run: ['python3', '.tmp_probe/drive.py'] — inspect reflow result bands
- write_file: .tmp_probe/probe.py — probe height and width changes in xterm
- write_file: .tmp_probe/drive.py — drive height and width resize probe and inspect final screen
- run: ['python3', '.tmp_probe/drive.py'] — observe xterm cursor and rows across height and width changes
- read_files: 1 file(s) — inspect real pty session test harness and resize modeling
- read_file: tests/test_release_audit_session.py — read existing resize usage in release audit session test
- read_file: tests/test_release_audit_session.py — find resize scenario assertions in the release audit session test
- search_files: max\(20|max\(6|size_override|FALLBACK_SIZE @ tests — check tests around terminal minimum size clamping
- run: ['python3', '-m', 'unittest', 'tests.test_interactive', 'tests.test_screen'] — run core screen/interactive tests to check baseline
- write_file: .tmp_probe/fuzz.py — fuzz resize scenarios against clean-screen invariants
- run: ['python3', '.tmp_probe/fuzz.py'] — run resize fuzz probe for clean-screen failures
- read_file: tests/stub_engine/install.sh — see how test stub engine is installed for a real client run
- read_file: tests/stub_engine.py — inspect stub engine entry point
- read_file: tests/test_paste.py — see environment for running real client on a pty
- read_file: tests/test_work_as_it_moves.py — read standalone engine script used by real terminal test
- search_files: def _write_engine @ tests/test_work_as_it_moves.py — see engine stub script for real terminal run
- read_file: tests/test_work_as_it_moves.py — read engine stub implementation used in pty test
- search_files: STUB_ENGINE\s*= @ tests/test_work_as_it_moves.py
- search_files: max\(20|max\(6|FALLBACK_SIZE|get_terminal_size @ . — find all terminal minimum-size clamping and related tests
- read_file: forgel_code/screen.py — re-examine ScreenPainter paint and resize sizing
- write_file: .tmp_probe/ptycheck.py — reproduce real pty resize behavior of the client at narrow and short sizes
- run: ['python3', '.tmp_probe/ptycheck.py'] — observe client screen after real pty resizes to narrow and short sizes
- search_files: Terminal\( @ tests — find tests that rely on Terminal.size fallback behavior
- search_files: resize|кадр|рамк|D-067|D-042 @ releases — look for recorded observations about remaining resize defects
- search_files: resize|border|frame @ README.md — read documented resize behavior
- read_file: README.md — read documented resize contract in README
- edit_file: .tmp_probe/ptycheck.py — avoid blocking pty close and flush probe output
- edit_file: .tmp_probe/ptycheck.py — flush probe output as it prints
- run: ['python3', '.tmp_probe/ptycheck.py'] — observe real pty client screen at resized narrow and short sizes
- edit_file: forgel_code/terminal.py — support every terminal size the window can take instead of clamping to a minimum
- run: ['python3', '.tmp_probe/ptycheck.py'] — verify clean frame after resizing to narrow and short sizes
- read_file: tests/test_identity_block.py — check session with no size override to see Terminal.size expectations
- read_file: tests/test_paste.py — check Terminal tests around size and stream behavior
- search_files: COLUMNS|LINES|get_terminal_size @ tests
- write_file: .tmp_probe/ptycheck2.py — stress real pty session with resizes and live work updates
- run: ['python3', '.tmp_probe/ptycheck2.py'] — stress real pty resizes with live updates and verify frame invariants
- edit_file: forgel_code/terminal.py — read the size of the terminal actually drawn on, without a minimum clamp
- run: ['python3', '.tmp_probe/ptycheck2.py'] — verify real terminal size changes still yield clean frames
- edit_file: tests/test_resize_redraw.py — import terminal tooling for real pty size tests
- edit_file: tests/test_resize_redraw.py — let the screen expose a real terminal descriptor for size checks
- edit_file: tests/test_resize_redraw.py — add regression tests for real terminal sizes below the old minimum
- run: ['python3', '-m', 'unittest', 'tests.test_resize_redraw', 'tests.test_redraw_scope'] — run resize regression tests including new real pty size tests
- edit_file: tests/test_resize_redraw.py — avoid shadowing the window assertion helper
- edit_file: tests/test_resize_redraw.py — use the renamed display attribute
- edit_file: tests/test_resize_redraw.py — use the renamed display attribute
- edit_file: tests/test_resize_redraw.py — use the renamed display attribute
- run: ['python3', '-m', 'unittest', 'tests.test_resize_redraw', 'tests.test_redraw_scope'] — run resize and redraw regression tests
- run: ['find', '.tmp_probe', '-maxdepth', '2', '-type', 'f'] — identify temporary probe files created during investigation
- delete_file: .tmp_probe/ptycheck2.py — remove temporary investigation script
- delete_file: .tmp_probe/result.txt — remove temporary probe output
- delete_file: .tmp_probe/shot_done — remove temporary probe marker
- delete_file: .tmp_probe/shot.xwd — remove temporary screenshot
- delete_file: .tmp_probe/probe.py — remove temporary xterm probe
- delete_file: .tmp_probe/fuzz.py — remove temporary fuzz probe
- delete_file: .tmp_probe/drive.py — remove temporary probe driver
- delete_file: .tmp_probe/ptycheck.py — remove temporary pty probe
- run: ['python3', '-m', 'unittest', 'tests.test_resize_redraw', 'tests.test_redraw_scope', 'tests.test_identity_block', 'tests.test_paste', 'tests.test_interactive'] — verify terminal size changes against related client tests
- read_file: forgel_code/terminal.py — verify terminal size implementation and docstring
