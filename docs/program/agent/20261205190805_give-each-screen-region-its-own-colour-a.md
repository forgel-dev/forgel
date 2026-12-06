# Agent Run: Give each screen region its own colour and border the input window

- Task: `20261205190805_give-each-screen-region-its-own-colour-a`
- Status: `done`
- Repository: `code`
- Steps: 137
- Finished: 2026-12-06T05:46:20+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The four areas the screen lays out are the current project (the project statement in the state area), the task list (the compact working-state section), the current work (the release and session state beside the project) and the input window; this colours and frames them without moving or restyling their content.
- The project statement is now drawn in the journal even when no project is selected, because otherwise the project area would be missing from the screen the client opens with and its colour could not be seen there.
- The palette and the frame characters are chosen by the implementation: ANSI cyan/green/magenta/yellow for the four areas and box-drawing characters for the frame, so the areas stay legible on both dark and light backgrounds and the frame needs no colour.
- The input window spends four cells of each row on its border and padding and one extra row above and below, so on a very small display fewer rows of a long message are shown at once than before; the frame is never cut and no typed text is drawn outside it.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 137
- Estimated input tokens (all calls): 15415003
- Provider input/output tokens: 22265658 / 93427
- Provider cache hit/miss tokens: 22131328 / 134330
- Estimated prompt at the end: 150091 tokens
- State: not needed

## Specification (`docs/program/specs/20261205190805_give-each-screen-region-its-own-colour-a.md`)

# Task Spec: Give each screen region its own colour and border the input window

## Document Information

| Field | Value |
|-------|-------|
| Feature | Give each screen region its own colour and border the input window |
| Project | — |
| Task | `20261205190805_give-each-screen-region-its-own-colour-a` |
| Plan | `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-05T19:08:05+00:00 |
| Source | Plan `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code interactive screen currently renders its areas — the current project, the task list, the current work area and the input window — as one undifferentiated stream of text, so the owner cannot tell at a glance where they are or where typing lands, and the input window is not visually enclosed. The screen must gain per-region colour and a bordered input window without reintroducing the terminal defects the owner already reported: a status message reprinted on scrolling or selection, a selection that disappears, and delayed echo of typed characters.

**Outcome:** In an interactive session each of the four screen regions is drawn in its own colour, distinct from the other three, and the input window is enclosed by a visible border; the distinction survives redraws, work updates and terminal resizing; on a terminal without colour support the regions are still separable and readable with no raw colour text printed; and typing, scrolling, selecting, copying, resizing, diffs and markdown answers behave exactly as before.

## Product Intent

Forgel Code should behave like a polished terminal application rather than a console that dumps engine output: the owner should be able to tell the screen regions apart at a glance instead of reading one undifferentiated stream of text, and should always know where they are typing. The client already behaves like Claude Code and must keep that behaviour — nothing added for this feature may disturb typing, scrolling, selecting or copying.

## User Experience

The owner runs the client in a real terminal. The current project block, the task list block, the current work area and the input window are immediately distinguishable by colour, and the input window sits inside a visible frame, so the owner never has to guess where typing lands. Answers, diffs and markdown, the status line and the compact work-state section look as they did before; scrolling, selecting and copying work as in any normal terminal application. On a terminal that does not support colour, the regions are still clearly separated and nothing looks broken.

## Roadmap

—

## Goals

- Make the current project, the task list, the current work area and the input window immediately distinguishable by colour in the interactive session.
- Enclose the input window in a visible border so the owner always knows where typing lands.
- Keep the screen readable and separable on terminals without colour support.
- Preserve immediate keystroke echo, stable selection and copying, and correct diff and markdown rendering with the new styling in place.

## Non-Goals

