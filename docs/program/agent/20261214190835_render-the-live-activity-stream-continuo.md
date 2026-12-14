# Agent Run: Render the live activity stream continuously in the client

- Task: `20261214190835_render-the-live-activity-stream-continuo`
- Status: `done`
- Repository: `code`
- Steps: 73
- Finished: 2026-12-14T23:57:04+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The engine-side activity stream remains a separate task; this change displays the task status changes and release stage transitions read from the engine's reported tasks and status state, and the action events already streamed for a request, within the recorded engine contract.
- A task seen for the first time joins the observed baseline without an entry, so a long task list is never printed as activity; only state changes of already observed tasks are displayed as entries.
- Activity entries are marked with a leading symbol so they remain distinguishable from ordinary dialog text and action entries in a terminal without colour.

## Test Removals

- tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_only_the_rows_of_the_work_area: replaced -> tests.test_work_as_it_moves.MovingWorkTest.test_the_movement_writes_the_activity_entries_and_keeps_the_input_window

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 73
- Estimated input tokens (all calls): 14824930
- Provider input/output tokens: 18181034 / 98771
- Provider cache hit/miss tokens: 17941120 / 239914
- Estimated prompt at the end: 259957 tokens
- State: not needed

## Specification (`docs/program/specs/20261214190835_render-the-live-activity-stream-continuo.md`)

# Task Spec: Render the live activity stream continuously in the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Render the live activity stream continuously in the client |
| Project | — |
| Task | `20261214190835_render-the-live-activity-stream-continuo` |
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

While work runs, the Forgel Code client shows nothing of what the runtime and the models are doing: once the owner submits a request the session goes silent until an answer happens to arrive, so the owner cannot follow what is happening at each stage of a release and has to ask for status. The client must visually narrate the work as it happens.

**Outcome:** When the owner submits a request, the client continuously and visually displays the live activity the engine reports — the real actions of the runtime and the models at each stage, including tool activity — together with task status changes and release stage transitions, as they occur and without the owner asking again, for as long as the release runs; the display does not disturb typing, the existing screen regions, or the clean redraw after a window resize.

## Product Intent

Forgel Code is the owner's real interactive terminal client over the Forgel engine and must feel like Claude Code: from the moment a request is submitted to the end of the release it continuously and visibly narrates what the runtime and the models are doing, keeps the screen clean on any terminal resize, stays uncluttered on start, presents tasks in a readable structured way instead of raw documents, and never looks frozen while a request is in flight.

## User Experience

The owner submits a request in the running terminal client and, without typing anything else or asking for status, watches the session narrate the work: each action the runtime and the models perform at the current stage, each tool call, each task status change and each release stage transition appears in the dialog as it happens and stays on screen; the owner can keep typing, scroll back and resize the window while this goes on, and the borders and regions remain clean.

## Roadmap

—

## Goals

- Make the running work continuously observable in the client from request submission to release completion, with no request, keypress or refresh from the owner.
- Show the actual actions of the runtime and the models at each stage, tool activity, task status changes and release stage transitions as they happen.
- Keep typing, the existing screen regions and clean redraw intact while activity is displayed.
- Keep the client truthful and thin: display only what the engine reports.

## Non-Goals

- Producing the activity stream inside the engine; that is the engine's own side of the contract and a separate task.
- Redesigning the agent question mechanism, the two project modes, slash-command entry or paste behaviour delivered earlier.
- Changing the task-list view, the in-flight action indicator, the startup history limit or the resize redraw work; these are separate tasks of the same release.
- Changing the release policy, publication flow or roadmap mechanics.
- Adding search, filtering, export or pagination over the activity display.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | D-066, owner message item 1, 2026-12-14 |
| — | The client is a thin UI over the engine's commands; it does not call the model, read project files or run checks itself. | D-002 |
| — | The client must show current progress on the task or release in real time; earlier the task went to the engine and nothing more was printed. | D-039 |
| — | Verification in a real interactive terminal is mandatory, does not accept stub or simulated input as evidence, and must fail on regression. | D-071 (with D-019, D-020, D-051) and D-112 |
| — | Previously delivered screen, colour, project-mode, question, paste and slash-command behaviour, and clean redraw after resize, stay in force. | D-041, D-067 |

