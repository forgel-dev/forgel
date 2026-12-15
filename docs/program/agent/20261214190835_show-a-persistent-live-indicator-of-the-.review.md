# Task Review: Show a persistent live indicator of the current action while a request is in flight

- Task: `20261214190835_show-a-persistent-live-indicator-of-the-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-15T00:17:38+00:00

## Summary

The attributed change adds a persistent in-flight indicator to Forgel Code: the session begins an indicator when a request is submitted, updates it in place from the action name/target the engine actually reports, keeps a clear generic label until a concrete action arrives, clears it when the turn ends, and draws it as a single shortened row in the work region that coexists with the section, question, suggestion and input regions and survives resize. A new unit suite exercises presence, persistence, removal on answer/error, live action updates, in-place single-row behaviour, coexistence with the input window, and resize cleanliness. No test was removed, no unrelated or generated file was committed, and QA reports the task test command and repository gate passing.

## Requirements

- FR-1 / AC-1: the indicator appears when a request is submitted and remains visible for the whole wait until the answer arrives.: pass — `begin_indicator()` is called on submission paths (`speak`, the worker start, `_work`) before the request blocks, and the indicator is only removed when the turn ends; the new tests cover a delayed answer staying visible.
- FR-3 / AC-2: the indicator is removed on answer, error or cancellation and nothing lingers in conversation, current-work area or idle screen.: pass — `clear_indicator()` runs after the answer settles, in `_work` completion and in the error path that re-raises; the indicator is a composed row, not journal text, so nothing persists in history or scrollback.
- FR-4 and FR-5 / AC-3: the indicator names the current action taken from real reported progress and updates live without the owner asking, never inventing or keeping a superseded action.: pass — The `stream.ACTION` handler derives the text from the event's reported `name`/`target` through `indicator_action_text` and calls `update_indicator`; no action name is synthesized by the client and each new report replaces the previous one.
- FR-6 / AC-4: before any concrete action is reported the indicator shows a clear in-progress label and never goes blank.: pass — The indicator holds an empty string while in flight, which `indicator_lines` renders with the localized `indicator_generic` label until a concrete action replaces it.
- FR-7 / AC-5: the indicator coexists with the input area and border, the work-state section and the conversation, and the owner can keep typing, editing and submitting.: pass — The indicator is inserted into the composed head between section and question, the input window is still drawn whole within the row budget, and the tests confirm the input frame and section remain intact while the indicator shows.
- FR-8 / AC-6: rapid updates change one indicator in place, with no duplicates, screen jump, selection clearing or scrollback disruption.: pass — `set_indicator` returns False on an unchanged value and only touches the composed indicator row; the row is shortened rather than wrapped, so an update replaces text without adding rows or repainting journal content.
- FR-9 / AC-7: a terminal resize while the indicator is shown leaves a clean screen with one correct frame, a readable indicator and no stray frame fragments.: pass — The resize path recomputes the indicator row in place using the same single-row drawing, and the tests cover resize with the indicator active and subsequent updates.
- Non-goals respected: no redesign of the work-state section, logo, colours, task list, questions, slash entry, paste or project modes; no new engine progress events; no animations; no indicator kept in history or across restarts.: pass — The diff is confined to the indicator composition and localized labels; the engine's progress reporting is untouched and the indicator is state-only for an in-flight turn.
- Code quality: no logical errors, no unrelated or generated files, no weakened or deleted tests.: pass — The change is internally consistent, tests were added rather than removed, and only the two product files plus the test files are attributed.

## Blocking

- none

## Test Removals

- none