- Changing how the engine records, orders or counts tasks and projects
- Redesigning the dialog, answers, diffs or markdown rendering beyond applying region colour and the input border
- Adding a theme, palette configuration or colour-selection command
- Changing the scripted or non-interactive output of the client
- Adding new commands or changing existing commands
- Replacing the terminal's own scrollback, selection or clipboard with an in-application mechanism
- Re-laying out the screen regions' positions or contents; only their visual distinction changes

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The screen's regions — current project, task list, input window and current work — are made visibly distinct with different colours, and the input window has a border. | docs/program/decisions.md D-031 and D-035 (owner's message 'Замечания по Forgel Code', item 3) |
| — | The current Forgel Code client was unusable in a real terminal (status message reprinted on scrolling or selection, selection disappearing so text could not be copied, delayed typing) and those defects must be fixed rather than worked around. | docs/program/decisions.md D-018 (owner message 2026-12-02) |
| — | Verification must be a full end-to-end run in a real terminal covering typing, commands, scrolling, selection and copying, and the different answer formats such as diffs and markdown. | docs/program/decisions.md D-019 (owner message 2026-12-02) |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | docs/program/decisions.md D-020 |
| — | The client is a thin user interface over the engine's parameterized commands and does not call the model, read project files or run checks itself. | docs/program/decisions.md D-002 |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | docs/program/decisions.md D-033 (owner's message 'Замечания по Forgel Code', item 1) |

## Functional Requirements

- **FR-1**: When the interactive screen is drawn, the current project region, the task list region, the current work area and the input window each carry a colour that differs from the colour of the other three, all visible on the same screen.
- **FR-2**: The four distinct region colours are present on the startup screen and on every later drawing of the interactive screen, including after new current work arrives and after the terminal is resized; no region silently reverts to the undifferentiated default while the others stay coloured.
- **FR-3**: Every region keeps its own colour in every state it can show, including the plain statement that no project is selected and an empty task list, rather than falling back to the default text colour.
- **FR-4**: Whenever the interactive input window is shown, it is enclosed on all drawn sides by a visible border surrounding the editable area.
- **FR-5**: The border adapts to input that spans several lines and to terminal resizing: it never truncates, overlaps or hides typed text, and typed text never spills outside the frame.
- **FR-6**: When colour is unsupported or disabled, the four regions are still tellable apart by non-colour means such as frames, separators or labels, the layout stays readable, and no raw colour markings appear as printed characters.
- **FR-7**: With region colours and the input border present, typed characters still appear in the input window as they are typed, without waiting for the engine or for a redraw.
- **FR-8**: With region colours and the input border present, scrolling, mouse selection, copying and window resizing neither reprint the status message again nor clear a mouse selection, including over coloured regions and the bordered input window.
- **FR-9**: Answers containing a diff or formatted markdown are still drawn completely and correctly with region colours and the input border in place; region colour never alters, truncates or drops answer content.
- **FR-10**: Scripted and redirected output is unchanged: it stays plain, with no region colour and no input border added.

## User Stories

- As the owner working in a real terminal, I want the current project, the task list, the current work area and the input window to look different from each other so that I can find my place on the screen at a glance.
- As the owner typing a long request, I want the input window to sit inside a visible frame so that I always know where my keystrokes land.
- As the owner on a terminal without colour, I want the regions to remain clearly separated and the screen readable so that nothing looks broken.
- As the owner who already suffered a reprinting status line and disappearing selections, I want the new look to leave typing, scrolling, selecting and copying untouched.

## Acceptance Criteria

- **AC-1**: In the drawn interactive screen, the current project region, the task list region, the current work area and the input window each have a colour different from the other three, on the same screen.
- **AC-2**: The four region colours are still present after work moves on (a new current task, a newly completed task, a change of selected project) and after a terminal resize, with no region falling back to the default text colour.
- **AC-3**: Every region keeps its colour in the empty states: the plain statement that no project is selected and an empty task list are drawn in their region's colour.
- **AC-4**: In a real interactive terminal session of the client, the current project, the task list, the current work area and the input window are told apart by colour alone.
- **AC-5**: Whenever the input window is drawn it is enclosed by a visible border around the editable area, including when nothing has been typed yet.
- **AC-6**: With input spanning several lines and after a terminal resize, the border still fully encloses the typed text, no text is hidden or truncated, and no text is drawn outside the frame.
- **AC-7**: In a real interactive terminal session, the input window is visibly framed and the frame surrounds the text being typed.
- **AC-8**: With colour unavailable or disabled, the current project, the task list, the current work area and the input window remain tellable apart, the layout reads normally, and no raw colour markings are visible as printed characters.
- **AC-9**: With region colours and the input border present, typed characters appear in the input window as they are typed, with no visible delay.
- **AC-10**: With region colours and the input border present, scrolling, mouse selection, copying and window resizing produce no repeated status output and no lost selection, including over coloured regions and the bordered input window.
- **AC-11**: A diff answer and a markdown-formatted answer are still drawn completely and correctly with region colours and the input border in place.
- **AC-12**: Scripted and redirected output remains plain and unchanged, with no region colour and no input border added.

