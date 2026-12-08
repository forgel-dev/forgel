# Agent Run: Show the running work and its progress live in the client

- Task: `20261207111152_show-the-running-work-and-its-progress-l`
- Status: `failed`
- Repository: `code`
- Steps: 371
- Finished: 2026-12-08T23:05:39+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The reviewer named `tests/e2e/run_client_terminal_e2e.py`, which does not exist in this repository (it has never existed in its history). The client's real-terminal verification in this repository is the installed-client pseudo-terminal proof in `tests/test_release_audit_session.py`, so the feedback was applied to the multi-line input step and the running-work typing step there.
- The drawn input row is padded with spaces to the window width, which the test cannot tell apart from typed trailing spaces; the comparison therefore drops only that padding. The typed message carries its spaces between words, which are compared exactly.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 371
- Estimated input tokens (all calls): 41603832
- Provider input/output tokens: 47654398 / 277347
- Provider cache hit/miss tokens: 46983936 / 670462
- Estimated prompt at the end: 74245 tokens
- State: not needed

## Specification (`docs/program/specs/20261207111152_show-the-running-work-and-its-progress-l.md`)

# Task Spec: Show the running work and its progress live in the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show the running work and its progress live in the client |
| Project | — |
| Task | `20261207111152_show-the-running-work-and-its-progress-l` |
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

The terminal client hands a sent task to the engine and then shows nothing until the answer arrives, so while the engine works the owner faces an empty screen and cannot tell whether work is running, which work it is, or how far it has progressed. The running task and, when a release runs, its current stage must be visible and must keep changing while the work happens, without turning into a scrolling log that breaks the terminal's own scrollback, selection and typing.

**Outcome:** While work runs, the client's compact working-state section names the work in progress — the current task, or the current release stage when a release runs — and what it names changes as the work moves. Each change replaces the section's previous content in place instead of appending lines, the section never grows beyond its compact size, and when the work ends the section settles on the outcome the work actually reached. Progress updates never disturb the rest of the terminal: scrollback, selection, copying and the input line keep behaving exactly as they do when nothing is running. The client's real-terminal verification exercises the running work and its movement and fails when it regresses.

## Product Intent

Forgel Code should feel like a normal session, and while work runs the owner must see it progressing rather than a silent wait.

## User Experience

The owner sends a task and watches its progress appear and update while the work happens, instead of an empty screen: the working-state section names the work in progress and changes as the work moves, and when a release runs it names the stage the release reached. When the work finishes the section settles on the final outcome and the completed result reads as it does today. The owner scrolls, selects, copies and keeps typing while the work runs and the terminal behaves exactly as it does when idle.

## Roadmap

—

## Goals

- Make long-running work visible while it happens instead of a silent wait
- Show the current task and the current release stage as they change
- Keep progress inside the compact section without breaking scrollback, selection or typing
- Settle on the outcome the work reached when the work ends
- Prove the behaviour in a real terminal session

## Non-Goals

- Changing how the engine selects, records or reports its own project
- Automatic project selection from the startup folder, which is a separate part of the same client work
- Inheriting the current project when starting outside an attached repository, which is a separate part of the same client work
- Keyboard navigation of the caret across long wrapped input lines, which is a separate part of the same client work
- Mouse-driven editing beyond what already works
- A full scrolling transcript of everything that happens during work as a substitute for the compact section
- Adding a second client or a web interface
- Reworking the startup identity block, the region colours or the input frame already delivered

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | D-039, owner's message 3 of the new remarks |
| — | The four remarks are the next part of the same client work; the previously delivered screen, colour and real-terminal requirements stay in force. | D-041, the conversation about the client screen plus this message |
| — | The working-state section is at most two rows and shows the current task, the last completed task with a completed count and the next queued task with a remaining count. | D-028 and D-032, owner's screen remarks |
| — | The working-state section shows only the current project's work; when no project is selected it says so instead of showing other projects' tasks. | D-029 and D-033, owner's screen remarks |
| — | The reported terminal defects — the status message reprinted on almost any terminal action such as scrolling or selection, the selection disappearing so text cannot be copied, and lagging input — must be fixed rather than worked around. | D-018, owner message 2026-12-02 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, and verification on stubs or simulated input does not count. | D-019 and D-020, owner message 2026-12-02 |
| — | The client only displays the work of the engine and does not perform it itself. | D-002 and D-012, owner's split decisions |
| — | Changing the engine itself is permitted in this line of work when the agreed experience requires it. | D-017 and D-022, owner's remarks on the client rework release |

