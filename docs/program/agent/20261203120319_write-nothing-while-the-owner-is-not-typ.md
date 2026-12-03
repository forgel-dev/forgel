# Agent Run: Write nothing while the owner is not typing

- Task: `20261203120319_write-nothing-while-the-owner-is-not-typ`
- Status: `done`
- Repository: `code`
- Steps: 75
- Finished: 2026-12-03T12:46:38+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The transient rows that may be redrawn are the last line of an answer still arriving plus the live region holding the state of the work and the input line; every other written row stays as it was written.
- A status or informational state may appear once per state change; repeating it while the state is unchanged is the defect.
- The client never enables pointer reporting, so selection, scrolling and copying remain the terminal's own and are only protected by not writing over written rows.
- The terminal runs in raw mode, so a line break written by the client must include a carriage return.
- A details entry asked for after a turn has ended is a completed entry of its own, not an answer that is still arriving.

## Test Removals

- tests/_probe.py: wrong -> The scratch probe was a temporary debug script left by a superseded task: it had no assertions, was not named or run as a test and was imported by nothing. Its scenarios are covered by tests/test_release_audit_session.py.

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 75
- Estimated input tokens (all calls): 12442335
- Provider input/output tokens: 15175223 / 59373
- Provider cache hit/miss tokens: 14985088 / 190135
- Estimated prompt at the end: 188084 tokens
- State: not needed

## Specification (`docs/program/specs/20261203120319_write-nothing-while-the-owner-is-not-typ.md`)

# Task Spec: Write nothing while the owner is not typing

## Document Information

| Field | Value |
|-------|-------|
| Feature | Write nothing while the owner is not typing |
| Project | — |
| Task | `20261203120319_write-nothing-while-the-owner-is-not-typ` |
| Plan | `20261203114106_the-owner-reports-that-the-released-forg` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-03T12:03:19+00:00 |
| Source | Plan `20261203114106_the-owner-reports-that-the-released-forg` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the released client, almost any terminal action — scrolling, selecting text, idling, resizing the window — makes the session state the status again and disturbs what is already displayed, because the client keeps restating the state of the work even when nothing has changed. The owner cannot keep a stable screen: earlier output is disturbed and the same status line repeats endlessly.

**Outcome:** Nothing new is added to the display while the owner is not typing and the state of the work has not changed. A status or informational message about the session is stated once, as part of what the session shows at that moment, and never shown again while the state it describes is unchanged. Scrolling, selecting, idling, waiting and resizing leave what is already on screen untouched, and progress during a running request is shown when the work reports it, with nothing added in between.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code: open it in a repository and work in it like in any well-behaved terminal application — instant typing, a stable screen, working terminal scrolling and selection, and every promised answer format actually usable. The owner judged the released client unusable in a real terminal and required the reported defects to be fixed rather than worked around, proven later in the release by an automated real-terminal run.

## User Experience

The owner runs the installed client in a terminal inside a repository. While nothing is happening the screen is completely still — nothing is redrawn and the status line is not shown again. Looking back through earlier output shows exactly what was produced, with no extra status lines appearing. Selecting text with the pointer changes nothing on screen. Resizing the window leaves a readable view. While a request runs, the owner sees progress as the work reports it and can read or select the content already on screen without anything appearing underneath.

## Roadmap

—

## Goals

- Nothing new is added to the display while the owner is not typing and the state of the work has not changed.
- A status or informational message about the session appears once per state and is never repeated while that state is unchanged.
- Scrolling, selecting, idling and resizing leave what is on screen unchanged, and earlier output stays exactly as it was produced.
- Progress during a running request is shown when the work reports it, with nothing added in between.

## Non-Goals