## Work Packages

### 1. Region colours
- When the interactive screen is drawn, the current project region, the task list region, the current work area and the input window each carry a colour that differs from the colour of the other three, all visible on the same screen.
- The four distinct region colours are present on the startup screen and on every later drawing of the interactive screen, including after new current work arrives and after the terminal is resized; no region silently reverts to the undifferentiated default while the others stay coloured.
- Every region keeps its own colour in every state it can show, including the plain statement that no project is selected and an empty task list, rather than falling back to the default text colour.
- In the drawn interactive screen, the current project region, the task list region, the current work area and the input window each have a colour different from the other three, on the same screen.
- The four region colours are still present after work moves on (a new current task, a newly completed task, a change of selected project) and after a terminal resize, with no region falling back to the default text colour.
- Every region keeps its colour in the empty states: the plain statement that no project is selected and an empty task list are drawn in their region's colour.
- In a real interactive terminal session of the client, the current project, the task list, the current work area and the input window are told apart by colour alone.

### 2. Bordered input window
- Whenever the interactive input window is shown, it is enclosed on all drawn sides by a visible border surrounding the editable area.
- The border adapts to input that spans several lines and to terminal resizing: it never truncates, overlaps or hides typed text, and typed text never spills outside the frame.
- Whenever the input window is drawn it is enclosed by a visible border around the editable area, including when nothing has been typed yet.
- With input spanning several lines and after a terminal resize, the border still fully encloses the typed text, no text is hidden or truncated, and no text is drawn outside the frame.
- In a real interactive terminal session, the input window is visibly framed and the frame surrounds the text being typed.

### 3. Readable without colour
- When colour is unsupported or disabled, the four regions are still tellable apart by non-colour means such as frames, separators or labels, the layout stays readable, and no raw colour markings appear as printed characters.
- With colour unavailable or disabled, the current project, the task list, the current work area and the input window remain tellable apart, the layout reads normally, and no raw colour markings are visible as printed characters.

### 4. Terminal behaviour preserved
- With region colours and the input border present, typed characters still appear in the input window as they are typed, without waiting for the engine or for a redraw.
- With region colours and the input border present, scrolling, mouse selection, copying and window resizing neither reprint the status message again nor clear a mouse selection, including over coloured regions and the bordered input window.
- Answers containing a diff or formatted markdown are still drawn completely and correctly with region colours and the input border in place; region colour never alters, truncates or drops answer content.
- Scripted and redirected output is unchanged: it stays plain, with no region colour and no input border added.
- With region colours and the input border present, typed characters appear in the input window as they are typed, with no visible delay.
- With region colours and the input border present, scrolling, mouse selection, copying and window resizing produce no repeated status output and no lost selection, including over coloured regions and the bordered input window.
- A diff answer and a markdown-formatted answer are still drawn completely and correctly with region colours and the input border in place.
- Scripted and redirected output remains plain and unchanged, with no region colour and no input border added.

## Scope Boundaries

- Per-region colour for the current project, the task list, the current work area and the input window in the interactive session
- A visible border enclosing the input window
- Graceful, readable rendering when colour is unsupported or disabled
- Preserving the existing terminal behaviour of the interactive client while the new styling is present
- Changing how the engine records, orders or counts tasks and projects
- Redesigning the dialog, answers, diffs or markdown rendering beyond applying region colour and the input border
- Adding a theme, palette configuration or colour-selection command
- Changing the scripted or non-interactive output of the client
- Adding new commands or changing existing commands
- Replacing the terminal's own scrollback, selection or clipboard with an in-application mechanism
- Re-laying out the screen regions' positions or contents; only their visual distinction changes

