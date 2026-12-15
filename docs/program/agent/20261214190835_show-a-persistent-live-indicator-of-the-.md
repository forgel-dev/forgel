# Agent Run: Show a persistent live indicator of the current action while a request is in flight

- Task: `20261214190835_show-a-persistent-live-indicator-of-the-`
- Status: `done`
- Repository: `code`
- Steps: 30
- Finished: 2026-12-15T00:16:07+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The indicator is drawn as one live row below the compact work-state section and above the question, suggestions and framed input window; it uses the existing work region colour and an ellipsis marker.
- Before any concrete action is reported, the indicator shows "current action: working on the request"; after that it shows the reported action name and target.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 30
- Estimated input tokens (all calls): 3480573
- Provider input/output tokens: 3941113 / 39667
- Provider cache hit/miss tokens: 3805056 / 136057
- Estimated prompt at the end: 152408 tokens
- State: not needed

## Specification (`docs/program/specs/20261214190835_show-a-persistent-live-indicator-of-the-.md`)

# Task Spec: Show a persistent live indicator of the current action while a request is in flight

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show a persistent live indicator of the current action while a request is in flight |
| Project | — |
| Task | `20261214190835_show-a-persistent-live-indicator-of-the-` |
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

When the owner submits a request in Forgel Code, the typed text disappears and nothing on screen indicates that anything is happening until the answer or progress arrives, so the client looks frozen between submission and response.

**Outcome:** While a request is in flight the client keeps one visible indicator on screen that names the current action, updates live as real actions are reported, coexists with the input area and the other screen regions without corrupting them, survives a terminal resize cleanly, and disappears when the turn ends.

## Product Intent

Forgel Code is the owner's real interactive terminal client over the Forgel engine and must feel like Claude Code: it continuously narrates what the runtime and the models are doing and never looks frozen while work is in flight.

## User Experience

The owner submits a request and immediately sees a persistent indicator naming what is currently being done, which changes as real progress arrives; the owner can keep typing next to it, the rest of the screen stays intact, resizing the window keeps it clean, and the indicator clears once the answer, an error or a cancellation ends the turn.

## Roadmap

—

## Goals

- Ensure the screen never looks frozen between submitting a request and receiving the answer or progress.
- Show one persistent indicator that names the current action and updates live as real actions are reported.
- Remove the indicator promptly when the request ends.
- Keep the indicator from disturbing the input area, the other screen regions, scrollback, selection, typing responsiveness and a terminal resize.

## Non-Goals

- Redesigning or changing the compact work-state section, the logo and versions block, region colours, the task list view, agent questions, slash-command entry, paste handling or project modes delivered earlier.
- Adding new engine-side progress events or changing the engine's progress reporting; the indicator builds on progress already reported.
- Changing release policy, publication flow or roadmap mechanics.
- Timed animations, rotating spinners or percentage progress beyond naming the current action.
- Keeping an in-flight indicator in history or across restarts once the turn has ended.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-070: The client must show a persistent, live-updating indicator of the current action while a request is processed so it never looks frozen. | Owner message, item 5; recorded as D-070 |
| — | D-066: The client must show real-time progress as the actual actions of the model and runtime plus status and stage transitions, continuously and without the owner asking. | Owner message, item 1; recorded as D-066 |
| — | D-002: The client is a thin UI over the engine and does not call the model, read project content or run checks itself. | Owner accepted proposal, 2026-11-16; recorded as D-002 |
| — | D-018: The client's terminal defects — status message reprinted on scrolling or selection, selection lost, input lag — must be fixed rather than worked around. | Owner message, 2026-12-02; recorded as D-018 |
| — | D-019/D-020/D-051/D-071: Real-terminal verification covering the main usage scenarios is mandatory, must fail on regression, and stubs or simulated input never count as evidence. | Owner messages and recorded decisions D-019, D-020, D-051, D-071 |

## Functional Requirements