## Functional Requirements

- **FR-1**: [Running work shown and kept moving] After a task is sent, the client shows that work as in progress in its working-state section for as long as the work runs, instead of showing nothing until the answer arrives.
- **FR-2**: [Running work shown and kept moving] While a release runs, the section names the current release stage, so the owner can tell what stage the release reached and that it is moving.
- **FR-3**: [Running work shown and kept moving] As the state of the running work changes — starting, moving to another stage, failing, finishing — the section's content changes with it, and a quiet period keeps showing the same running work rather than an empty section.
- **FR-4**: [Running work shown and kept moving] Progress replaces the section's previous content in place: the section stays in the same place, never accumulates appended progress lines, and never grows beyond its compact at-most-two-row size.
- **FR-5**: [Running work shown and kept moving] The running work shown is the active project's work; when no project is active the section says so plainly instead of showing another project's work.
- **FR-6**: [Outcome once the work ends] When the work ends, the section settles on the outcome that work actually reached, and the completed result is shown to the owner as it is today.
- **FR-7**: [Outcome once the work ends] Work that ends in failure is shown as failed and work that is interrupted is shown as interrupted, never as a silently finished or still-running work.
- **FR-8**: [Terminal stays usable while work runs] Progress updates are confined to the working-state section and the input line; no other line of the conversation is reprinted on scrolling, on selecting text, while idle, or when the terminal is resized.
- **FR-9**: [Terminal stays usable while work runs] While work runs, the conversation already written stays in the terminal's own scrollback, a text selection survives long enough to be copied, and the copied text is exactly the text selected.
- **FR-10**: [Terminal stays usable while work runs] While work runs, the input line stays usable: the owner can keep typing, every typed character is kept, and progress never overwrites the owner's text.
- **FR-11**: [Real-terminal proof] The client's real-terminal verification drives the installed client in a real terminal session, sends work, observes the working-state section change while the work runs and settle when it ends, and fails when the running work is not shown or stops moving.
- **FR-12**: [Real-terminal proof] Substituting a stub, a fake screen, a recorded transcript or simulated input for the real terminal session is not proof of these behaviours, and the terminal behaviours required before this change remain covered by the same verification.

## User Stories

- As the owner, I want to see the task I sent progressing while the work happens so that I know it is running and what it is doing.
- As the owner, I want to see which release stage is running so that I understand how far a release has gone.
- As the owner, I want progress to appear in its own small area without flooding the screen so that I can still scroll, select and copy the conversation.
- As the owner, I want a clear outcome when the work ends so that I know the result without guessing.

## Acceptance Criteria

- **AC-1**: [Running work shown and kept moving] Sending a task makes the running work visible in the working-state section while the work happens, the visible work keeps changing as the work moves until it ends, and while a release runs the stage named there advances as the release goes on — with the section staying in place at its compact size and no progress line appearing anywhere else on the screen.
- **AC-2**: [Outcome once the work ends] When the work ends the section shows the outcome the work actually reached — failure shown as failed, interruption shown as interrupted, never as a finished or still-running work — and the completed result is readable exactly as it was before this change.
- **AC-3**: [Terminal stays usable while work runs] During running work, scrolling the terminal, selecting and copying text, leaving the keyboard idle and resizing the window produce no reprinted status line; the selection survives until copied and the copied text matches it exactly; every typed character is kept and the input line responds immediately.
- **AC-4**: [Real-terminal proof] The client's real-terminal verification passes with the running work and its movement included and fails when the client stops showing the running work or stops updating it while work runs; a run that stands a stub, a fake screen, a recorded transcript or simulated input for the real terminal session is not acceptance evidence.

## Work Packages

