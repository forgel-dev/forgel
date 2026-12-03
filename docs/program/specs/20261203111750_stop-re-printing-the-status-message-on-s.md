# Task Spec: Stop re-printing the status message on scroll, selection and idle time

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stop re-printing the status message on scroll, selection and idle time |
| Project | — |
| Task | `20261203111750_stop-re-printing-the-status-message-on-s` |
| Plan | `20261203105546_the-owner-reports-that-the-released-forg` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-03T11:17:50+00:00 |
| Source | Plan `20261203105546_the-owner-reports-that-the-released-forg` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The released Forgel Code client is unusable in an everyday terminal: almost any terminal action — scrolling through earlier output, selecting text with the pointer, resizing the window, or simply leaving the session alone — makes the session write its status message to the terminal again. Because that message is placed among rows that already exist on screen, earlier output is disturbed, the terminal's own selection is destroyed as soon as it is made, and the screen appears to repeat itself endlessly. The status must be written when the state it describes actually changes, and never as a reaction to terminal activity, to a background refresh that found nothing new, or to time passing.

**Outcome:** In a real terminal session the status message of the current state appears once, and the session writes nothing at all while that state is unchanged: idling, scrolling through earlier output, selecting text, releasing the pointer, typing, editing the input line and resizing the window all produce no output and no repeated status line. Earlier output stays in the terminal's own scrollback exactly as it was produced, so the terminal's scrolling, selection and copying keep working, and the terminal's selection survives the client's own writing. When the state really changes, the new state is shown once, laid out for the window size in effect at that moment, without reprinting the previous message and without rewriting rows that were already written.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code. The owner wants to open it and work in it like in any well-behaved terminal application: the screen is stable, output written earlier stays where it was produced, and the terminal's own scrolling, selection and copying work on it. The client currently fails that basic expectation on nearly every terminal action, and this task removes the repeated writing that causes it before the remaining terminal defects are addressed.

## User Experience

The owner starts the client in a repository and works in the session. The state of the work is shown once. From then on the screen stays still: waiting, scrolling back with the wheel or the keys, dragging a selection across an earlier answer, typing a sentence, editing it and resizing the window add no new lines and no repeated status message. An earlier answer can be selected and copied as it was printed. When the work state really advances, the new state appears once, in the right place, without the previous message being printed again.

## Roadmap

—

## Goals

- The status message of the current state is written once and is not repeated while that state is unchanged.
- Terminal activity — scrolling, selecting text, resizing the window, idling — produces no output from the client.
- A refresh of the state that finds nothing new produces no output at all.
- Content that has been written stays in the terminal's own scrollback exactly as produced, so the terminal's scrolling, selection and copying work on it.
- When the state really changes, the new state is shown once, laid out for the current window size, without reprinting the previous message or disturbing earlier content.

## Non-Goals

- Reducing the typing latency itself; that is a separate step of this release and is not changed here.
- Implementing or replacing the terminal's selection, scrolling or clipboard; the client only stops interfering with them.
- Changing how answers are formatted — proposed changes, formatted replies, code, output longer than the window, agent activity — beyond keeping them written once and left in place.
- Adding any new client capability; the delivered feature set stays exactly as it is.
- Adding the real-terminal end-to-end verification; that is the final step of this release and is not part of this change.
- Changing the engine, its answers or its timing.
- Changing how the client is installed, packaged or obtained.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current client is unusable in a real terminal and the reported defects — the status message reprinted on almost any terminal action such as scrolling or selection, selection immediately disappearing so text cannot be copied, and input lag of roughly half a second — must be fixed rather than worked around. | D-018, owner message 2026-12-02 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios, including scrolling and selection; stubs or simulated input are not accepted as evidence. | D-019 and D-020, owner message 2026-12-02 |
| — | The release is replanned into ordered steps with the client work already started carried over, and work proceeds by that order; this task is the first step and the real-terminal verification is the last. | D-021, owner instruction to replan the release |
| — | Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | D-023, owner instruction on documentation tests |
| — | Forgel Code is a thin UI client over the Forgel engine and does not call the model, read project files or run checks itself; the engine is changed only when strictly required, and nothing here requires it. | D-002, D-007, D-012; D-022 permits engine changes only when strictly required |
| — | The client is delivered and used as an installed, versioned copy rather than run from a working checkout, and the owner does not repair delivered artefacts by hand. | D-024 and the owner's earlier requirement for a stable installed copy |