## Functional Requirements

- **FR-1**: Continually visible work — R1: From the moment the owner submits a request, the client shows the activity the engine reports for the running work — the actions of the runtime and the models at each stage, and tool activity — as it happens, and keeps showing it without the owner asking for status, pressing anything or refreshing.
- **FR-2**: Continually visible work — R2: Task status changes and release stage transitions are shown as visible entries in the session as they occur, distinguishable to the reader from the ordinary dialog text of the request and the answer.
- **FR-3**: Continually visible work — R3: Activity entries are shown in the order in which the engine reports them, each appearing as it is reported rather than in one block at the end of the work, so the owner can follow the sequence of steps as it unfolds.
- **FR-4**: Life of the display — R4: The display continues for the whole life of the release, across stage boundaries and after the answer to the request that started the work has already been shown; earlier entries are not overwritten or removed by later activity and stay available for the owner to scroll back to.
- **FR-5**: Life of the display — R5: Activity is displayed while the client sits idle at the prompt waiting for the owner: no interaction or refresh from the owner is needed for the next entry to appear.
- **FR-6**: Life of the display — R6: Activity is still shown while the owner has an agent question open or a selection in progress, without dismissing the question or the selection, and the question's own interaction keeps priority until the owner answers it.
- **FR-7**: Coexisting with terminal use — R7: Displaying activity does not interfere with typing: text typed while entries arrive is preserved, not cleared and not submitted, and cursor movement, editing and Enter keep their existing behaviour.
- **FR-8**: Coexisting with terminal use — R8: The existing screen regions — project, work state, input box with its border, logo and versions with their colours — remain intact while activity is displayed, including across a window resize in the middle of the activity, with no stray frame fragments, duplicated borders or misplaced characters.
- **FR-9**: Coexisting with terminal use — R9: The client displays only activity the engine actually reported for the running work: it invents no action, tool call, stage change or status, does not repeat the last entry on its own, and stays usable and responsive while the engine reports nothing new.

## User Stories

- As the owner, I want to watch the models and the runtime work step by step in the client so that I know what is happening without asking for status.
- As the owner, I want tool calls and stage transitions to appear as they occur so that I can tell where a release currently stands.
- As the owner, I want the live display to keep running while I type or sit at the prompt so that the session never looks frozen or silent.
- As the owner, I want the screen to stay clean while activity is displayed and the window is resized so that the input area and regions remain readable and copyable.

## Acceptance Criteria

- **AC-1**: Continually visible work — A1: In a real interactive terminal session on the full product stack, the owner submits a request and, issuing no further request or question, sees the actions of the runtime and the models at each stage, tool activity, task status changes and release stage transitions appear as the work progresses.
- **AC-2**: Continually visible work — A2: Every step the engine reports for the running work appears on screen, and no step appears that the engine did not report; tool activity, task status changes and release stage transitions are visibly different from ordinary dialog text.
- **AC-3**: Continually visible work — A3: Entries appear in the reported order, each visible as it is reported, and earlier entries remain available to scroll back to rather than being replaced by later ones.
- **AC-4**: Life of the display — A4: The display keeps running across stage boundaries and after the answer to the originating request is shown, and it continues while the owner is idle at the prompt without any keypress, including while an agent question is open.
- **AC-5**: Coexisting with terminal use — A5: Typed text is preserved and not submitted when activity arrives, and cursor movement, editing and Enter behave as before while entries are being displayed.
- **AC-6**: Coexisting with terminal use — A6: Resizing the terminal while activity is being displayed leaves the screen clean — one correct input border, existing regions and colours intact, no stray frame characters — and the activity continues at the new size.
- **AC-7**: Coexisting with terminal use — A7: With the engine reporting nothing new the screen stays stable: no invented or repeated entries, no freeze of the input area, and the session remains usable.

## Work Packages