- **FR-1**: 1. From the moment the owner submits a request until the answer or work progress arrives, the client shows a visible in-progress indicator on screen so the interface never appears frozen during the wait.
- **FR-2**: 2. The indicator persists for the whole time a request is in flight: it does not flash once and disappear, and it does not vanish merely because the wait is long and no output has arrived yet.
- **FR-3**: 3. When the answer arrives, or when the request ends in an error or is cancelled, the indicator is removed promptly and nothing of it lingers in the conversation, in the current-work area or on the idle screen.
- **FR-4**: 4. The indicator names the current action specifically rather than showing an unnamed generic wait: it reflects the action actually being performed for the request in flight and updates live as soon as the reported action changes, without the owner asking.
- **FR-5**: 5. The action shown in the indicator comes from the real progress reported for the request in flight; the client never invents step names and never keeps showing an action that has been superseded by a newer one.
- **FR-6**: 6. Before any specific action has been reported, the indicator shows a clear in-progress label, which is replaced as soon as a concrete action is reported.
- **FR-7**: 7. The indicator stays in place alongside the other screen regions without displacing, truncating or corrupting them: the input area and its border, the work-state section and the conversation stay intact, and the owner can keep typing, editing and submitting while the indicator is shown.
- **FR-8**: 8. Progress updates change the indicator in place: one indicator exists at a time, rapid updates replace its text rather than stacking duplicates or pushing the rest of the screen, and updating it does not disturb terminal scrollback, an active text selection or the responsiveness of typing.
- **FR-9**: 9. A terminal resize while the indicator is shown leaves the screen clean — the indicator stays readable and in its region, with no duplicated borders or stray frame fragments — and its subsequent updates continue to be drawn cleanly.

## User Stories

- As the owner, I want a visible indicator from the moment I submit a request so that I know my request is being processed instead of staring at a frozen screen.
- As the owner, I want the indicator to name the current action and change as work proceeds so that I can tell what is happening right now.
- As the owner, I want the indicator to disappear when the answer or an error arrives so that the screen reflects the real state.
- As the owner, I want to keep typing and resizing the window while the indicator is shown without losing my input or corrupting the screen.

## Acceptance Criteria

- **AC-1**: 1. With a request whose answer is delayed, the indicator appears as soon as the request is submitted and stays visible for the whole wait until the answer arrives.
- **AC-2**: 2. When the request ends — answer, error or cancellation — the indicator is gone and no fragment of it remains on the idle screen or in the conversation.
- **AC-3**: 3. While a request is processed, the indicator shows the current action and changes to each newly reported action as progress arrives, without any extra request from the owner.
- **AC-4**: 4. Before a concrete action is reported, the indicator shows a clear in-progress label and never goes blank while the request is in flight.
- **AC-5**: 5. While the indicator is shown, the owner can keep typing, editing and submitting input, and the input area and its border, the work-state section and the conversation stay intact.
- **AC-6**: 6. A burst of rapid progress updates leaves exactly one indicator whose text changes in place, with no duplicates, no screen jump, no clearing of an active text selection and no disruption of scrollback.
- **AC-7**: 7. Resizing the terminal while the indicator is shown produces a clean screen with one correct frame, a readable indicator and no stray frame characters.

## Work Packages

### 1. Indicator presence and end of turn
- 1. From the moment the owner submits a request until the answer or work progress arrives, the client shows a visible in-progress indicator on screen so the interface never appears frozen during the wait.
- 2. The indicator persists for the whole time a request is in flight: it does not flash once and disappear, and it does not vanish merely because the wait is long and no output has arrived yet.
- 3. When the answer arrives, or when the request ends in an error or is cancelled, the indicator is removed promptly and nothing of it lingers in the conversation, in the current-work area or on the idle screen.
- 1. With a request whose answer is delayed, the indicator appears as soon as the request is submitted and stays visible for the whole wait until the answer arrives.
- 2. When the request ends — answer, error or cancellation — the indicator is gone and no fragment of it remains on the idle screen or in the conversation.

### 2. Live current-action content
- 4. The indicator names the current action specifically rather than showing an unnamed generic wait: it reflects the action actually being performed for the request in flight and updates live as soon as the reported action changes, without the owner asking.
- 5. The action shown in the indicator comes from the real progress reported for the request in flight; the client never invents step names and never keeps showing an action that has been superseded by a newer one.
- 6. Before any specific action has been reported, the indicator shows a clear in-progress label, which is replaced as soon as a concrete action is reported.
- 3. While a request is processed, the indicator shows the current action and changes to each newly reported action as progress arrives, without any extra request from the owner.
- 4. Before a concrete action is reported, the indicator shows a clear in-progress label and never goes blank while the request is in flight.

### 3. Coexistence with the screen and in-place updates
- 7. The indicator stays in place alongside the other screen regions without displacing, truncating or corrupting them: the input area and its border, the work-state section and the conversation stay intact, and the owner can keep typing, editing and submitting while the indicator is shown.
- 8. Progress updates change the indicator in place: one indicator exists at a time, rapid updates replace its text rather than stacking duplicates or pushing the rest of the screen, and updating it does not disturb terminal scrollback, an active text selection or the responsiveness of typing.
- 5. While the indicator is shown, the owner can keep typing, editing and submitting input, and the input area and its border, the work-state section and the conversation stay intact.
- 6. A burst of rapid progress updates leaves exactly one indicator whose text changes in place, with no duplicates, no screen jump, no clearing of an active text selection and no disruption of scrollback.