- Text selection retention and copying of the selected text into the clipboard — a separate step of this release.
- Typing latency and input echo responsiveness — a separate step of this release.
- Showing answer formats such as diffs, markdown tables and code blocks — a separate step of this release.
- The automated real-terminal run that drives the installed client — built and declared by a later step of this release, because a failing gating run may not precede the steps it measures.
- New product capabilities; the delivered Pareto feature set of the client stays as it is.
- The quality of the answers the engine produces and the engine's other user interfaces, which are not the subject of this work.
- A redesign of layout or visual appearance beyond what removing the repeated output requires.
- Repair of the installation or of any configuration outside the client's own behaviour.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The reported defects — the status message restated on almost any terminal action such as scrolling or selection — must be fixed, not worked around. | D-018, owner message 2026-12-02: «почти любое действие в терминале (прокрутка, выделение текста) приводит к повторному выводу статусного сообщения» |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios; the definitive proof of this release is that run, which a later step of the same release builds. | D-019, owner message 2026-12-02: «нужен полноценный e2e в реальном терминале (докер или что-то такое) покрывающий основные сценарии использования» |
| — | Verification on stand-ins or simulated input does not count; the real client's interaction must be exercised. | D-020, owner message 2026-12-02: «Скорее всего e2e тестирование не проводилось либо проводилось на каких-то заглушках» |
| — | Changing the engine is permitted in this release only when required to reach the agreed terminal experience, and each such change is justified. That permission is delivered by separate work of its own and is not exercised by this client step. | D-026, owner: «Да можешь менять движок в этом релизе если это требуется» |
| — | The client is a thin UI over the engine; the owner's model access, the sandbox, the checks, the review and the approval of a release stay where they are today. | D-002, owner 2026-11-16 18:31 |
| — | The release was replanned: already-started client work is carried into the new plan, work proceeds by the new order of steps, followed by verification, audit and publication of 0.5.0. | D-025, owner «Перепланируй релиз» (repeated) |

## Functional Requirements

- **FR-1**: While the owner is not typing and the state of the work has not changed, nothing new is added to the display and what is already shown stays as it is — no restated status or informational message — however long the quiet period lasts.
- **FR-2**: A status or informational message about the current session is stated once for the state it describes and is not shown again while that state stays unchanged.
- **FR-3**: When the state of the work changes, the new state appears once as part of what the session shows at that moment, and the owner can still learn the state of the work by reading the session.
- **FR-4**: While a request is running, the session shows progress only when the work reports new progress and adds nothing between reports, so the owner can read and select what is already on screen while the work continues.
- **FR-5**: Looking back at earlier output shows that earlier content exactly as it was produced, without additional status lines, duplication, reordering or interleaved repeated lines.
- **FR-6**: Selecting text with the pointer changes nothing on the screen and adds nothing to the display.
- **FR-7**: Idling and resizing the window produce no repeated output, no restated status line and no corrupted or unreadable view.
- **FR-8**: Pressing a key adds only what that key itself produces; the display is not rewritten and the status line is not stated again because of a keystroke, and the view stays where the owner is reading.
- **FR-9**: A terminal action — scrolling, selecting, waiting or resizing — performed while a request is running adds no repeated status line and no duplicated content.

## User Stories

- As the owner working in a terminal, I want nothing added to the display while I am idle or interacting with the terminal, so that the screen stays where I put it and the status line is not restated at every scroll or selection.
- As the owner, I want each state of the work stated once, so that I can still see what is happening without it being shown again and again.
- As the owner, I want looking back through the session to show earlier output exactly as it was produced, so that I can read what happened without duplicated or interleaved lines.
- As the owner waiting on a running request, I want progress to appear as it is reported and nothing in between, so that I can read and select what is already on screen while the work continues.

## Acceptance Criteria

- **AC-1**: In a live interactive session of the client, once the state of the work has settled and no input occurs, a long quiet period adds nothing new to the display — judged by the repository test gate.
- **AC-2**: Each state of the work is stated exactly once, and a state that does not change is never stated a second time — judged by the repository test gate.
- **AC-3**: When the work moves to a new state the new state appears once, and the owner can still learn the state of the work from what the session shows — judged by review.
- **AC-4**: While a request is running, nothing new is added between progress reports, while the reported progress still reaches the owner — judged by the repository test gate.
- **AC-5**: Looking back through the session output adds no status or informational lines and shows earlier content exactly as it was produced — judged by the repository test gate.
- **AC-6**: Selecting text with the pointer changes nothing on screen and adds nothing to the display — judged by the repository test gate.
- **AC-7**: Idling and resizing produce no repeated output and no corrupted or unreadable view — judged by the repository test gate.
- **AC-8**: Typing adds only the typed content, does not restate the status line and does not rewrite the display, and leaves the view where the owner is reading — judged by review.
- **AC-9**: Scrolling, selecting, waiting or resizing while a request is running adds no repeated output and no duplicated lines — judged by the repository test gate.

## Work Packages