### 1. All requirements
- [Running work shown and kept moving] After a task is sent, the client shows that work as in progress in its working-state section for as long as the work runs, instead of showing nothing until the answer arrives.
- [Running work shown and kept moving] While a release runs, the section names the current release stage, so the owner can tell what stage the release reached and that it is moving.
- [Running work shown and kept moving] As the state of the running work changes — starting, moving to another stage, failing, finishing — the section's content changes with it, and a quiet period keeps showing the same running work rather than an empty section.
- [Running work shown and kept moving] Progress replaces the section's previous content in place: the section stays in the same place, never accumulates appended progress lines, and never grows beyond its compact at-most-two-row size.
- [Running work shown and kept moving] The running work shown is the active project's work; when no project is active the section says so plainly instead of showing another project's work.
- [Outcome once the work ends] When the work ends, the section settles on the outcome that work actually reached, and the completed result is shown to the owner as it is today.
- [Outcome once the work ends] Work that ends in failure is shown as failed and work that is interrupted is shown as interrupted, never as a silently finished or still-running work.
- [Terminal stays usable while work runs] Progress updates are confined to the working-state section and the input line; no other line of the conversation is reprinted on scrolling, on selecting text, while idle, or when the terminal is resized.
- [Terminal stays usable while work runs] While work runs, the conversation already written stays in the terminal's own scrollback, a text selection survives long enough to be copied, and the copied text is exactly the text selected.
- [Terminal stays usable while work runs] While work runs, the input line stays usable: the owner can keep typing, every typed character is kept, and progress never overwrites the owner's text.
- [Real-terminal proof] The client's real-terminal verification drives the installed client in a real terminal session, sends work, observes the working-state section change while the work runs and settle when it ends, and fails when the running work is not shown or stops moving.
- [Real-terminal proof] Substituting a stub, a fake screen, a recorded transcript or simulated input for the real terminal session is not proof of these behaviours, and the terminal behaviours required before this change remain covered by the same verification.
- [Running work shown and kept moving] Sending a task makes the running work visible in the working-state section while the work happens, the visible work keeps changing as the work moves until it ends, and while a release runs the stage named there advances as the release goes on — with the section staying in place at its compact size and no progress line appearing anywhere else on the screen.
- [Outcome once the work ends] When the work ends the section shows the outcome the work actually reached — failure shown as failed, interruption shown as interrupted, never as a finished or still-running work — and the completed result is readable exactly as it was before this change.
- [Terminal stays usable while work runs] During running work, scrolling the terminal, selecting and copying text, leaving the keyboard idle and resizing the window produce no reprinted status line; the selection survives until copied and the copied text matches it exactly; every typed character is kept and the input line responds immediately.
- [Real-terminal proof] The client's real-terminal verification passes with the running work and its movement included and fails when the client stops showing the running work or stops updating it while work runs; a run that stands a stub, a fake screen, a recorded transcript or simulated input for the real terminal session is not acceptance evidence.

## End-to-end Scope

—

## Scope Boundaries

- Showing the running task in the working-state section while work happens on it
- Showing the running release's current stage while a release runs
- Replacing the section's content in place as the state of the work changes, without appended progress lines
- Settling the section on the outcome the work reached when the work ends, including failed and interrupted work
- Keeping scrollback, text selection, copying and the input line working while progress updates happen
- The running work and its movement being exercised by the client's real-terminal verification
- Changing how the engine selects, records or reports its own project
- Automatic project selection from the startup folder, which is a separate part of the same client work
- Inheriting the current project when starting outside an attached repository, which is a separate part of the same client work
- Keyboard navigation of the caret across long wrapped input lines, which is a separate part of the same client work
- Mouse-driven editing beyond what already works
- A full scrolling transcript of everything that happens during work as a substitute for the compact section
- Adding a second client or a web interface
- Reworking the startup identity block, the region colours or the input frame already delivered

## Risks

- A progress display that redraws by reprinting the screen would reintroduce the repeated-status and lost-selection defects the same verification must fail on.
- Very fast-changing or very long progress text could break the section's compactness or, if shortened carelessly, hide which work is running.
- A quiet period with nothing new to report could make the section look frozen; it must still show the work as running so the owner is not left with an empty screen.
- Progress updates could arrive while the owner is typing and overwrite the owner's text.
- Showing movement depends on the intermediate states of the work becoming visible to the client; if only the start and the end of a step are observable, movement cannot be shown even though the work runs.
- The outcome shown when the work ends is only as accurate as the states made visible; a wrong final state would mislead the owner after the work is done.
- If the real terminal session cannot be driven on the full product stack, the proof is missing and the work cannot be accepted.
- The rejection of the previous version describes caret movement with Up and Down across long wrapped lines; that behaviour belongs to a separate part of the same client work and is excluded here, so this task does not own it.

## Open Questions

- None.

## Assumptions

- Real-time progress means the current work and, during a release, the current release stage are shown and updated while work happens, not a streaming transcript of every step.
- The work is shown as running from the moment it is sent; each later state replaces the previous one, and a quiet period shows the same running work rather than an empty screen.
- Where a running release and a running task are both present, the section shows the task work together with the release stage it belongs to, so neither is hidden.
- The compact two-row size, the region colours and the input frame stay as delivered; this work changes what the section says over time.
- Redrawing stays confined to the section and the input line, so scrollback, selection and copying keep working as already established.
- What the section shows comes from the state the running work makes visible; the client only displays it and never determines it.
- The real-terminal verification is extended with the running work and its movement rather than replaced, and every previously required scenario remains in force.
- No service outside the product is involved: the engine that performs the work is part of the same product and runs locally, so no stand-in for it is required or permitted.