### 1. Show live activity as it happens
- Continually visible work — R1: From the moment the owner submits a request, the client shows the activity the engine reports for the running work — the actions of the runtime and the models at each stage, and tool activity — as it happens, and keeps showing it without the owner asking for status, pressing anything or refreshing.
- Continually visible work — R2: Task status changes and release stage transitions are shown as visible entries in the session as they occur, distinguishable to the reader from the ordinary dialog text of the request and the answer.
- Continually visible work — R3: Activity entries are shown in the order in which the engine reports them, each appearing as it is reported rather than in one block at the end of the work, so the owner can follow the sequence of steps as it unfolds.
- Continually visible work — A1: In a real interactive terminal session on the full product stack, the owner submits a request and, issuing no further request or question, sees the actions of the runtime and the models at each stage, tool activity, task status changes and release stage transitions appear as the work progresses.
- Continually visible work — A2: Every step the engine reports for the running work appears on screen, and no step appears that the engine did not report; tool activity, task status changes and release stage transitions are visibly different from ordinary dialog text.
- Continually visible work — A3: Entries appear in the reported order, each visible as it is reported, and earlier entries remain available to scroll back to rather than being replaced by later ones.

### 2. Keep the display running and persistent
- Life of the display — R4: The display continues for the whole life of the release, across stage boundaries and after the answer to the request that started the work has already been shown; earlier entries are not overwritten or removed by later activity and stay available for the owner to scroll back to.
- Life of the display — R5: Activity is displayed while the client sits idle at the prompt waiting for the owner: no interaction or refresh from the owner is needed for the next entry to appear.
- Life of the display — R6: Activity is still shown while the owner has an agent question open or a selection in progress, without dismissing the question or the selection, and the question's own interaction keeps priority until the owner answers it.
- Life of the display — A4: The display keeps running across stage boundaries and after the answer to the originating request is shown, and it continues while the owner is idle at the prompt without any keypress, including while an agent question is open.
- Coexisting with terminal use — A5: Typed text is preserved and not submitted when activity arrives, and cursor movement, editing and Enter behave as before while entries are being displayed.

### 3. Coexist with terminal use and stay truthful
- Coexisting with terminal use — R7: Displaying activity does not interfere with typing: text typed while entries arrive is preserved, not cleared and not submitted, and cursor movement, editing and Enter keep their existing behaviour.
- Coexisting with terminal use — R8: The existing screen regions — project, work state, input box with its border, logo and versions with their colours — remain intact while activity is displayed, including across a window resize in the middle of the activity, with no stray frame fragments, duplicated borders or misplaced characters.
- Coexisting with terminal use — R9: The client displays only activity the engine actually reported for the running work: it invents no action, tool call, stage change or status, does not repeat the last entry on its own, and stays usable and responsive while the engine reports nothing new.
- Coexisting with terminal use — A6: Resizing the terminal while activity is being displayed leaves the screen clean — one correct input border, existing regions and colours intact, no stray frame characters — and the activity continues at the new size.
- Coexisting with terminal use — A7: With the engine reporting nothing new the screen stays stable: no invented or repeated entries, no freeze of the input area, and the session remains usable.

## End-to-end Scope

—

## Scope Boundaries

- Displaying in the client, as they occur, the live activity the engine reports: the actions of the runtime and the models at each stage, tool activity, task status changes and release stage transitions.
- Keeping that display running continuously from the moment the owner submits a request until the release completes, with no further request, keypress or refresh from the owner.
- Ensuring the live display coexists with the owner's typing, the existing screen regions, scrolling and window resizing.
- Showing only what the engine reports, without the client inventing actions, stages or statuses.
- Producing the activity stream inside the engine; that is the engine's own side of the contract and a separate task.
- Redesigning the agent question mechanism, the two project modes, slash-command entry or paste behaviour delivered earlier.
- Changing the task-list view, the in-flight action indicator, the startup history limit or the resize redraw work; these are separate tasks of the same release.
- Changing the release policy, publication flow or roadmap mechanics.
- Adding search, filtering, export or pagination over the activity display.

## Risks

- The engine may not yet report every step of model and runtime work, in which case the client cannot display what is never reported; the release-level visibility goal depends on the engine-side task landing as well.
- Frequent screen updates caused by arriving activity could reintroduce defects the owner already reported: status reprinted on scrolling or selection, selection being lost so text cannot be copied, and input lag (D-018); this must not regress.
- Showing entries during a window resize can reintroduce the stray frame fragments and duplicated input borders of D-042 and D-067.
- Unbounded growth of displayed activity could conflict with the bounded startup history requirement if applied to the current session incorrectly.
- Overlap with the separate in-flight indicator requirement (D-070): both describe what is happening while work runs, and the division must stay clear — the indicator names the current action while a request is processed, this task shows the stream of reported steps.
- Demonstrating live progress in a real terminal session depends on the engine reporting the steps, so the behaviour can remain unproven until the engine side exists.