### 1. Quiet while idle, with each state of the work stated once
- While the owner is not typing and the state of the work has not changed, nothing new is added to the display and what is already shown stays as it is — no restated status or informational message — however long the quiet period lasts.
- A status or informational message about the current session is stated once for the state it describes and is not shown again while that state stays unchanged.
- When the state of the work changes, the new state appears once as part of what the session shows at that moment, and the owner can still learn the state of the work by reading the session.
- In a live interactive session of the client, once the state of the work has settled and no input occurs, a long quiet period adds nothing new to the display — judged by the repository test gate.
- Each state of the work is stated exactly once, and a state that does not change is never stated a second time — judged by the repository test gate.
- When the work moves to a new state the new state appears once, and the owner can still learn the state of the work from what the session shows — judged by review.

### 2. Progress during a running request with nothing added in between
- While a request is running, the session shows progress only when the work reports new progress and adds nothing between reports, so the owner can read and select what is already on screen while the work continues.
- While a request is running, nothing new is added between progress reports, while the reported progress still reaches the owner — judged by the repository test gate.

### 3. Looking back, pointer selection and window resizing leave the screen and earlier output untouched
- Looking back at earlier output shows that earlier content exactly as it was produced, without additional status lines, duplication, reordering or interleaved repeated lines.
- Selecting text with the pointer changes nothing on the screen and adds nothing to the display.
- Idling and resizing the window produce no repeated output, no restated status line and no corrupted or unreadable view.
- Looking back through the session output adds no status or informational lines and shows earlier content exactly as it was produced — judged by the repository test gate.
- Selecting text with the pointer changes nothing on screen and adds nothing to the display — judged by the repository test gate.
- Idling and resizing produce no repeated output and no corrupted or unreadable view — judged by the repository test gate.

### 4. Typing and terminal actions while a request runs never rewrite or repeat
- Pressing a key adds only what that key itself produces; the display is not rewritten and the status line is not stated again because of a keystroke, and the view stays where the owner is reading.
- A terminal action — scrolling, selecting, waiting or resizing — performed while a request is running adds no repeated status line and no duplicated content.
- Typing adds only the typed content, does not restate the status line and does not rewrite the display, and leaves the view where the owner is reading — judged by review.
- Scrolling, selecting, waiting or resizing while a request is running adds no repeated output and no duplicated lines — judged by the repository test gate.

## Scope Boundaries

- What is added to the display while the owner is idle and while the owner performs terminal actions: scrolling, selecting text with the pointer, resizing the window, waiting on a running request.
- How often the state of the work and the progress of a request are stated: once per state, never repeated for an unchanged state.
- Preservation of what was already produced: earlier content stays readable and unchanged when looked back at.
- Keeping the state information available to the owner while removing its repetition.
- Text selection retention and copying of the selected text into the clipboard — a separate step of this release.
- Typing latency and input echo responsiveness — a separate step of this release.
- Showing answer formats such as diffs, markdown tables and code blocks — a separate step of this release.
- The automated real-terminal run that drives the installed client — built and declared by a later step of this release, because a failing gating run may not precede the steps it measures.
- New product capabilities; the delivered Pareto feature set of the client stays as it is.
- The quality of the answers the engine produces and the engine's other user interfaces, which are not the subject of this work.
- A redesign of layout or visual appearance beyond what removing the repeated output requires.
- Repair of the installation or of any configuration outside the client's own behaviour.

## Risks

- If progress reached the owner only through the periodic restating, ending it would remove progress entirely; the fix must show progress from the work's own reports, and a silent screen is never accepted. If only a change in the engine could supply that progress, the gap must be reported and that change scheduled as its own work — it cannot be delivered inside this step.
- The defect may lie deep in how the session displays its content rather than in a local repetition, making the repair larger than this step assumes and overlapping with the two following steps of the same release.
- A behaviour that passes the repository checks can still misbehave in a particular terminal application; because the release's real-terminal run is built afterwards, a regression could pass this step and surface only later.
- Ending the repeated output invites weakening or deleting existing checks so the new behaviour looks green; that is forbidden and would be a review finding.
- Terminal applications differ in how they scroll back and report pointer selection, so a behaviour validated in one may not hold in another.
- The owner's standing permission to change the engine in this release cannot be exercised inside this client step; if such a change is genuinely required for the agreed experience, it must be planned as separate work, otherwise the behaviour it was meant to supply stays missing and this step's outcome is narrower than the owner expects.
- Work already in flight on the same part of the session from the superseded plan is carried into this release; conflicting changes could cause rework or a lost behaviour.

## Open Questions

- None.

## Assumptions