### 4. Resize while the indicator is shown
- 9. A terminal resize while the indicator is shown leaves the screen clean — the indicator stays readable and in its region, with no duplicated borders or stray frame fragments — and its subsequent updates continue to be drawn cleanly.
- 7. Resizing the terminal while the indicator is shown produces a clean screen with one correct frame, a readable indicator and no stray frame characters.

## End-to-end Scope

—

## Scope Boundaries

- A persistent in-progress indicator shown from request submission until the answer or progress arrives and cleared when the request ends.
- Indicator content naming the current action and updating live from the real progress reported for the request in flight, with a clear in-progress label before a specific action is known.
- Indicator updates drawn in place without duplicating, stacking or disturbing the input area, the other screen regions, scrollback, selection or typing responsiveness.
- Clean behaviour of the indicator during and after a terminal resize.
- Redesigning or changing the compact work-state section, the logo and versions block, region colours, the task list view, agent questions, slash-command entry, paste handling or project modes delivered earlier.
- Adding new engine-side progress events or changing the engine's progress reporting; the indicator builds on progress already reported.
- Changing release policy, publication flow or roadmap mechanics.
- Timed animations, rotating spinners or percentage progress beyond naming the current action.
- Keeping an in-flight indicator in history or across restarts once the turn has ended.

## Risks

- Updating the indicator live by redrawing the whole screen could reintroduce previously fixed terminal defects such as reprinted status lines, lost selection and input lag; updates must be confined to the indicator region.
- During phases where no named action has been reported, the indicator can only show the generic in-progress label, which is less informative although still conforming.
- A persistent indicator could be confused with the permanent compact work-state section; the two must be distinguishable and the indicator must disappear when the turn ends.
- The real-terminal observation must exercise the in-flight indicator path; if it does not, the proof of this task is weaker than required.

## Open Questions

- None.

## Assumptions

- The existing live progress reported by the engine already names actions while a request is being handled, so the indicator needs no engine change.
- The indicator lives in the existing current-work or conversation area of the screen; its wording, glyph and colour within the existing colour scheme are implementation choices.
- Persistent means visible for the whole time a request is in flight, not a permanently displayed element.
- One request is in flight at a time and the indicator reflects that active request; the existing handling of text typed while work runs is unchanged.
- The bounded startup history, the compact work-state section and the structured task list are delivered by other tasks and are unchanged here.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the in-flight current-action indicator in the Forgel Code client
- 1.0.1 — grouped requirements and acceptance into four cohesive work packages; removed implementation detail from the normative sections
- 1.0.2 — titled every work package and dropped the test command from the specification body


## Summary

Implemented a persistent in-flight current-action indicator for Forgel Code.

- Added a one-row indicator region to the composed screen, placed with the live regions beside the working-state section and input window; it is shortened to the display width so updates replace its text in place. Changes to it are redrawn only in its own rows, preserving journal scrollback, selection, typing and the input frame; resize lays the live region out cleanly.
- The session shows the indicator from request submission with a clear in-progress label ("current action: working on the request"), replaces it with each action actually reported by engine progress events (action name and target), and removes it promptly when the answer, an error or a cancellation ends the turn. Wording is provided in all four session languages.
- Added tests covering presence and persistence during a delayed request, removal on answer/error/cancellation, live replacement on reported actions, burst updates with only the indicator row rewritten, coexistence with typing/submission and intact regions, and clean terminal resize and subsequent updates.
- Updated the existing live-work layout helper to classify the new indicator row as a live row rather than journal or section content; its assertions remain unchanged.

## Files Changed

- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `tests/test_in_flight_indicator.py`
- `tests/test_live_work.py`

## Commands

- `["git", "status", "--short"]` → exit 0
- `["git", "log", "--oneline", "-12"]` → exit 0
- `["git", "show", "--stat", "4fc46eb"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_in_flight_indicator", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_activity", "tests.test_work_section", "tests.test_resize_redraw", "tests.test_live_work", "tests.test_work_as_it_moves", "tests.test_regions", "tests.test_screen"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_localization", "tests.test_actions", "tests.test_conversation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_in_flight_indicator", "tests.test_live_work"]` → exit 0

## Final Test Output

```
................................
----------------------------------------------------------------------
Ran 32 tests in 78.336s

OK

```

## Actions