## Risks

- Redrawing coloured regions in place can reintroduce the repeated status printing and the disappearing selection the owner already reported.
- Colours can be illegible on some terminal backgrounds, defeating the purpose of making the regions clearer.
- A terminal without colour support can end up less separable than the plain screen unless the fallback separators are actually present.
- The input frame can consume columns or rows on narrow terminals and squeeze answers or typed text.
- The real-terminal experience is proven separately from the client's own drawing; if that proof is skipped or stands in with simulated input, the feature is not proven.
- Colouring the current work area can conflict with the compact work-state section's own layout and make the two look like one region.

## Open Questions

- None.

## Assumptions

- The four regions exist as the current screen already lays them out; this task colours and frames them and does not move or restyle their content.
- The palette, the frame characters and the separators are left to implementation, provided the regions are immediately distinguishable and remain readable when colour is absent.
- Region colour applies to the whole region, including its heading or label and any placeholder or empty-state text such as the no-project statement.
- Colour is applied on every interactive drawing, not only on the first screen, and the existing discipline of drawing finished content once remains in force.
- When colour is unsupported or switched off, the client falls back to frames, separators or labels instead of dropping the distinction.
- No new user-facing setting or command is introduced for colours; the styling is inherent to the interactive screen.
- The result is judged from the interactive screen itself; the terminal's own scrollback, selection and clipboard remain the terminal's own.

## Related Documents

- docs/engine-contract.md
- releases/0.5.0/plan.md

## Revision History

- 1.0.0 — initial specification: per-region colour, bordered input window, no-colour fallback, and preservation of existing terminal behaviour.
- 1.1.0 — regrouped requirements and acceptance into four bounded work packages with integer indices and removed process and tooling detail from the specification.
- 1.2.0 — gave every work package its own title so each package is addressable.


## Summary

The interactive screen now draws each of its four areas in a colour of its own and encloses the input window in a visible frame.

**What changed**

- `forgel_code/screen.py`:
  - Four named regions with one colour code each — current project (cyan), task list (green), current work (magenta), input window (yellow) — plus `region_styled()`, which carries a row in its region's colour and takes no cells of its own. A surface that shows no colour draws the same rows unstyled.
  - `Composition` now keeps the project statement apart from the current-work state (`set_work(lines, project=...)`), and `work_lines()`, `state_title()`, `state_lines()` and `section_lines()` draw each part in its region's colour; the journal writer (`LogPainter`) writes the state area through them. Empty states (no project selected, an empty task list) are drawn in their region's colour too.
  - `input_lines()` now returns a framed input window: a border above, one row per row of the message with side borders on every row and a border below. The editable area is `width - 4` cells wide, padded so no row exceeds the display width, and the caret is placed inside the frame. The window spends a bounded number of rows and shows the rows nearest the caret.
  - The fitting that used to cut the live region from the top (`fit_region`) is gone: the input window is now always drawn whole, and the state/section above it keep whatever rows the display has left, so the frame is never cut in half (`live_lines`, `frame`, `ScreenPainter.paint`).
- `forgel_code/interactive.py`: the session's journal always states the project (including the plain "none selected" statement) and passes it beside the current work, so the project colour is present on the startup screen and on every later drawing.
- `README.md` and `CHANGELOG.md` describe the new look and its no-colour fallback.
- Tests: a new `tests/test_regions.py` covers the four distinct colours (startup, after work moves, after a resize, in the empty states), the framed input (empty, multi-row, narrow, tiny display, nothing drawn outside the frame), the no-colour fallback (no escape reaches the screen, regions stay apart by labels/separators/frame), and the preserved behaviour (keystroke echo without rewriting the journal, an unchanged screen writing nothing, resize, whole diff and marked-up answers, plain scripted output). Tests that located the input row by the bare prompt were adapted to the framed layout, and the real-terminal proof in `tests/test_release_audit_session.py` now asserts the framed window and the four region colours on a real pty session of the installed client.

**Testing**: `python3 -m unittest discover -s tests` — 723 tests, all passing (22 of them new). The suite includes the repository's real-terminal pty proof of the whole session, which passes with the frame and the region colours in place.