- The repeated status output comes from the client restating the state of the work even when nothing has changed; the requirement asks for a session that adds something only when something actually changed.
- Progress arrives from the work's own reports as the request proceeds, so ending the periodic restating while the owner is idle removes no promised capability. If that proves unavailable, the gap is reported honestly rather than papered over, and closing it would be separate work; a silent screen is never accepted here.
- An unchanged state means no new progress, no new answer content and no transition of a task or of a release.
- A message may appear once per state change; showing the same message again for an unchanged state is the defect.
- This step is judged by the repository test gate and by review; the definitive proof on a freshly installed client arrives with the real-terminal run that a later step of the same release builds and declares.
- The quiet period observed is long enough that a repeated statement would have been visible.
- The following steps of this release (selection retention, typing latency, answer formats) change the same part of the session and are expected to build on this behaviour rather than undo it.
- The owner observes this behaviour in ordinary terminal applications, so looking back and pointer selection follow the terminal's own standard behaviour rather than being reimplemented by the client in this step.

## Related Documents

- docs/engine-contract.md
- releases/0.4.0/plan.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification: nothing is added unless something changed; the state of the work and progress are stated once; terminal actions and idle periods leave the screen untouched.
- 1.1.0 — grouped requirements and acceptance into work packages of at most four acceptance criteria; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package now carries its title; remaining implementation wording replaced with observable display behaviour.
- 1.3.0 — removed the engine-change allowance from the constraints: this step changes only the client, makes no change to the engine or to what it returns, and any engine change required for the experience is separate work of its own. The outcome, requirements and acceptance are unchanged.
- 1.4.0 — work packages recorded explicitly, each covering at most four acceptance criteria with every requirement and acceptance index appearing once; remaining implementation wording removed from non-goals, constraints, risks, assumptions and decisions.


## Summary

Completed the carried-over implementation of "Write nothing while the owner is not typing" and repaired the defects that kept the repository gate red.

Product behaviour now:
- The terminal is drawn as an append-only journal plus a transient bottom area (the line of the answer still arriving, the state of the work and the input line). Everything above is written once, so the terminal's own scrollback, pointer selection and copying are never disturbed.
- Nothing is written when nothing changed: the state region is stated once per distinct state, a refresh that finds the same state draws nothing, and idling, scrolling, selecting and pointer release produce no client output. Screen/page keys are not acted on.
- A keystroke redraws only the rows that changed (the input rows), so typing never restates the status line, never rewrites the dialog and leaves the view where the owner is reading.
- The state is read beside the input in its own thread and serialized against requests, so typing is never delayed by an engine round trip.
- The terminal is no longer taken to an alternate screen or cleared; the conversation stays on the terminal after the session ends.

Repairs made to the carried-over work in this attempt:
- Answer text in the terminal journal is rendered through the session's presentation instead of raw text/key material, so markup answers appear as the session holds them.
- A growing answer line that rewraps is now drawn once in place instead of being left behind as a duplicated earlier line; the last line is held out of the journal for the surface that can redraw it.
- Journal line breaks are written as carriage-return + line-feed, which a raw-mode terminal requires.
- Asking for the whole shortened content (details) after a turn ended no longer creates an answer block that is left "still arriving" and halts all later drawing.
- Removed the scratch debug probe `tests/_probe.py` left by a superseded task; nothing referenced it.

Tests: added coverage for a growing answer line drawn once, answer text drawn as the session holds it, a resize leaving the journal untouched, a keystroke not restating the state row, a settled screen not written again across repeated idle refreshes, a running request adding only reported progress, and the conversation continuing after the whole diff is asked for. Existing tests were extended to the new append-only behaviour, not weakened. Full gate: `python3 -m unittest discover -s tests` → 619 tests, OK.

## Files Changed

- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `forgel_code/terminal.py`
- `tests/display.py`
- `tests/test_actions.py`
- `tests/test_conversation.py`
- `tests/test_markup.py`
- `tests/test_prompt_echo.py`
- `tests/test_proposal.py`
- `tests/test_release_audit_session.py`
- `tests/test_screen.py`
- `tests/test_session_stream.py`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_actions", "tests.test_markup", "tests.test_proposal", "tests.test_session_stream", "tests.test_idle_refresh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_screen"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_prompt_echo"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_prompt_echo", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_prompt_echo", "tests.test_release_audit_session", "tests.test_actions", "tests.test_conversation"]` → exit 0
- `["python3", "-m", "compileall", "-q", "forgel_code", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_proposal"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
...........................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 619 tests in 425.255s

OK

```

## Actions

- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Establish the current state of the carried-over work against the repository test gate.
- read_file: tests/test_release_audit_session.py — Understand the failing scenario and how the screen is read.
- read_file: tests/display.py — Read the terminal display model used to read the session screen.
- read_file: forgel_code/screen.py — Read the journal painter that writes answer content to the terminal.
- read_file: forgel_code/screen.py — Read the line rendering helpers used for answer text.
- search_files: def reply_lines|def plain_lines|style @ forgel_code/screen.py — Find where answer text is rendered with markup style.
- read_file: forgel_code/screen.py — Read text rendering, width measurement and style handling.
- read_file: forgel_code/screen.py — Read the current Composition state before editing.
- read_file: forgel_code/screen.py — Read details_item and related methods in the current file.
- search_files: Composition\(|markup\.MARKUP|markup\.COLOUR|markup\.RAW @ forgel_code — Check which composition style each surface uses.
- search_files: ScreenPainter|LogPainter\( @ tests — Find tests constructing the painters.
- search_files: refresh_wanted|refresh_stop|idle_refresh|show_state|last_state @ forgel_code/interactive.py — Check the refresh loop wiring and state dedupe.
- read_file: forgel_code/interactive.py — Read the state reading and refresh loop implementation.
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py — Render answer text with the session's presentation and hold the growing line out of the journal.
- read_file: forgel_code/screen.py — Read the current ScreenPainter before replacing its drawing.
- edit_file: forgel_code/screen.py — Redraw the growing line and the live region from their own rows, never re-emitting earlier text.
- edit_file: forgel_code/screen.py — Drop the escape that is no longer written.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_actions', 'tests.test_markup', 'tests.test_proposal', 'tests.test_session_stream', 'tests.test_idle_refresh'] — Check the screen model changes against the focused unit tests.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Verify the previously failing live-terminal proof on the repaired screen drawing.
- edit_file: forgel_code/screen.py — Keep every written line starting at the first column on a raw terminal.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Re-check the real-terminal proof after normalising line breaks.
- read_file: tests/test_screen.py — Read test helpers for the screen painter tests.
- read_file: tests/test_screen.py — Read the existing ScreenPainterTest class.
- read_file: tests/test_screen.py — Read the remaining journal painter tests before adding new ones.
- edit_file: tests/test_screen.py — Import the display model so a growing answer can be read as the terminal would show it.
- edit_file: tests/test_screen.py — Guard that a rewrapping answer line stays one line and that answers are drawn as the session holds them.
- run: ['python3', '-m', 'unittest', 'tests.test_screen'] — Run the new and existing screen tests.
- edit_file: tests/test_screen.py — Assert a fragment that does not straddle the wrap boundary.
- run: ['python3', '-m', 'unittest', 'tests.test_screen'] — Confirm the screen tests pass.
- read_file: forgel_code/terminal.py — Check terminal mode handling for pointer capture and output translation.
- read_file: forgel_code/terminal.py — Check raw mode flags for output processing.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the full repository test gate on the repaired change.
- read_file: forgel_code/interactive.py — Read the session run loop for idle, resize and shutdown behavior.
- search_files: def keep|import time|time\. @ forgel_code/interactive.py — Confirm the details call target and whether the time import is still used.
- read_file: tests/test_idle_refresh.py — Read the idle-refresh coverage carried over for this task.
- read_file: forgel_code/screen.py — Review the edited journal painter.
- read_file: forgel_code/screen.py — Review the edited screen painter.
- search_files: \.scroll\b|scroll_by|to_live|terminal\.paint|ENTER_SCREEN|LEAVE_SCREEN|HIDE_CURSOR|CLEAR\b @ . — Find any leftover references to the removed full-screen drawing.
- search_files: frame\(|conversation\( @ forgel_code — Check where the composition frame is still used.
- search_files: idle|sleep\(|status line|repeated|stable\( @ tests/test_release_audit_session.py — Check existing live-terminal coverage for idle quietness and repetition.
- search_files: def isatty|isatty\( @ tests — Find a terminal stand-in already used by the tests.
- read_file: tests/test_prompt_echo.py — Read the existing terminal stand-in used for interactive input tests.
- read_file: tests/test_markup.py — Read the markup test's terminal stand-in.
- read_file: tests/test_prompt_echo.py — See how the fake terminal session is exercised so a quietness test fits.
- search_files: resize|TIOCSWINSZ|winsize|set_size @ tests — Check existing coverage of window resizing in the terminal.
- edit_file: tests/test_prompt_echo.py — Prove at the terminal surface that an unchanged state and a silent request add nothing.
- edit_file: tests/test_screen.py — Guard that a resize leaves the journal alone while the live part is laid out for the new width.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_prompt_echo'] — Run the new terminal-surface and painter tests.
- search_files: _probe @ tests — Confirm the carried-over probe helper is used by the tests.
- read_file: tests/_probe.py — Check the probe helper's role in the terminal proof.
- delete_file: tests/_probe.py — Remove the scratch debug probe left by a superseded task; nothing references it.
- search_files: re\.|^import re @ tests/test_release_audit_session.py — Check the proof test for an import left unused by the carry-over.
- read_file: tests/test_release_audit_session.py — Read the import block before removing an unused import.
- edit_file: tests/test_release_audit_session.py — Drop the import the carry-over left unused.
- search_files: \bItem\b|\bComposition\b|\bLogPainter\b|\bScreenPainter\b @ forgel_code/interactive.py — Check that every import from the screen module is used.
- search_files: def refresh|self\.refresh\( @ forgel_code/interactive.py — Check the refresh method is still used after removing the idle tick.
- edit_file: forgel_code/screen.py — Draw only the rows that changed, so typing never rewrites the state rows.
- edit_file: tests/test_screen.py — Assert a keystroke does not restate the state row.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_prompt_echo', 'tests.test_release_audit_session'] — Check partial live-region drawing on the model and the real-terminal proof.
- edit_file: forgel_code/screen.py — Do not move the cursor above the session's first drawing.
- edit_file: forgel_code/screen.py — Start the session's first drawing at the first column.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_prompt_echo', 'tests.test_release_audit_session', 'tests.test_actions', 'tests.test_conversation'] — Re-check the drawing against focused and live-terminal tests.
- read_file: forgel_code/screen.py — Read the module docstring to keep it true to the drawing.
- edit_file: forgel_code/screen.py — Keep the module description true to what is redrawn in place.
- edit_file: forgel_code/screen.py — Placeholder to locate the class docstring next.
- read_file: forgel_code/screen.py — Inspect the class header after the accidental no-op edit.
- edit_file: forgel_code/screen.py — Repair the joined line and state the transient parts accurately.
- run: ['python3', '-m', 'compileall', '-q', 'forgel_code', 'tests'] — Confirm the edited modules still compile.
- read_file: forgel_code/screen.py — Verify the repaired class header and docstring read correctly.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the full repository test gate on the finished change.
- read_file: forgel_code/interactive.py — Check what keep does when the whole diff is written.
- read_file: forgel_code/interactive.py — Review the dispatch and details paths in their final form.
- search_files: item\.kind|kind == @ forgel_code — Find every place that branches on an item kind to check DETAIL is handled.
- read_file: forgel_code/interactive.py — Check how a details entry is read back into the conversation context.
- read_file: forgel_code/interactive.py — See how a notice or proposal is added when no answer is live.
- read_file: forgel_code/interactive.py — Read the proposal item creation path.
- read_file: forgel_code/interactive.py — Check the proposal block state after it is added.
- read_file: tests/test_proposal.py — Read the live proposal test helpers to add a post-decision details case.
- read_file: tests/test_proposal.py — Read the stream test harness to write the post-decision details case correctly.
- edit_file: tests/test_proposal.py — Locate the decision tests to add a continuation case.
- read_file: tests/test_proposal.py — Verify the line join did not corrupt the test file.
- edit_file: tests/test_proposal.py — Repair the joined line and add the continuation-after-details test.
- run: ['python3', '-m', 'unittest', 'tests.test_proposal.LiveProposalTest.test_the_conversation_continues_after_the_whole_diff_is_asked_for'] — Confirm the new case exposes whether a details entry stalls the journal.
- edit_file: forgel_code/interactive.py — Do not leave a completed details entry as an answer still arriving.
- run: ['python3', '-m', 'unittest', 'tests.test_proposal'] — Verify the details entry no longer stalls the conversation.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Final run of the repository test gate.
- read_file: forgel_code/screen.py — Final read of the screen painter's drawing logic.
- read_file: tests/test_proposal.py — Confirm the repaired test file reads cleanly.
- read_file: forgel_code/screen.py — Confirm the caret positioning and state tracking at the end of the drawing.