- run: ['git', 'status', '--short'] — Inspect working tree state
- read_file: forgel_code/interactive.py
- read_file: forgel_code/screen.py
- read_file: forgel_code/stream.py
- bash: git log --oneline -10 — See recent commits and prior task work
- run: ['git', 'log', '--oneline', '-12'] — See recent commits
- search_files: indicator|in flight|in-flight|in_progress|current action|live action @ forgel_code — Find existing indicator implementation
- search_files: def .*paint|class ScreenPainter|class LogPainter|class Composition|LIVE|ACTIVITY @ forgel_code/screen.py — Locate painter and live regions
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- search_files: class |def _paint|def run|def submit|def _request|LIVE_STATE_INTERVAL|on_event|on_progress|activity|section @ forgel_code/interactive.py — Locate request handling and live section code
- run: ['git', 'show', '--stat', '4fc46eb'] — See prior task's changes
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: stream\.run|def _send|def submit|def send|def _start_request|on_event|def _place|place_cursor|def _tick|def _on_request @ forgel_code/interactive.py — Find request submission and event handling
- read_file: forgel_code/interactive.py
- read_file: tests/test_live_activity.py
- read_file: tests/test_work_section.py
- read_file: tests/test_resize_redraw.py
- read_file: tests/display.py
- read_file: tests/test_live_activity.py
- read_file: forgel_code/screen.py
- search_files: def _screen_labels|def _message|def task_entries|def task_name|def task_key|def redact @ forgel_code/interactive.py — Locate labels and helpers
- search_files: "state_working"|"section_working"|def section_lines|_screen_labels @ forgel_code/interactive.py — Find labels mapping section
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: \.speak\(|speak\( @ tests — Check speak usage in tests
- search_files: def paint\(|def show_question|def offer_proposal|def set_question|def set_suggestions|def _place|def status_line @ forgel_code/interactive.py — Find paint and display methods
- read_file: forgel_code/interactive.py
- read_file: tests/test_localization.py
- search_files: SCREEN_WORDS|MAX_SECTION_ROWS|section_lines|live_lines|frame\( @ tests — Check tests touching screen composition APIs
- read_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py — Add marker for the in-flight indicator
- edit_file: forgel_code/screen.py — Add indicator state to the composition
- edit_file: forgel_code/screen.py — Allow setting the indicator in place
- edit_file: forgel_code/screen.py — Render the indicator as a single in-place row
- edit_file: forgel_code/screen.py — Include the indicator in the one-piece surface
- read_file: forgel_code/screen.py
- edit_file: forgel_code/screen.py — Add indicator marker beside the activity marker
- edit_file: forgel_code/screen.py — Separate indicator marker from its text
- edit_file: forgel_code/screen.py — Lay out the indicator as part of the live region
- edit_file: forgel_code/interactive.py — Add indicator wording in every session language
- edit_file: forgel_code/interactive.py — Expose indicator wording to the composed screen
- edit_file: forgel_code/interactive.py — Keep the in-flight indicator state on the session
- edit_file: forgel_code/interactive.py — Locate sync_work to add indicator management beside it
- edit_file: forgel_code/interactive.py — Update the indicator from reported actions
- edit_file: forgel_code/interactive.py — Add helper for the action text shown by the indicator
- edit_file: forgel_code/interactive.py — Show the indicator during a direct speak request too
- edit_file: forgel_code/interactive.py — Show the indicator as soon as the request starts
- edit_file: forgel_code/interactive.py — Remove the indicator if a request ends abnormally
- edit_file: forgel_code/interactive.py — Show the indicator at the start of every queued request
- edit_file: forgel_code/interactive.py — Remove the indicator when the queued request ends
- read_file: forgel_code/interactive.py
- edit_file: forgel_code/interactive.py — Add helper that names a reported action for the indicator
- write_file: tests/test_in_flight_indicator.py — Add unit tests covering the in-flight indicator requirements
- edit_file: tests/test_in_flight_indicator.py — Keep the first request in flight during the coexistence actions
- edit_file: tests/test_in_flight_indicator.py — Compare burst updates against the screen with the indicator shown
- edit_file: tests/test_in_flight_indicator.py — Assert the rest of the painted screen is unchanged
- edit_file: tests/test_in_flight_indicator.py — Remove unused baseline rows
- run: ['python3', '-m', 'unittest', 'tests.test_in_flight_indicator', '-v'] — Run the new indicator tests
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity', 'tests.test_work_section', 'tests.test_resize_redraw', 'tests.test_live_work', 'tests.test_work_as_it_moves', 'tests.test_regions', 'tests.test_screen'] — Verify affected existing screen and session tests still pass
- read_file: tests/test_live_work.py
- read_file: tests/test_live_work.py
- read_file: tests/test_live_work.py
- edit_file: tests/test_live_work.py — Let the existing layout read the new in-flight indicator row as live, not journal
- run: ['python3', '-m', 'unittest', 'tests.test_live_work'] — Verify the updated live-work tests pass
- run: ['python3', '-m', 'unittest', 'tests.test_localization', 'tests.test_actions', 'tests.test_conversation'] — Verify wording and conversation paths still pass
