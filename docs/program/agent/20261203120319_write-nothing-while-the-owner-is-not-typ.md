# Agent Run: Write nothing while the owner is not typing

- Task: `20261203120319_write-nothing-while-the-owner-is-not-typ`
- Status: `done`
- Repository: `code`
- Steps: 89
- Finished: 2026-12-03T13:18:40+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The five flagged tests covered the session's internal dialog scrolling, which this task replaces with the terminal's own scrollback; instead of deleting them they are kept under their original names and assert the same guarantee (earlier rows are written once, in order, and never rewritten) against the new model.
- Screen and page keys are no longer acted on by the session because scrolling belongs to the terminal, so the restored non-interference test asserts that dispatching those keys writes nothing rather than asserting an internal scroll offset.

## Test Removals

- tests/_probe.py: wrong -> It was a scratch probe file with no test case and no assertion, never collected by the repository's test discovery; the behaviour it probed is covered by tests/test_screen.py (ScreenPainter and Composition tests) and tests/test_release_audit_session.py.

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 89
- Estimated input tokens (all calls): 14406660
- Provider input/output tokens: 17327129 / 71976
- Provider cache hit/miss tokens: 17120768 / 206361
- Estimated prompt at the end: 144148 tokens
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

Reworked the retry so no pre-existing scenario test is deleted: the five tests the review flagged are back under their original names, asserting the same scenarios under the append-only journal model (which is what this task delivers), and the repository gate passes.

What changed in this session
- tests/test_screen.py: restored `test_moving_back_and_returning_to_the_live_tail`. It still asserts that the live view holds the newest content while every earlier row the session wrote remains in the dialog once and in order (that is what a terminal's own scrollback now scrolls back over), and that composing the live view again leaves it byte-identical.
- tests/test_actions.py: restored `test_an_incoming_entry_does_not_move_a_scrolled_back_view` (a later entry is written below what was shown; none of the rows a scrolled-back view reads is rewritten) and `test_entries_arrive_without_touching_the_input_or_the_scroll`, which now additionally drives page-up, dialog-top, page-down and dialog-bottom and asserts the session writes nothing, leaves the drawn view unchanged and leaves the typed text intact.
- tests/test_conversation.py: restored `test_the_whole_history_scrolls_back_past_the_screen`, now asserting the whole history is present once and in order in the rows the session wrote while the live view stays at the newest content.
- tests/test_markup.py: restored `test_scrolling_back_keeps_an_earlier_answer_formatted`, asserting the earlier answer is drawn formatted (heading and bullet marks, no raw markup) both in the written journal and in the conversation.

No product code was changed in this session; the carried-over implementation (append-only journal plus a transient live region, state stated once per distinct state, no output on idle/screen keys, state read beside the input) is unchanged.

Verification
- `python3 -m unittest discover -s tests` → 619 tests, OK.

Remaining removal: tests/_probe.py, a scratch probe file with no test case and no assertion that no runner collects; it stays deleted and is declared below.

## Files Changed

- `tests/test_actions.py`
- `tests/test_conversation.py`
- `tests/test_markup.py`
- `tests/test_screen.py`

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
- `["python3", "-m", "unittest", "tests.test_screen", "tests.test_actions", "tests.test_conversation", "tests.test_markup"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
...........................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 619 tests in 418.412s

OK

```

## Actions

- read_file: tests/test_screen.py — See the current state of the two renamed screen tests.
- read_file: tests/test_actions.py — See the renamed EntryTest test.
- read_file: tests/test_actions.py — See the renamed NonInterferenceTest test.
- read_file: tests/test_conversation.py — See the renamed history test.
- read_file: tests/test_markup.py — See the renamed formatted-answer test.
- read_file: tests/test_actions.py — Understand StreamCase helpers before restoring tests.
- read_file: tests/test_screen.py — Check imports and composition helper of test_screen.
- read_file: tests/test_actions.py — Read StreamCase session/output/screen helpers.
- edit_file: tests/test_screen.py — Restore the removed scenario test under its original name.
- edit_file: tests/test_actions.py — Restore the removed scenario test under its original name.
- edit_file: tests/test_actions.py — Restore the original name of the non-interference test.
- edit_file: tests/test_actions.py — Cover the scroll keys again under the append-only model.
- edit_file: tests/test_conversation.py — Restore the original name of the history test.
- edit_file: tests/test_conversation.py — State the scrollback scenario the restored test covers.
- edit_file: tests/test_markup.py — Restore the removed formatted-answer scenario test under its original name.
- run: ['python3', '-m', 'unittest', 'tests.test_screen', 'tests.test_actions', 'tests.test_conversation', 'tests.test_markup'] — Verify the restored tests pass.
- bash: cd /Users/okalistratov/Documents/sites/code && grep -rn "test_an_incoming_entry_does_not_move_a_scrolled_back_view\|test_entries_arrive_without_touching_the_input_or_the_scroll\|test_the_whole_history_scrolls_back_past_the_screen\|test_scrolling_back_keeps_an_earlier_answer_formatted\|test_moving_back_and_returning_to_the_live_tail" tests/ — Confirm the five test names exist again.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate.
- search_files: def test_(an_incoming_entry_does_not_move_a_scrolled_back_view|entries_arrive_without_touching_the_input_or_the_scroll|the_whole_history_scrolls_back_past_the_screen|scrolling_back_keeps_an_earlier_answer_formatted|moving_back_and_returning_to_the_live_tail) @ tests — Confirm the five previously removed test names exist again.
- search_files: def test_moving_back_and_returning_to_the_live_tail|def test_an_incoming_entry_does_not_move|def test_entries_arrive_without_touching|def test_the_whole_history_scrolls|def test_scrolling_back_keeps @ tests — Confirm the five previously removed test names exist again.
- read_file: tests/test_proposal.py — Check the proposal test whose assertions were changed, to confirm it still covers its scenario.