## Functional Requirements

- **FR-1**: The session shows the status or informational message describing the current state of the work once, when that state is first shown.
- **FR-2**: While the described state is unchanged, that message is not written to the terminal again — not after a background refresh of the state, not after time passing, and not because of any terminal activity.
- **FR-3**: When the state changes, the new state is shown exactly once and the previous status message is not printed again beside it.
- **FR-4**: A message identical to the one already shown for the current state is never written a second time.
- **FR-5**: Scrolling through earlier output adds no lines, no repeated status message and no duplicated, reordered or interleaved content.
- **FR-6**: Making a text selection with the pointer, moving it and releasing the button produce no output from the client, so the terminal's own selection is not disturbed.
- **FR-7**: Resizing the window produces no output, and the next content the client writes is laid out for the window size in effect at that moment.
- **FR-8**: Content the session has shown remains part of the terminal's own scrollback in the order it was produced; the client never moves over, erases or re-emits rows it has already written.
- **FR-9**: Only the part of the screen showing the current work state and the line being typed is ever drawn again in place, and only when its content actually changed.
- **FR-10**: A refresh of the state that finds nothing new leaves the terminal completely untouched, producing no output whatsoever.
- **FR-11**: After a real state change the shown status is still correct, and the dialog, the agent's answers, the agent's activity, proposed changes, formatted replies and output longer than the window remain readable exactly as before.
- **FR-12**: The same behaviour holds for a freshly started conversation and for a session that continues an earlier conversation with its history restored: the restored history is shown once and the current state once.

## User Stories

- As the owner working in a terminal, I want the status of the session shown once and the screen to stay still while I read, so that scrolling and selecting text behave like in any normal terminal application.
- As the owner, I want the earlier output of the session to stay in the terminal's scrollback exactly as it was printed, so that I can select and copy any part of it.

## Acceptance Criteria

- **AC-1**: Over a period in which the session is open and left alone, the client writes nothing and the status text of the current state appears exactly once; judged by review of the observed session.
- **AC-2**: After the state changes once, the new state is shown exactly once and the previous status message does not appear again; judged by review of the observed session.
- **AC-3**: Scrolling earlier output, and making, moving and releasing a pointer selection, produce no output from the client and leave the rows written earlier unchanged; judged by review of the observed session.
- **AC-4**: A window resize produces no output, and content written after it fits the window size in effect at that moment; judged by review of the observed session.
- **AC-5**: Once content has been written, a state refresh that finds nothing new produces no output at all, and any later drawing touches only the region showing the current state and the line being typed; judged by review of the observed session.
- **AC-6**: The client's previously delivered behaviour still holds and all of its existing checks pass unchanged; judged by the repository test gate.
- **AC-7**: Correctness of any documentation this change touches is established by reading it, and no automated check that reads a documentation file was added; judged by review.
- **AC-8**: A session that continues an earlier conversation shows the restored history once and its current state once, with no repetition; judged by review of the observed session.

## Work Packages

### 1. Status message appears once for an unchanged state
- The session shows the status or informational message describing the current state of the work once, when that state is first shown.
- While the described state is unchanged, that message is not written to the terminal again — not after a background refresh of the state, not after time passing, and not because of any terminal activity.
- When the state changes, the new state is shown exactly once and the previous status message is not printed again beside it.
- A message identical to the one already shown for the current state is never written a second time.
- Over a period in which the session is open and left alone, the client writes nothing and the status text of the current state appears exactly once; judged by review of the observed session.
- After the state changes once, the new state is shown exactly once and the previous status message does not appear again; judged by review of the observed session.

### 2. Terminal activity produces no output
- Scrolling through earlier output adds no lines, no repeated status message and no duplicated, reordered or interleaved content.
- Making a text selection with the pointer, moving it and releasing the button produce no output from the client, so the terminal's own selection is not disturbed.
- Resizing the window produces no output, and the next content the client writes is laid out for the window size in effect at that moment.
- Scrolling earlier output, and making, moving and releasing a pointer selection, produce no output from the client and leave the rows written earlier unchanged; judged by review of the observed session.
- A window resize produces no output, and content written after it fits the window size in effect at that moment; judged by review of the observed session.