## Files Changed

- `CHANGELOG.md`
- `README.md`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `tests/test_input.py`
- `tests/test_prompt_echo.py`
- `tests/test_redraw_scope.py`
- `tests/test_regions.py`
- `tests/test_release_audit_session.py`
- `tests/test_screen.py`
- `tests/test_work_section.py`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_input", "tests.test_screen", "tests.test_work_section", "tests.test_redraw_scope", "tests.test_prompt_echo", "tests.test_session_stream"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_redraw_scope"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_regions", "-v"]` → exit 1
- `["python3", "-c", "import sys; sys.path.insert(0,'.'); from forgel_code import markup, screen; L={'dialog':'dialog','answer':'answer','state':'state','you':'you','interrupted':'(interrupted)','above':'above','failed':'failed'}; c=screen.Composition(dict(L), markup.COLOUR); c.set_work(['release: 0.6.0','state: ready'], ['project: acme']); c.set_section(['in progress: t-1']); print(len(c.state_lines(60))); print(repr(c.state_title(60))); print([repr(r) for r in c.frame(60,20,'', 'forgel> ', 0)[0]][:4])"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_regions"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_regions"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_regions"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-c", "import sys,re; sys.path.insert(0,'.'); from forgel_code import markup, screen; L={'dialog':'dialog','answer':'answer','state':'state','you':'you','interrupted':'(interrupted)','above':'above','failed':'(failed)'}; c=screen.Composition(dict(L), markup.COLOUR); c.set_work(['release: 0.6.0','state: ready for the next message'], ['project: acme']); c.set_section(['in progress: t-1 add a login screen','completed 2, last: t-2 write the docs \u00b7 queued 1, next: t-3 review']); c.add_owner('look at the release'); c.add_answer(); c.append_text('# Notes\\n\\n- one item\\n'); c.finish(screen.DONE); lines,_=c.frame(72,24,'a longer message\\nthat spans two lines', 'forgel> ', 20); print('\\n'.join(re.sub('\\x1b\\\\[[0-9;]*m','',r) for r in lines))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_work_section", "tests.test_redraw_scope", "tests.test_input", "tests.test_prompt_echo"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_regions", "tests.test_work_section", "tests.test_prompt_echo", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_regions", "tests.test_interactive", "tests.test_idle_session", "tests.test_identity_block"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
...................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 723 tests in 521.594s

OK

```

## Actions