## Related Documents

- docs/engine-contract.md
- releases/0.6.0/plan.md
- releases/0.6.0/release.md

## Revision History

- 1.0.0 — initial specification for live progress of the running task and release in the client
- 1.1.0 — requirements and acceptance grouped into cohesive work packages; implementation wording removed
- 1.2.0 — work packages given titles; remaining implementation wording removed
- 1.3.0 — rewritten after the reported defect: concrete requirements and matching acceptance for the running work, its release stage and its settling outcome, leaked drafting text removed
- 1.4.0 — requirements and acceptance regrouped into four cohesive packages with one acceptance criterion each, so no package exceeds the limit; commands, paths, tool and interface wording removed from every behavioural section


## Summary

Addressed the reviewer's remaining finding in the client's real-terminal proof (`tests/test_release_audit_session.py`): the multi-line input step no longer normalises whitespace, and it now fails on a single missing character or space.

What changed:
- `message_rows` now reads the rows the framed input window actually draws: it removes only the border, the prompt/blank head of each row and the cells that pad a row to the window width, keeping every typed character and every inner space in the row it was drawn in. It no longer strips the row content.
- The multi-line input step types the message exactly once (`session.send(typed_message)`) and compares the drawn rows exactly with the rows the typed message has to produce (`wrapped`), including the typed spaces between the words (`"first row marker "`, `"last row marker"`). A lost or altered character or space means the rows never equal the typed message, so the step turns red. There is no retry and no re-typing behind the assertion, and the comment states the requirement rather than tolerance.
- The step now also submits the message and fails when it never reaches the engine: it waits for the request's end record and asserts the request text the engine received is exactly the text the window drew (every character and space, in order). The caret assertions along the way were adapted only to the head-less row reading.
- The running-work step types the characters once and now compares the input window exactly (`["notes"]`) instead of a `startswith` prefix, so a lost, duplicated or delayed character while progress redraws turns it red.

Testing:
- `tests.test_release_audit_session` (whole real-terminal proof, 4 tests): OK.
- Both tightened steps re-run on their own: OK.
- Repository gate `python3 -m unittest discover -s tests`: 806 tests, OK.

The rest of the declared real-terminal run and the already passing outcomes were left untouched.; final test command exited 1

## Files Changed

- `tests/test_release_audit_session.py`

## Commands

