# Task Spec: Keep the work-state area and its selection intact on the real terminal

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep the work-state area and its selection intact on the real terminal |
| Project | — |
| Task | `20270101171659_keep-the-work-state-area-and-its-selecti` |
| Plan | `20270101144603_engine-owned-runtime-settings-and-config` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T17:17:01+00:00 |
| Source | Plan `20270101144603_engine-owned-runtime-settings-and-config` |
| Author | Forgel requirements writer |

## Research

—

## Overview

On the real terminal the work-state presentation the client draws around the input window — the compact working-state rows above it and the two lines directly below it naming the current project, the release with its stage and task counts, and the task being worked on with its stage — does not survive real session activity. While work and answers arrive, parts of that area that did not change are drawn or erased again, so the area is disturbed and a pointer selection made over it disappears before it can be copied. The declared real-terminal check of the work-state area and its selection failed.

**Outcome:** On the real terminal the work-state area stays intact and readable at every moment of a session while work and answers arrive; it changes only in its own rows and only when what it shows changes; a pointer selection made over it stays owned by the terminal, unchanged, and the terminal's copy action yields exactly the selected text; and the declared real-terminal check that proves this passes and fails when the behaviour regresses.

## Product Intent

Forgel Code is the real interactive terminal client of the Forgel engine (D-008, D-009, D-012): the owner works in a real terminal window and must be able to read the current project, release and task with their stages and counts continuously, and to select and copy what the screen shows while the engine works. The owner reported that the client's own drawing destroyed selections so text could not be copied (D-018), and the two-line work-state block under the input window is part of the delivered screen (D-158, D-159).

## User Experience

The owner opens Forgel Code in a real terminal window. Above the input window the compact work-state rows name the task in progress, the last completed task and the next queued task with their counts; directly below the input window two lines name the current project, the release with its stage and finished and total task counts, and the task being worked on with its concrete stage. While the owner types, while a request is in flight, while actions start and settle, while an answer streams in and while the work it shows moves on, those rows stay where they are, keep stating the latest the engine reported, never blank out, duplicate, jump or write over each other, and never write over a neighbouring part of the screen. The owner drags the pointer over them, releases, moves the pointer elsewhere and invokes the terminal's copy action: the text is still selected and what was copied is exactly what was selected. When the work moves on, the rows change in place and nothing else on the screen moves.

## Roadmap

—

## Goals

- The owner reads the current project, the release with its stage and task counts, and the task being worked on with its stage continuously on the real terminal, without the area blanking, moving, duplicating or being written over.
- The work-state area changes only in its own rows and only when what it shows changes, so nothing else on the screen, the typed text or the caret moves when the work moves on.
- A pointer selection over the work-state area stays selected and the terminal copies exactly the selected text while work and answers arrive in the session.
- The declared real-terminal check that proves the area and its selection passes in a real terminal window and fails when the behaviour regresses.

## Non-Goals