### 3. Content already written stays where it was written
- Content the session has shown remains part of the terminal's own scrollback in the order it was produced; the client never moves over, erases or re-emits rows it has already written.
- Only the part of the screen showing the current work state and the line being typed is ever drawn again in place, and only when its content actually changed.
- A refresh of the state that finds nothing new leaves the terminal completely untouched, producing no output whatsoever.
- Once content has been written, a state refresh that finds nothing new produces no output at all, and any later drawing touches only the region showing the current state and the line being typed; judged by review of the observed session.

### 4. Delivered behaviour and restored history stay unchanged
- After a real state change the shown status is still correct, and the dialog, the agent's answers, the agent's activity, proposed changes, formatted replies and output longer than the window remain readable exactly as before.
- The same behaviour holds for a freshly started conversation and for a session that continues an earlier conversation with its history restored: the restored history is shown once and the current state once.
- The client's previously delivered behaviour still holds and all of its existing checks pass unchanged; judged by the repository test gate.
- Correctness of any documentation this change touches is established by reading it, and no automated check that reads a documentation file was added; judged by review.
- A session that continues an earlier conversation shows the restored history once and its current state once, with no repetition; judged by review of the observed session.

## Scope Boundaries

- Writing the status and informational message of the session only when the state it describes changes.
- Producing no output at all in response to terminal activity the client did not cause: scrolling, pointer selection, focus changes and window resizing.
- Producing no output at all from a background refresh of the state that found no change.
- Keeping everything already written in the terminal's own scrollback, in the order it was produced, never rewritten, re-emitted or erased.
- Confining any redrawing to the part of the screen that shows the current work state and the line being typed, and only when that content changed.
- Laying out newly written content for the window size in effect at the moment it is written.
- Reducing the typing latency itself; that is a separate step of this release and is not changed here.
- Implementing or replacing the terminal's selection, scrolling or clipboard; the client only stops interfering with them.
- Changing how answers are formatted — proposed changes, formatted replies, code, output longer than the window, agent activity — beyond keeping them written once and left in place.
- Adding any new client capability; the delivered feature set stays exactly as it is.
- Adding the real-terminal end-to-end verification; that is the final step of this release and is not part of this change.
- Changing the engine, its answers or its timing.
- Changing how the client is installed, packaged or obtained.

## Risks

- The same visible symptom could come from a second source — for example drawing triggered by every input event rather than only by the periodic refresh; removing one source alone would leave the defect in place.
- If the state region is still drawn above rows that were already written, selection will keep being destroyed even when the message content is unchanged, so the repair must change where content is written, not only when.
- A repair that stops all background refreshing would hide the repetition but also stop the session from ever showing a state change it did not itself cause, turning a visible defect into a stale screen.
- Terminal differences: resizing and selection behave differently between the default desktop terminal, third-party terminal applications and platform variants, so a repair confirmed in one may not hold in another.
- The behaviour that matters most — that the terminal's own selection and scrollback survive — cannot be judged by the client's existing automated checks alone; if the real-terminal verification step of this release is delayed or reduced, the release would carry an unproven claim, which must be reported as a blocker rather than accepted.
- Reducing how often the client draws could reduce its ability to show progress that arrives from the engine without a request of its own; genuine state changes must still become visible.

## Open Questions

- None.

## Assumptions

- The repeated status message is produced by the client itself: it refreshes its knowledge of the session state on a regular cadence and draws the state region again, placing that drawing among rows it has already written; that drawing is what disturbs scrollback and selection.
- Scrolling the terminal's scrollback is not something the client receives as input at all; the owner sees a repeated status while scrolling because the client keeps writing on its own cadence, so removing that writing removes the symptom.
- A window resize must not cause a redraw; the next content that is genuinely written is laid out for the new size, and until then the view left by the terminal itself is acceptable.
- The status message may legitimately appear again after the state it describes really changed; only repetition of an unchanged message is a defect.
- The terminal, the engine and the session state are all real parts of the product; the only thing outside the product is the language model behind the engine.
- Proof that these behaviours hold in a real terminal session belongs to the real-terminal end-to-end verification step of this release, which is planned after the client repairs; this change supplies the behaviour that step will then assert.

## Related Documents

- docs/engine-contract.md
- releases/0.4.0/plan.md
- releases/0.4.0/release.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.2.0 — gave every work package a title and restated each acceptance criterion with the way it is judged.
- 1.1.0 — grouped requirements and acceptance into work packages, removed implementation detail from every section, and restated the acceptance checks as observable outcomes.
- 1.0.0 — initial specification for the task that stops the status message from being re-printed on scroll, selection and idle time.