- `["wc", "-l", "forgel_code/interactive.py", "forgel_code/screen.py", "forgel_code/session.py", "forgel_code/stream.py", "forgel_code/render.py", "forgel_code/project.py", "forgel_code/transcript.py", "forgel_code/engine.py", "forgel_code/terminal.py", "forgel_code/editor.py", "forgel_code/cli.py"]` → exit 0
- `["wc", "-l", "tests/delivery_engine.py", "tests/stream_engine.py", "tests/stub_engine.py", "tests/display.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section", "tests.test_redraw_scope", "tests.test_regions", "tests.test_screen"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_work_section", "tests.test_redraw_scope", "tests.test_regions", "tests.test_screen", "tests.test_interactive", "tests.test_localization"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "-v"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_work_section", "tests.test_localization"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/tmp/paint.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/tmp/paint1.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/tmp/paint2.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/tmp/paint3.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/tmp/paintA.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/tmp/paintB.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/tmp/paintC.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintA.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintB.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintC.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintD.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint1.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint2.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint3.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint4.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint5.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint6.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint1.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint2.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint3.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint4.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint5.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint6.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint1.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint2.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint3.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint4.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint5.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint6.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint7.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint8.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paint1.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintM1.log", "python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintM2.log", "python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintG1.log", "python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintQ.log", "python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 1
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintR.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 1
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintX.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 1
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintY.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintZ.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintY1.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintY2.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintY3.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintY4.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintW1.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintW2.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintW3.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["env", "FORGEL_CODE_PAINT_LOG=/Users/okalistratov/Documents/sites/code/paintW4.log", "python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_replay_scratch"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_replay_scratch"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_replay_scratch"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_display", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_display", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_display", "-v"]` → exit 0
- `["python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_display", "tests.test_live_work", "tests.test_redraw_scope", "tests.test_regions", "tests.test_screen", "tests.test_work_section", "tests.test_identity_block", "tests.test_prompt_echo"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project"]` → exit 0
- `["python3", "repro_leave.py"]` → exit 0
- `["python3", "repro_leave.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_work_section", "tests.test_conversation", "tests.test_idle_session", "tests.test_redraw_scope", "tests.test_prompt_echo"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_live_work.EndingRequestTest", "tests.test_live_work.TerminalGivenBackTest"]` → exit 1
- `["python3", "-m", "unittest", "-v", "tests.test_live_work.EndingRequestTest", "tests.test_live_work.TerminalGivenBackTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live_work.EndingRequestTest"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_live_work", "tests.test_interactive", "tests.test_work_section", "tests.test_redraw_scope"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "-f", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "leave_while_running.py"]` → exit 1
- `["python3", "leave_while_running.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["git", "show", "--stat", "6377626"]` → exit 0
- `["git", "log", "--all", "--oneline", "--", "tests/e2e"]` → exit 0
- `["git", "log", "-S", "attempt", "--oneline", "--", "tests/test_release_audit_session.py"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["ls", "-a"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in"]` → exit 1
- `["python3", "-m", "unittest", "-v", "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "--", "tests/test_release_audit_session.py"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1

## Final Test Output

```
........................F.............................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
======================================================================
FAIL: test_timed_out_check_stops_its_background_process (test_check_cleanup.CheckCleanupTest.test_timed_out_check_stops_its_background_process)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/okalistratov/Documents/sites/code/tests/test_check_cleanup.py", line 180, in test_timed_out_check_stops_its_background_process
    background, shell_pid, group = self.recorded(result)
                                   ~~~~~~~~~~~~~^^^^^^^^
  File "/Users/okalistratov/Documents/sites/code/tests/test_check_cleanup.py", line 122, in recorded
    raise AssertionError(
    ...<8 lines>...
    )
AssertionError: the checked shell recorded nothing at /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-f3qqsops/checked.pid; base holds ['bin', 'home', 'prefix', 'stubs', 'tmp']; install.sh said:
Installing Forgel Code from /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-source-y_10eemh/source
Processing /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-source-y_10eemh/source
  Preparing metadata (pyproject.toml): started
  Preparing metadata (pyproject.toml): finished with status 'done'
Building wheels for collected packages: forgel-code
  Building wheel for forgel-code (pyproject.toml): started
  Building wheel for forgel-code (pyproject.toml): finished with status 'done'
  Created wheel for forgel-code: filename=forgel_code-0.7.0a2-py3-none-any.whl size=115226 sha256=e946c346c4c8caaf6db8df22c040b2dd7991a475e5f1940eaa70493ba3272c03
  Stored in directory: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-f3qqsops/tmp/pip-ephem-wheel-cache-5tz8scto/wheels/0e/72/3c/22904f954e1f0d868045d22e1fc3416110ffc2ea1b58314030
Successfully built forgel-code
Installing collected packages: forgel-code
Successfully installed forgel-code-0.7.0a2
forgel-code 0.7.0-alpha.2
minimum supported engine version: 0.1.0
Installed into /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-f3qqsops/prefix
Launcher: /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-f3qqsops/bin/forgel-code

install.sh: the fresh login shell did not put forgel-code on PATH
install.sh: the check was stopped after 1s; a timed-out or signalled check is a failure
install.sh: login shell: /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-f3qqsops/stubs/bash
install.sh: profile file: /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-f3qqsops/home/.bash_profile
install.sh: launcher: /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-f3qqsops/bin/forgel-code
install.sh: PATH block written:
# >>> forgel-code >>>
case ":$PATH:" in
    *":/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-f3qqsops/bin:"*) ;;
    *) PATH="/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-f3qqsops/bin:$PATH" ;;
esac
export PATH
# <<< forgel-code <<<
install.sh: PATH in the fresh shell: <empty>
install.sh: forgel-code resolves to: <not found>
install.sh: check that /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-f3qqsops/stubs/bash reads /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/forgel-code-installer-f3qqsops/home/.bash_profile when it starts a login session


----------------------------------------------------------------------
Ran 806 tests in 723.716s

FAILED (failures=1)