- Changing what the work-state rows and the two lines display, their wording, their language, or the engine's reporting; the engine is not changed.
- New screen regions, colours, logo, history bound, commands or command surface.
- Fixing occasional false masking in the client's display-side redaction (D-170).
- Providing a selection or clipboard mechanism of its own inside the client; the terminal's own selection and copy are what must work.
- Any duration or time budget or limit in requirements, acceptance criteria, checks or gates, including for the real-terminal run or the reset of state between its scenarios.
- Documentation work: no documentation requirement or documentation check belongs to this task, and no automated check may read documentation.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client's reported terminal defects — a reprinted status message on scrolling or selection, a selection that disappears so text cannot be copied, and input lag — must be fixed rather than worked around. | D-018 (owner message, 2026-12-02) |
| — | Real-terminal end-to-end verification covering typing, commands, scrolling, selection and copying is mandatory, and verification on stubs or simulated input does not count. | D-019, D-020, D-051, D-071 |
| — | Startup must not print the whole completed-task history; a dedicated section of at most two rows shows the current task, the last completed task with its count and the next queued task with its count, only for the current project, and says so plainly when no project is selected. | D-028, D-029, D-032, D-033 |
| — | The screen's regions are visibly distinct by colour and the input window has a border. | D-031, D-035 |
| — | The client shows current progress of task and release work in real time without the owner asking. | D-039, D-066 |
| — | The current project, current release and current task are shown in a separate block of two lines directly below the input window, updating in real time; the task line shows the task's concrete stage and the release line every stage with total and finished task counts. | D-158, D-159 |
| — | Every end-to-end scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122, D-142 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review. | D-123, D-143 |
| — | No hard limit or retry counter that interrupts the development loop may be introduced. | D-085 |
| — | No duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, checks, gates or behaviour; all duration protection is already covered by the engine's liveness protection. | Owner's replan request, 2026-12-31, item 3 (cited as the owner's replan request until the decision-recording task of this release records it as a product decision) |
| — | The already delivered real-terminal configuration proof is not reworked for duration, and no requirement, acceptance criterion, task or audit rule may require the real-terminal run or the state reset to fit a duration budget. | Owner's replan request, 2026-12-31, item 2 |

## Functional Requirements

- **FR-1**: [Area intact] R1: Throughout a session the work-state presentation around the input window stays intact: the compact working-state rows keep their own rows above the input window and the two lines keep standing directly below the input window, in the count and shape they are drawn with today, at every moment — before the first report from the engine, while idle, while the owner types and moves the caret, while a request is in flight and its progress message updates, while actions start and settle, while an answer streams in and while the work it shows moves on. No row of it is missing, blank, duplicated, displaced, written over by a neighbouring part of the screen, or writing over one.
- **FR-2**: [Area intact] R2: The area keeps stating the latest the engine reported: the working-state rows name the task in progress, the last completed task and the next queued task with their counts; the two lines name the selected project, the current release with its stage and finished and total task counts, and the task being worked on with its concrete stage; where no project is selected or nothing is under way the area says so plainly; no other project's work appears; and a value the engine no longer reports is not kept on the screen.
- **FR-3**: [Area intact] R3: The area stays readable at every supported terminal window size: its rows keep their count and place, are shortened at the edge of the display instead of wrapping or spilling into neighbouring rows, and remain drawn in the area's own colour so they are distinguishable from the other parts of the screen.
- **FR-4**: [Only what changed] R4: When the work state changes, the change is drawn in place in the rows of the work-state area alone: no other row of the screen is written or erased, the input window and the caret keep their places, no row is added to the part drawn beside the input window, and the screen does not scroll.
- **FR-5**: [Only what changed] R5: When something else on the screen changes while the work-state rows' content stays the same — text being typed, caret movement, the in-flight progress message, running or settled actions, a pending question, suggested entries, a waiting message, an answer being written — the work-state rows are neither written nor erased, neither by being drawn again with the same content nor by an erase that reaches them.
- **FR-6**: [Only what changed] R6: When nothing the owner can see has changed, the session writes nothing at all to the terminal: an idle session produces no drawing, a report from the engine that changes nothing draws nothing, and a window that kept its size is not laid out again.
- **FR-7**: [Selection and copy] R7: A selection made with the terminal's own pointer over the work-state rows stays owned by the terminal and holds exactly the text that was selected after the pointer is released and moved elsewhere on the screen, and after session activity that leaves those rows' content unchanged — typing and caret movement, progress message updates, actions starting and settling, engine reports that change nothing, and answers arriving in the conversation above. The terminal's copy action yields exactly the selected text.
- **FR-8**: [Selection and copy] R8: The session never switches the terminal to a separate screen and, except at the single moment it opens its first screen with the restored history, never clears the screen; it never writes or erases a row whose content did not change; and selecting and copying leave the screen as it was.
- **FR-9**: [Selection and copy] R9: A selection over conversation text above the work-state area stays as it was while the work-state area updates in place, and the work-state area stays selectable while a request is in flight.
- **FR-10**: [No regressions and proof] R10: The delivered client behaviour around the work-state area stays in force: the area following the work as it moves, distinct colours per region with a framed input window, a bounded first screen, clean drawing after a window resize, responsive typing, and no status message reprinted when the owner scrolls or selects.
- **FR-11**: [No regressions and proof] R11: The declared real-terminal end-to-end run proves the work-state area and its selection on a real terminal window with a real pointer and the terminal's own selection and copy, and fails when the behaviour regresses; no existing check is removed, skipped or weakened, and an expectation that changes only because drawing changed is brought into line without weakening its other checks.
- **FR-12**: [No regressions and proof] R12: No duration or time budget or limit is introduced anywhere in this task's requirements, acceptance criteria, checks or gates, including for the real-terminal run or the reset of state between its scenarios; the reset of state between scenarios stays complete, with a cost proportionate to the goal it serves.

## User Stories

- As the owner, I want the two lines under my input window to keep showing the project, release and task with their stages and counts while the engine works, so that I always see where the work stands.
- As the owner, I want to drag-select text in the work-state area and copy it while answers are arriving, so that I can quote it without the selection vanishing.
- As the owner, I want the area to change only its own rows when the work moves on, so that the rest of the screen, my typed text and my selection stay as they were.
- As the maintainer, I want a real-terminal check that fails when the area or its selection breaks, so that the defect fixed under D-018 never returns silently.

## Acceptance Criteria

- **AC-1**: [Area intact] A1: Under the repository's unit checks, in every exercised condition (session before the first engine report, idle, typing and caret movement, request in flight with its progress message, actions running and settling, an answer streaming, work state moving on, small and large window sizes, no project selected, nothing under way), the working-state rows and the two lines under the input window are present in their own rows and state the project, release, stage, counts and task stage the engine reported, or the plain statement that no project or no work is shown.
- **AC-2**: [Area intact] A2: Under the repository's unit checks, the area's rows appear in the area's own colour, stay within the edge of the display at each exercised size, and neither write over one another nor are replaced by a neighbouring part of the screen.
- **AC-3**: [Only what changed] A3: Under the repository's unit checks, a change confined to the work-state rows writes only those rows: no write or erase reaches any other row, the input frame and the caret keep their places, and the screen does not scroll.
- **AC-4**: [Only what changed] A4: Under the repository's unit checks, a change in any other part drawn beside the input window leaves unchanged work-state rows untouched, and a report from the engine that changes nothing and an idle session produce no drawing at all.
- **AC-5**: [Selection and copy] A5: In the declared real-terminal run, with a real pointer drag over the work-state rows, a pointer move elsewhere and the terminal's own copy action, the terminal still owns the selection, the selected text is unchanged, and what was copied equals what was selected.
- **AC-6**: [Selection and copy] A6: In the declared real-terminal run, the work-state rows stay intact and readable while work arrives and moves on, and selecting and copying leave the screen as it was.
- **AC-7**: [Selection and copy] A7: Under the repository's unit checks, no screen clear and no switch to a separate screen occurs while answers arrive and the work-state area updates, and no row whose content did not change is written or erased.
- **AC-8**: [No regressions and proof] A8: The repository's unit checks and the declared real-terminal end-to-end scenarios touched by this change pass, with no check removed, skipped or weakened.
- **AC-9**: [No regressions and proof] A9: Review finds no requirement, acceptance criterion, check or gate of this change that sets a duration or time limit for the real-terminal run or for the reset of state between its scenarios.

## Work Packages

### 1. The work-state area stays intact, readable and up to date
- [Area intact] R1: Throughout a session the work-state presentation around the input window stays intact: the compact working-state rows keep their own rows above the input window and the two lines keep standing directly below the input window, in the count and shape they are drawn with today, at every moment — before the first report from the engine, while idle, while the owner types and moves the caret, while a request is in flight and its progress message updates, while actions start and settle, while an answer streams in and while the work it shows moves on. No row of it is missing, blank, duplicated, displaced, written over by a neighbouring part of the screen, or writing over one.
- [Area intact] R2: The area keeps stating the latest the engine reported: the working-state rows name the task in progress, the last completed task and the next queued task with their counts; the two lines name the selected project, the current release with its stage and finished and total task counts, and the task being worked on with its concrete stage; where no project is selected or nothing is under way the area says so plainly; no other project's work appears; and a value the engine no longer reports is not kept on the screen.
- [Area intact] R3: The area stays readable at every supported terminal window size: its rows keep their count and place, are shortened at the edge of the display instead of wrapping or spilling into neighbouring rows, and remain drawn in the area's own colour so they are distinguishable from the other parts of the screen.
- [Area intact] A1: Under the repository's unit checks, in every exercised condition (session before the first engine report, idle, typing and caret movement, request in flight with its progress message, actions running and settling, an answer streaming, work state moving on, small and large window sizes, no project selected, nothing under way), the working-state rows and the two lines under the input window are present in their own rows and state the project, release, stage, counts and task stage the engine reported, or the plain statement that no project or no work is shown.
- [Area intact] A2: Under the repository's unit checks, the area's rows appear in the area's own colour, stay within the edge of the display at each exercised size, and neither write over one another nor are replaced by a neighbouring part of the screen.

### 2. Only what changed is drawn in the area
- [Only what changed] R4: When the work state changes, the change is drawn in place in the rows of the work-state area alone: no other row of the screen is written or erased, the input window and the caret keep their places, no row is added to the part drawn beside the input window, and the screen does not scroll.
- [Only what changed] R5: When something else on the screen changes while the work-state rows' content stays the same — text being typed, caret movement, the in-flight progress message, running or settled actions, a pending question, suggested entries, a waiting message, an answer being written — the work-state rows are neither written nor erased, neither by being drawn again with the same content nor by an erase that reaches them.
- [Only what changed] R6: When nothing the owner can see has changed, the session writes nothing at all to the terminal: an idle session produces no drawing, a report from the engine that changes nothing draws nothing, and a window that kept its size is not laid out again.
- [Only what changed] A3: Under the repository's unit checks, a change confined to the work-state rows writes only those rows: no write or erase reaches any other row, the input frame and the caret keep their places, and the screen does not scroll.
- [Only what changed] A4: Under the repository's unit checks, a change in any other part drawn beside the input window leaves unchanged work-state rows untouched, and a report from the engine that changes nothing and an idle session produce no drawing at all.

### 3. A selection over the area stays selected and copies exactly
- [Selection and copy] R7: A selection made with the terminal's own pointer over the work-state rows stays owned by the terminal and holds exactly the text that was selected after the pointer is released and moved elsewhere on the screen, and after session activity that leaves those rows' content unchanged — typing and caret movement, progress message updates, actions starting and settling, engine reports that change nothing, and answers arriving in the conversation above. The terminal's copy action yields exactly the selected text.
- [Selection and copy] R8: The session never switches the terminal to a separate screen and, except at the single moment it opens its first screen with the restored history, never clears the screen; it never writes or erases a row whose content did not change; and selecting and copying leave the screen as it was.
- [Selection and copy] R9: A selection over conversation text above the work-state area stays as it was while the work-state area updates in place, and the work-state area stays selectable while a request is in flight.
- [Selection and copy] A5: In the declared real-terminal run, with a real pointer drag over the work-state rows, a pointer move elsewhere and the terminal's own copy action, the terminal still owns the selection, the selected text is unchanged, and what was copied equals what was selected.
- [Selection and copy] A6: In the declared real-terminal run, the work-state rows stay intact and readable while work arrives and moves on, and selecting and copying leave the screen as it was.
- [Selection and copy] A7: Under the repository's unit checks, no screen clear and no switch to a separate screen occurs while answers arrive and the work-state area updates, and no row whose content did not change is written or erased.

### 4. Delivered behaviour stays in force and the real-terminal check proves it
- [No regressions and proof] R10: The delivered client behaviour around the work-state area stays in force: the area following the work as it moves, distinct colours per region with a framed input window, a bounded first screen, clean drawing after a window resize, responsive typing, and no status message reprinted when the owner scrolls or selects.
- [No regressions and proof] R11: The declared real-terminal end-to-end run proves the work-state area and its selection on a real terminal window with a real pointer and the terminal's own selection and copy, and fails when the behaviour regresses; no existing check is removed, skipped or weakened, and an expectation that changes only because drawing changed is brought into line without weakening its other checks.
- [No regressions and proof] R12: No duration or time budget or limit is introduced anywhere in this task's requirements, acceptance criteria, checks or gates, including for the real-terminal run or the reset of state between its scenarios; the reset of state between scenarios stays complete, with a cost proportionate to the goal it serves.
- [No regressions and proof] A8: The repository's unit checks and the declared real-terminal end-to-end scenarios touched by this change pass, with no check removed, skipped or weakened.
- [No regressions and proof] A9: Review finds no requirement, acceptance criterion, check or gate of this change that sets a duration or time limit for the real-terminal run or for the reset of state between its scenarios.

## End-to-end Scope

—

## Scope Boundaries

- The work-state presentation the client already draws around the input window: the compact working-state rows above it and the two-line block directly below it.
- How the client draws the parts of the screen around the input window while the owner types, while a request is in flight, while actions start and settle, while an answer streams, and while the work state the engine reports changes.
- Selection and copy over the work-state rows with the terminal's own pointer and copy action.
- Unit-level checks in the client and the declared real-terminal end-to-end scenarios that exercise these behaviours.
- Changing what the work-state rows and the two lines display, their wording, their language, or the engine's reporting; the engine is not changed.
- New screen regions, colours, logo, history bound, commands or command surface.
- Fixing occasional false masking in the client's display-side redaction (D-170).
- Providing a selection or clipboard mechanism of its own inside the client; the terminal's own selection and copy are what must work.
- Any duration or time budget or limit in requirements, acceptance criteria, checks or gates, including for the real-terminal run or the reset of state between its scenarios.
- Documentation work: no documentation requirement or documentation check belongs to this task, and no automated check may read documentation.

## Risks

- Terminals differ in how they treat a selection when output touches a selected row; the guarantee is proven in the project's declared real-terminal environment, and other terminals may still drop a selection when the selected text itself changes.
- Making the client leave unchanged rows alone can regress typing responsiveness or reintroduce periodic drawing, both already delivered behaviours under real-terminal checks (D-018).
- The drawing around the input window is shared by every part of the screen there; a careless change may break pending questions, suggested entries, waiting messages, the in-flight progress message, the task list or the behaviour after a window resize.
- Some existing checks assume the area beside the input window is drawn again from its first changed row; their premise may need adjusting, with a risk of weakening them instead.
- The area shows the last state the engine reported; if a reading of that state is delayed or suppressed, the rows could go stale even though nothing is drawn again.

## Open Questions

- None.

## Assumptions

- The 'work-state area' is the presentation the client already draws around the input window: the compact working-state rows above it and the two-line block directly below it; their wording, language and content stay the delivered ones (D-028, D-029, D-158, D-159).
- Selection and copy are the terminal emulator's own text selection and clipboard, driven by a real pointer and the terminal's copy action, not a selection the client provides.
- The guarantee covers session activity that leaves the selected rows' content unchanged; when the content of the selected rows itself changes, what the terminal does to its selection is that terminal's own behaviour.
- Real-terminal verification runs in the project's existing declared real-terminal environment; no new environment is created for it.
- Only how the client draws the parts around the input window is changed; what it displays and where the work state comes from stay as delivered.
- The engine may already report the work state this area shows; this task does not change how that state is reported or read.

## Related Documents

- README.md
- docs/engine-contract.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for keeping the work-state area and its selection intact on the real terminal.
- 1.1.0 — regrouped requirements and acceptance into cohesive work packages (at most four acceptance criteria each) and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — gave every work package its title and restated the client's boundary and the documentation rule without implementation detail.