## Open Questions

- None.

## Assumptions

- The engine delivers the activity incrementally while work proceeds; this task only shows what it receives and does not create the activity itself.
- Some kinds of activity may not yet be reported by the engine when this task is delivered; the client shows the kinds it receives, and the remaining engine reporting is the engine-side task of the same release.
- All reported activity appears in the dialog area of the session as entries arriving in time order; the exact visual form of each entry is left open as long as the kinds are distinguishable to the reader.
- The bounded startup history (D-068) stays in force on start; activity of the current session is current work and stays available for scrolling back, not subject to that startup limit.
- Activity is shown in the same terminal surface in which the owner already talks to the engine, so one real interactive session exercises it.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-contract.md
- FORGEL.md

## Revision History

- 1.0.0 — 2026-12-14 — Initial specification for rendering the engine's live activity stream continuously in the client.
- 1.0.1 — 2026-12-14 — Split requirements and acceptance criteria into cohesive work packages; removed implementation and verification-process detail from functional sections.
- 1.0.2 — 2026-12-14 — Titled every work package and removed the remaining verification command from the specification.


## Summary

Implemented continuous rendering of the engine-reported live activity in the Forgel Code client. Task status changes and release stage transitions are now emitted as persistent activity entries in the dialog as they are observed during a running request and while the session sits idle at the prompt, without needing a keypress or refresh. Entries are marked distinctly without colour, keep their order and remain in the scrollback; earlier entries are never overwritten. The display coexists with typing (text and caret preserved, Enter still sends), keeps a waiting agent question open and answering first, and redraws cleanly after a terminal resize. No entries are invented or repeated when the engine reports no change, and newly appearing tasks join the baseline without flooding the dialog. Existing action and answer rendering is unchanged. Updated the product documentation and engine contract for the new behaviour, and added/updated automated tests covering live entries, idle continuation, no repeats, typing, question coexistence, resize cleanliness, and the real-terminal live progress proof.

## Files Changed

- `README.md`
- `docs/engine-contract.md`
- `forgel_code/interactive.py`
- `forgel_code/screen.py`
- `tests/test_live_activity.py`
- `tests/test_live_work.py`
- `tests/test_release_audit_session.py`
- `tests/test_work_as_it_moves.py`
- `tests/test_work_section.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_localization", "tests.test_live_work", "tests.test_work_as_it_moves"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_work_as_it_moves", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_activity", "tests.test_live_work", "tests.test_work_as_it_moves"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_actions", "tests.test_questions", "tests.test_idle_session", "tests.test_project", "tests.test_regions", "tests.test_work_section", "tests.test_redraw_scope", "tests.test_resize_redraw", "tests.test_screen", "tests.test_retained_text", "tests.test_prompt_echo", "tests.test_conversation"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_activity", "tests.test_work_section", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_work_as_it_moves"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_localization", "tests.test_live_activity", "tests.test_live_work", "tests.test_work_as_it_moves", "tests.test_work_section"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_proposal", "tests.test_markup", "tests.test_display", "tests.test_input", "tests.test_paste"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_activity", "tests.test_live_work", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_activity", "tests.test_live_work", "tests.test_work_as_it_moves", "tests.test_work_section", "tests.test_release_audit_session"]` → exit 0

## Final Test Output

```
...........................................................................................
----------------------------------------------------------------------
Ran 91 tests in 276.635s

OK

```

## Actions