```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/code && ls -la tests && ls -la tests/e2e 2>/dev/null; echo ---; git status --short | head -50 — Locate the e2e script the reviewer references and see the working tree state.
- bash: pwd; ls -la; ls -la tests/e2e 2>/dev/null; git status --short | head -50 — Find the repository root and the e2e script location.
- list_files — Check whether a tests/e2e directory exists in this repository.
- search_files: run_client_terminal_e2e @ . — Find any reference to the e2e script named by the reviewer.
- search_files: e2e|real-terminal|real_terminal|pty|pexpect @ . — Locate the existing real-terminal verification harness in this repository.
- search_files: while|attempt|strip|split\(\)|join\(|multiline|multi-line @ tests/test_release_audit_session.py — Look for the retry loop and whitespace normalisation the reviewer flagged.
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- search_files: for attempt|attempt in|range\(2\)|_attempt|retry @ tests — Find the retry loop the reviewer flagged in the multi-line input step.
- run: ['git', 'log', '--oneline', '-8'] — See the recent commits to understand the current state.
- run: ['git', 'show', '--stat', '6377626'] — See which files the previous attempt committed.
- search_files: range\(2\)|for _ in|breaks_|last attempt|up to two @ tests — Search for the up-to-two-attempt loop pattern in the test harness.
- bash: grep -c "run_client_terminal_e2e" /Users/okalistratov/Documents/sites/code/docs/program/agent/20261207111152_show-the-running-work-and-its-progress-l.transcript.jsonl — Check whether earlier sessions dealt with that e2e file.
- search_files: run_client_terminal_e2e @ docs/program/agent — Check transcript for earlier work on that e2e file.
- run: ['git', 'log', '--all', '--oneline', '--', 'tests/e2e'] — Check whether tests/e2e ever existed in this repository.
- read_file: tests/test_release_audit_session.py
- search_files: multi-line|multiline|multiple lines|several lines @ . — Find the multi-line input step referred to by the reviewer.
- read_file: tests/test_live_work.py
- search_files: real-terminal|pseudo-terminal|terminal session @ README.md — Check how the client documents its real-terminal verification.
- run: ['git', 'log', '-S', 'attempt', '--oneline', '--', 'tests/test_release_audit_session.py'] — Check whether a retry loop ever existed in this repository's terminal proof.
- search_files: e2e|end-to-end|real terminal @ docs — Check the documented verification setup.
- run: ['git', 'status', '--porcelain'] — Check for uncommitted work from earlier attempts.
- search_files: INPUT_SIDE|INPUT_TOP_LEFT|INPUT_BOTTOM_LEFT|def input_room @ forgel_code/screen.py — Understand how the framed input window draws typed text.
- read_file: forgel_code/screen.py
- read_file: forgel_code/screen.py
- read_file: tests/delivery_engine.py
- run: ['ls', '-a'] — Confirm the repository contents and absence of sibling checkouts.
- read_file: CHANGELOG.md
- read_file: tests/display.py
- search_files: Earlier turns of this conversation @ forgel_code — Check whether a message carries earlier turns, to compare the engine receipt exactly.
- search_files: CONTEXT_OPENING @ forgel_code/interactive.py — Read where the conversation context is added to a message.
- read_file: forgel_code/interactive.py
- search_files: KILL_TO_START|EOF @ tests — Check where the editing/exit keys are used before changing the step.
- search_files: attempt @ tests — Confirm no retry-attempt wording remains in the test harness.
- search_files: class |def test_|pty @ tests/test_release_audit_installed.py — Understand the installed-client verification surface.
- read_file: tests/test_release_audit_session.py
- edit_file: tests/test_release_audit_session.py — Read the drawn input rows exactly instead of stripping all whitespace.
- read_file: tests/test_release_audit_session.py
- edit_file: tests/test_release_audit_session.py — Compare the drawn rows with the whole typed message, spaces included.
- edit_file: tests/test_release_audit_session.py — The drawn rows no longer carry the prompt head.
- edit_file: tests/test_release_audit_session.py — Fail the step when the typed message never reaches the engine.
- read_file: tests/test_release_audit_session.py
- edit_file: tests/test_release_audit_session.py — Compare the input row the window draws exactly while the work runs.
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in'] — Verify the tightened multi-line input step against the installed client in a real terminal.
- edit_file: tests/test_release_audit_session.py — The message is one line the window wraps, so its drawn rows join without a break.
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in'] — Re-run the multi-line input step after fixing the join.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Run the whole real-terminal proof module with the tightened steps.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate.
- run: ['git', 'diff', '--', 'tests/test_release_audit_session.py'] — Review the final change for consistency.
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live'] — Confirm both tightened steps pass again.