- read_files: 3 file(s) — Read the core screen, render and terminal modules to see how regions are drawn.
- read_files: 1 file(s) — Read the interactive session rendering path.
- search_files: def (section_lines|input_lines|fit_region|paint|owner_lines|item_lines|project_lines|task_lines|state_lines|header_lines) @ forgel_code/screen.py — Find the methods that draw each screen region.
- search_files: section|project|task|prompt|input_lines @ forgel_code/screen.py — Locate region-related code and strings.
- read_file: forgel_code/screen.py — Read Composition region-building methods including section and input lines.
- search_files: set_section|section_|set_work|work_lines|project_none|tasks_empty @ forgel_code/interactive.py — Find how the section and work lines are composed in the session.
- search_files: def test_ @ tests/test_screen.py — Inventory of screen tests to see expectations about regions.
- read_file: tests/test_screen.py — Read the existing screen tests to know current expectations.
- read_file: forgel_code/interactive.py — Read the section/work composition functions.
- read_file: forgel_code/interactive.py — Read the state-journal and section composition used by the screen.
- read_file: releases/0.6.0/plan.md — Read the 0.6.0 plan to see the intended screen regions.
- read_file: CHANGELOG.md — Check what version the code is at and recent entries.
- search_files: task list|task_list|region @ forgel_code — Find existing notions of regions and a task list in the client.
- search_files: current project|current work|input window|task list @ releases — Check release docs for the screen region vocabulary.
- list_files — See if program specs and plan docs exist in the repository.
- read_file: forgel_code/interactive.py — Read the session init region fields.
- read_file: tests/display.py — Read the display helper used by screen tests.
- read_file: forgel_code/screen.py — Read how LogPainter writes the work state into the journal.
- read_file: tests/test_work_section.py — Read the work-section tests to understand region vocabulary.
- search_files: section|project: |tasks|forgel> |state:  @ tests/test_interactive.py — See how terminal screen content is asserted in interactive tests.
- search_files: screen|project|task|input|colour|color|section @ README.md — Check the user documentation's description of the session screen.
- read_file: README.md — Read the session description of the screen layout.
- search_files: colour|\x1b\[|NO_COLOR @ tests — See existing tests around colour and terminal styling.
- search_files: region|border|frame @ tests — Check whether tests already reference screen regions or borders.
- search_files: set_work|sync_work|state_journal|read_work|show_state|state_snapshot @ . — Find all users of the work-state composition API.
- search_files: \.frame\(|live_lines|input_lines @ . — Find who calls Composition.frame and live_lines.
- search_files: forgel>  @ tests — Find tests asserting the input line exactly, which the border changes.
- read_file: tests/test_input.py — Read the input frame/caret tests.
- read_file: tests/test_screen.py — Read the painter tests that assert rows.
- search_files: fit_region|MAX_INPUT_ROWS|MAX_STATE_ROWS|MAX_SECTION_ROWS @ . — Check every use of the fitting helper and row limits.
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- read_file: forgel_code/screen.py — Read the current section/input/live/frame code to replace it.
- edit_file: forgel_code/screen.py
- read_file: forgel_code/screen.py — Read the fit_region helper to remove it.
- edit_file: forgel_code/screen.py
- read_file: forgel_code/screen.py — Read LogPainter.paint and _work to add region colour.
- edit_file: forgel_code/screen.py
- read_file: forgel_code/screen.py — Read ScreenPainter.paint to adjust section/input fitting.
- read_file: forgel_code/screen.py — Read the rest of paint.
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py — Read sync_work to split project and work lines.
- edit_file: forgel_code/interactive.py
- edit_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository tests to see which assertions the new frame affects.
- read_file: tests/test_redraw_scope.py — Read the redraw-scope harness to see what the assertion measures.
- read_file: tests/test_work_section.py — Read the work-section screen helpers and assertions.
- read_file: tests/test_work_section.py — Read the layout helper that separates journal, section and input.
- read_file: tests/test_work_section.py — Read the rest of the work-section tests to update layout assumptions.
- edit_file: tests/test_work_section.py — Make the work-section layout helper frame-aware.
- edit_file: tests/test_work_section.py — The typed row now lives inside the frame.
- edit_file: tests/test_work_section.py — The prompt now sits inside the framed input window.
- edit_file: tests/test_redraw_scope.py — Find the framed input window rather than a bare prompt row.
- read_file: tests/test_prompt_echo.py — Read the prompt-echo tests that assert the input row.
- read_file: tests/test_prompt_echo.py — Read the progressive echo test to check wrap-sensitive assertions.
- edit_file: tests/test_prompt_echo.py — The prompt row now sits inside the frame.
- edit_file: tests/test_prompt_echo.py — The prompt row now sits inside the frame.
- edit_file: tests/test_screen.py — The input is framed now, so the caret starts inside the border.
- edit_file: tests/test_screen.py — The typed row now stands inside the frame.
- bash: cd /Users/okalistratov/Documents/sites/code && grep -n 'line.startswith("forgel> ")' tests/test_screen.py — Locate the remaining prompt-row assertions in the screen tests.
- search_files: startswith\("forgel> "\) @ tests/test_screen.py — Locate the remaining prompt-row assertions.
- edit_file: tests/test_screen.py — The prompt now stands inside the framed input window.
- read_file: tests/test_screen.py — Read the second prompt-row assertion.
- edit_file: tests/test_screen.py — The prompt now stands inside the framed input window.
- edit_file: tests/test_screen.py — The prompt now stands inside the framed input window.
- read_file: tests/test_input.py — Check the helpers used by the input tests.
- edit_file: tests/test_input.py — Update the input tests to the framed window geometry.
- run: ['python3', '-m', 'unittest', 'tests.test_input', 'tests.test_screen', 'tests.test_work_section', 'tests.test_redraw_scope', 'tests.test_prompt_echo', 'tests.test_session_stream'] — Run the modules whose layout assumptions changed.
- read_file: tests/test_redraw_scope.py — Read the failing multi-row input test.
- edit_file: tests/test_redraw_scope.py — Keep the multi-row input visible inside the frame at a width that fits it.
- run: ['python3', '-m', 'unittest', 'tests.test_redraw_scope'] — Verify the redraw-scope module passes with the framed input.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Find the remaining failures after the layout updates.
- read_file: tests/test_release_audit_session.py — Read the real-session proof helpers that locate the input line.
- edit_file: tests/test_release_audit_session.py — The prompt now stands inside the framed input window.
- edit_file: tests/test_release_audit_session.py — The prompt now stands inside the framed input window.
- search_files: ^from forgel_code|^import|PROMPT|startswith\(PROMPT\)|screen\. @ tests/test_release_audit_session.py — Check imports so the new screen reference resolves.
- read_file: tests/test_release_audit_session.py — Check module-level imports and test setup.
- read_file: tests/test_release_audit_session.py — Read the prompt-row assertions in the session proof.
- read_file: tests/test_release_audit_session.py — Read the marked-up answer assertions in the session proof.
- edit_file: tests/test_release_audit_session.py — The typed row now stands inside the frame.
- edit_file: tests/test_release_audit_session.py — The real-terminal proof must see the framed input window.
- read_file: tests/test_release_audit_session.py — Read the raw-frame assertions to add the region colours.
- edit_file: tests/test_release_audit_session.py — The real-terminal proof must see the four region colours.
- search_files: project|in progress|no project @ tests/test_release_audit_session.py — See which project and task state this real session shows.
- edit_file: tests/test_release_audit_session.py — Assert the four distinct region colours on the real screen.
- read_file: tests/test_install.py — Confirm the source tree is importable for this module.
- edit_file: tests/test_release_audit_session.py — The proof references the client's frame characters.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Run the real-terminal session proof with the framed input and colours.
- write_file: tests/test_regions.py — Add unit tests for region colours, the framed input and the preserved terminal behaviour.
- run: ['python3', '-m', 'unittest', 'tests.test_regions', '-v'] — Run the new region and frame tests.
- run: ['python3', '-c', "import sys; sys.path.insert(0,'.'); from forgel_code import markup, screen; L={'dialog':'dialog','answer':'answer','state':'state','you':'you','interrupted':'(interrupted)','above':'above','failed':'failed'}; c=screen.Composition(dict(L), markup.COLOUR); c.set_work(['release: 0.6.0','state: ready'], ['project: acme']); c.set_section(['in progress: t-1']); print(len(c.state_lines(60))); print(repr(c.state_title(60))); print([repr(r) for r in c.frame(60,20,'', 'forgel> ', 0)[0]][:4])"] — Inspect what live_lines returns for the state area.
- edit_file: forgel_code/screen.py — The state rows belong to the project and work regions.
- edit_file: forgel_code/screen.py — Keep the whole state area when the display has room for it.
- edit_file: tests/test_regions.py — Compare the framed rows as the reader sees them.
- edit_file: tests/test_regions.py — A keystroke redraws the input window, not the journal above it.
- edit_file: tests/test_regions.py — Only the rows drawn at the new width must fit it.
- run: ['python3', '-m', 'unittest', 'tests.test_regions'] — Re-run the new tests after the fixes.
- edit_file: tests/test_regions.py — Measure the drawn width without the colour escapes.
- edit_file: tests/test_regions.py — The no-project statement wraps at this width.
- edit_file: tests/test_regions.py — The no-project statement wraps at this width.
- edit_file: tests/test_regions.py — A keystroke redraws the framed input, not the journal.
- edit_file: tests/test_regions.py — Check the rows drawn after the resize fit the new width.
- run: ['python3', '-m', 'unittest', 'tests.test_regions'] — Re-run the new tests.
- edit_file: tests/test_regions.py — Compare the drawn frame with the window at the new width.
- run: ['python3', '-m', 'unittest', 'tests.test_regions'] — Re-run the new tests.
- read_file: forgel_code/screen.py — Review the new Composition methods for style and correctness.
- edit_file: forgel_code/screen.py — Keep the new method signature readable.
- edit_file: forgel_code/screen.py — Keep the state area readable.
- read_file: forgel_code/screen.py — Review live_lines and frame once more.
- edit_file: forgel_code/screen.py — The live part now holds the framed input window.
- edit_file: forgel_code/screen.py — The live part now holds the framed input window.
- read_file: forgel_code/screen.py — Check the draw docstring mentions the live rows correctly.
- edit_file: forgel_code/screen.py — The live part now holds the framed input window.
- edit_file: README.md — Document the region colours and the framed input window.
- read_file: CHANGELOG.md — Read the changelog head to add this task's entry.
- edit_file: CHANGELOG.md — Record the feature in the changelog.
- search_files: state_journal @ forgel_code/interactive.py — Check all uses of the journal state after the split.
- read_file: forgel_code/interactive.py — Check the reset path that clears the journal state.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the full repository test gate.
- run: ['python3', '-c', "import sys,re; sys.path.insert(0,'.'); from forgel_code import markup, screen; L={'dialog':'dialog','answer':'answer','state':'state','you':'you','interrupted':'(interrupted)','above':'above','failed':'(failed)'}; c=screen.Composition(dict(L), markup.COLOUR); c.set_work(['release: 0.6.0','state: ready for the next message'], ['project: acme']); c.set_section(['in progress: t-1 add a login screen','completed 2, last: t-2 write the docs · queued 1, next: t-3 review']); c.add_owner('look at the release'); c.add_answer(); c.append_text('# Notes\\n\\n- one item\\n'); c.finish(screen.DONE); lines,_=c.frame(72,24,'a longer message\\nthat spans two lines', 'forgel> ', 20); print('\\n'.join(re.sub('\\x1b\\\\[[0-9;]*m','',r) for r in lines))"] — Show the composed screen as the owner reads it.
- search_files: fit_region|input_lines\(|live_lines\(|work_lines|state_title|region_styled|REGION_CODES @ . — Confirm no stale references remain after the refactor.
- edit_file: forgel_code/screen.py — The state title is always supplied now.
- read_file: forgel_code/screen.py — Review the final section and input window code.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_regions', 'tests.test_work_section', 'tests.test_redraw_scope', 'tests.test_input', 'tests.test_prompt_echo'] — Re-check the screen modules after the final edits.
- edit_file: tests/test_work_section.py — Keep the typed row assertion exact inside the frame.
- edit_file: tests/test_work_section.py — The prompt must stand in the framed input window.
- edit_file: tests/test_screen.py — Keep the typed row assertion exact inside the frame.
- search_files: ^from forgel_code|^from|^import @ tests/test_prompt_echo.py — Check what the prompt-echo tests import.
- edit_file: tests/test_prompt_echo.py — The long line is drawn inside the framed input window.
- edit_file: tests/test_release_audit_session.py — The typed row must stand inside the frame, exactly.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_regions', 'tests.test_work_section', 'tests.test_prompt_echo', 'tests.test_release_audit_session'] — Verify the strengthened assertions still pass.
- read_file: forgel_code/screen.py — Final review of the region constants.
- read_file: forgel_code/interactive.py — Final review of the session's state composition.
- edit_file: forgel_code/interactive.py — Explain the split of the state area.
- read_file: forgel_code/interactive.py — Check read_work's docstring for the journal statement.
- edit_file: forgel_code/interactive.py — The journal now states the project even when none is selected.
- read_file: forgel_code/interactive.py — Check the reflowed docstring reads well.
- edit_file: forgel_code/interactive.py — Keep the docstring reflowed.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Final full gate run.
- search_files: NO_PROJECT|^import|^from|re\. @ tests/test_regions.py — Check for unused names in the new test module.
- edit_file: tests/test_regions.py — Keep the test module readable.
- edit_file: tests/test_regions.py — Keep the test module readable.
- run: ['python3', '-m', 'unittest', 'tests.test_regions', 'tests.test_interactive', 'tests.test_idle_session', 'tests.test_identity_block'] — Verify the reformatted tests and neighbouring session suites.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Confirm the repository gate on the final tree.