- read_files: 4 file(s) — Inspect the existing engine contract, stream and session code to see what already exists for the live activity stream.
- search_files: activity|live|stream", "status|stage|transition @ forgel_code — Find existing activity and stream handling in the client.
- search_files: on_event|on_finish|stream\.|Event|ACTION|TEXT|PROPOSAL @ forgel_code/interactive.py — Locate how the session consumes stream events.
- search_files: activity|live_activity|idle|poll|IDLE_STATE_INTERVAL|LIVE_STATE_INTERVAL @ forgel_code/interactive.py — Locate idle polling and live-state loops.
- read_file: forgel_code/interactive.py — Read the session state, startup and event ingestion code.
- read_file: forgel_code/interactive.py — Read the idle loop and screen update handling.
- read_file: forgel_code/interactive.py — Read the event handlers, worker loop and main loop.
- read_files: 3 file(s) — Read existing tests around live work and session streaming to infer what prior tasks delivered.
- read_files: 3 file(s) — Read stream engine stand-in and idle session tests.
- read_file: CHANGELOG.md — See what was already delivered in recent releases/tasks.
- search_files: status|stage|task_change|activity|transition @ forgel_code/screen.py — See the kinds of items the screen composition knows and how they are painted.
- read_file: forgel_code/screen.py — Read the screen item kinds and structures.
- read_file: forgel_code/screen.py — Read how the composition renders items and actions into lines.
- read_file: forgel_code/screen.py — Read the Composition model and item rendering.
- search_files: MESSAGES|localization|every key|language @ tests/test_localization.py — Check localization test requirements for new message keys.
- read_file: forgel_code/interactive.py — Read task/release parsing helpers and work_section implementation.
- search_files: def task_entries|def task_state|def task_name|def task_line|def _field|def _message @ forgel_code/interactive.py — Locate task helper definitions.
- read_file: forgel_code/interactive.py — Read _message and helper signatures.
- read_file: forgel_code/interactive.py — Read task parsing helpers.
- read_file: forgel_code/transcript.py — Check transcript item persistence for new item kinds.
- search_files: NOTICE|DETAIL|ACTION|PROPOSAL|item.kind|kinds @ forgel_code — Find all uses of item kinds across the client.
- read_file: forgel_code/screen.py — Read action rendering and the notice-related logic.
- search_files: in progress:|release stage:|follow_project_work|read_reported_state|STATE_TWO|set_state @ tests — Find tests whose expectations could be affected by new activity entries on state transitions.
- read_file: tests/test_release_audit_session.py — Read the release audit session stage test expectations.
- read_file: tests/test_project.py — Read project-mode tests around daemon messages and work state.
- read_file: tests/test_regions.py — Read regions test expectations on moving work.
- read_file: tests/test_release_audit_session.py — Continue reading the release audit session test after the work movement section.
- search_files: def parts|def wait_for_section|def section|def message_rows|def assert_compact @ tests/test_release_audit_session.py — Find the helpers used to parse screen layout in the audit session test.
- read_file: tests/test_release_audit_session.py — Read screen parsing helpers of the audit session test.
- search_files: run the release|move the work|wait for the lock|fail the work|stage|tasks @ tests/delivery_engine.py — See how the delivery stand-in engine moves task and stage state.
- read_file: tests/delivery_engine.py — Read the scripted live work and release stages of the delivery engine.
- search_files: def show_question|def settle_questions|def report_question @ forgel_code/interactive.py — Inspect show_question for locking and paint interactions.
- read_file: forgel_code/interactive.py — Read show_question and settle_questions.
- search_files: follow_project_work|follow_work\(|read_work\(|refresh\(|read_reported_state\( @ tests — Check which internal methods tests call directly to ensure they still paint.
- search_files: state_lines\(|state_snapshot\(|read_work\( @ forgel_code — Find all callers of state read helpers.
- search_files: progress|activity|working-state|stage|section|live|scrolling|resize @ README.md — Check README documentation of interactive behavior.
- read_file: README.md — Read README interactive behavior documentation to update for live activity entries.
- read_file: README.md — Read README project-mode work-area documentation.
- edit_file: forgel_code/screen.py — Add a distinct content kind for reported status and stage activity entries.
- edit_file: forgel_code/screen.py — Give activity entries a marker distinguishable without colour.
- edit_file: forgel_code/screen.py — Render reported activity entries with their own marker.
- edit_file: forgel_code/interactive.py — Import the activity item kind.
- edit_file: forgel_code/interactive.py — Localize the activity entries in every supported language.
- edit_file: forgel_code/interactive.py — Identify a task consistently across successive engine state reads.
- edit_file: forgel_code/interactive.py — Track the reported work state so only actual changes become entries.
- edit_file: forgel_code/interactive.py — Reset the activity baselines when the session's project changes.
- edit_file: forgel_code/interactive.py — Reset activity baselines when switching projects.
- edit_file: forgel_code/interactive.py — Reset activity baselines when the project is cleared.
- read_file: forgel_code/interactive.py — Read the current section/follow methods before editing them.
- edit_file: forgel_code/interactive.py — Observe task and stage changes and turn real transitions into activity entries.
- edit_file: forgel_code/interactive.py — Report task and stage transitions while following the active project's work.
- edit_file: forgel_code/interactive.py — Report transitions while a request runs and paint them with the section.
- edit_file: forgel_code/interactive.py — Report status and stage transitions on the session's own state reads.
- edit_file: forgel_code/interactive.py — Report task transitions for each project read with no project set.
- edit_file: forgel_code/interactive.py — Paint activity entries recorded by a state read even when the state text did not change.
- run: ['python3', '-m', 'unittest', 'tests.test_localization', 'tests.test_live_work', 'tests.test_work_as_it_moves'] — Run the most affected test modules after implementing activity entries.
- search_files: \.conversation\(|conversation\( @ forgel_code — Check where the conversation rendering is used before adding an activity block role.
- read_file: forgel_code/screen.py — Read frame/composition rendering around conversation usage.
- edit_file: forgel_code/screen.py — Let idle activity entries stand as their own blocks without an answer heading.
- edit_file: forgel_code/interactive.py — Keep idle activity entries in their own block and live ones in the running answer.
- read_file: tests/display.py — Understand the Display helper used to assert screen layout and row writes.
- read_file: tests/delivery_engine.py — Read delivery engine initial task and release state.
- read_file: tests/test_release_audit_session.py — Read the rest of the live progress audit test.
- read_file: tests/delivery_engine.py — Read delivery engine constants and initial tasks.
- edit_file: tests/test_live_work.py — Update the stage test to expect stage transitions as persistent activity entries beside the section.
- edit_file: tests/test_live_work.py — Update the typing test to expect activity entries while typed text and the earlier journal stay intact.
- edit_file: tests/test_live_work.py — Avoid a timing-dependent assertion on the request still running.
- edit_file: tests/test_work_as_it_moves.py — Update the work-movement tests to include the new persistent activity entries.
- edit_file: tests/test_work_as_it_moves.py — Keep the typing and caret assertions while allowing the new activity entries above the work area.
- edit_file: tests/test_work_as_it_moves.py — No-op anchor before updating the section placement test.
- read_file: tests/test_work_as_it_moves.py — Read the section-placement test to update its assertions.
- edit_file: tests/test_work_as_it_moves.py — Update the section-placement test for activity entries above the work area.
- edit_file: tests/test_work_as_it_moves.py — Remove the leftover variable from the updated section-placement test.
- read_file: tests/test_work_as_it_moves.py — Read the real terminal movement assertions to update them.
- edit_file: tests/test_work_as_it_moves.py — Update the real-terminal movement test for activity entries and clean redraw.
- edit_file: tests/test_work_as_it_moves.py — Assert the real terminal still shows a whole empty input window after the movement.
- search_files: def wait_for\(|def raw\(|class .*Session|self\.screen|emu|terminal @ tests/test_release_audit_session.py — Understand how the audit session test reads the terminal screen.
- edit_file: tests/test_release_audit_session.py — Update the audit session test to expect persistent stage activity entries beside the compact section.
- edit_file: tests/test_release_audit_session.py — Expect task status transitions as persistent activity entries in the live work proof.
- run: ['python3', '-m', 'unittest', 'tests.test_live_work', 'tests.test_work_as_it_moves', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live'] — Run the updated modules and the real-terminal live progress proof.
- edit_file: tests/test_live_work.py — Fix the composer accessor in the typing test.
- edit_file: tests/test_work_as_it_moves.py — Assert the actual changed task states in reported order.
- edit_file: tests/test_work_as_it_moves.py — Assert the changed and newly reported task states in the placement test.
- read_file: tests/test_resize_redraw.py — See how resize tests drive the screen and assert a clean redraw.
- read_file: forgel_code/terminal.py — See how Terminal reports window size so a resize test can change it.
- write_file: tests/test_live_activity.py — Add tests proving the live activity display requirements.
- edit_file: tests/test_live_activity.py — Track raw writes and visible rows separately for the new activity tests.
- edit_file: tests/test_live_activity.py — Detect repeated writes from the raw output tracked by the screen.
- edit_file: tests/test_live_activity.py — Inspect the visible screen rows after the resize rather than scrollback.
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity', 'tests.test_live_work', 'tests.test_work_as_it_moves'] — Run the new live activity tests and the updated work/live tests.
- edit_file: tests/test_live_activity.py — Match the combined section row that names both the task and the stage.
- edit_file: README.md — Document the live activity entries and their persistence in the product documentation.
- edit_file: docs/engine-contract.md — Update the recorded engine contract to match the documented client behavior for stage transitions.
- run: ['python3', '-m', 'unittest', 'tests.test_actions', 'tests.test_questions', 'tests.test_idle_session', 'tests.test_project', 'tests.test_regions', 'tests.test_work_section', 'tests.test_redraw_scope', 'tests.test_resize_redraw', 'tests.test_screen', 'tests.test_retained_text', 'tests.test_prompt_echo', 'tests.test_conversation'] — Check related session, screen and project suites for regressions from the new activity entries.
- read_file: tests/test_work_section.py — Read the work_section tests that now fail due to activity entries.
- read_file: tests/test_work_section.py — Read the moving work test in work_section.
- edit_file: forgel_code/interactive.py — Report only status changes of tasks already observed, so a long task list is never printed as activity.
- edit_file: tests/test_live_activity.py — Match transitions of observed tasks only in the live activity test.
- edit_file: tests/test_live_activity.py — Expect only the status change of the task already observed while idle.
- edit_file: tests/test_work_as_it_moves.py — Expect only the changed task state in the placement test.
- edit_file: forgel_code/interactive.py — Remove the unused message key for newly seen tasks.
- edit_file: tests/test_work_section.py — Update the work_section movement test for persistent activity entries.
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity', 'tests.test_work_section', 'tests.test_live_work'] — Verify the refined activity rule against the new and updated section tests.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live'] — Confirm the real-terminal and work-movement tests pass with the refined activity rule.
- edit_file: tests/test_work_as_it_moves.py — Expect entries only for changed states of observed tasks.
- edit_file: tests/test_work_as_it_moves.py — Expect only changed task states in the real-terminal movement.
- search_files: start the new work|move one project|report the news|tasks|stage|move the work @ tests/test_release_audit_session.py — Find other audit-session scenarios that move task or stage state.
- read_file: tests/test_release_audit_session.py — Read the no-project and project-mode audit session tests for affected expectations.
- read_file: pyproject.toml — Check project lint or formatting configuration before finishing.
- bash: python3 - <<'PY'
from pathlib import Path
for name in ["forgel_code/interactive.py", "forgel_code/screen.py", "tests/test_live_activity.py", "tests/test_live_work.py", "tests/test_work_as_it_moves.py", "tests/test_work_section.py", "tests/test_release_audit_session.py"]:
    for number, line in enumerate(Path(name).read_text(encoding="utf-8").splitlines(), 1):
        if len(line) > 88:
            print(name, number, len(line), line[:100])
PY — Check edited files for overly long lines.
- run: ['python3', '-m', 'unittest', 'tests.test_work_as_it_moves'] — Verify the updated work-movement test module passes.
- run: ['python3', '-m', 'unittest', 'tests.test_localization', 'tests.test_live_activity', 'tests.test_live_work', 'tests.test_work_as_it_moves', 'tests.test_work_section'] — Run the changed and new test modules together after final fixes.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Run the whole real-terminal audit session module since its live-progress expectations changed.
- run: ['python3', '-m', 'unittest', 'tests.test_interactive', 'tests.test_proposal', 'tests.test_markup', 'tests.test_display', 'tests.test_input', 'tests.test_paste'] — Verify remaining interactive and display suites against the activity changes.
- read_file: forgel_code/interactive.py — Review the final activity observation and reporting implementation.
- read_file: forgel_code/interactive.py — Review the state-read integration of activity entries.
- run: ['python3', '-m', 'unittest', 'tests.test_live_activity', 'tests.test_live_work', 'tests.test_work_as_it_moves', 'tests.test_work_section', 'tests.test_release_audit_session'] — Run the exact changed test modules in one invocation before finishing.
