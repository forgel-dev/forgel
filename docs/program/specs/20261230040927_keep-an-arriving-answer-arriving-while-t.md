# Task Spec: Keep an arriving answer arriving while the owner types in Forgel Code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep an arriving answer arriving while the owner types in Forgel Code |
| Project | — |
| Task | `20261230040927_keep-an-arriving-answer-arriving-while-t` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-30T11:55:20+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In Forgel Code, while an answer is being written to the owner progressively on the terminal, typing a message into the input window stops the answer from continuing to arrive on the screen. The owner must be able to type at any moment while work is presented, and the answer that is arriving must keep arriving at the same time as the typed characters appear promptly, without disturbing what is already on the screen.

**Outcome:** When an answer is being written progressively in the Forgel Code terminal and the owner types a message into the input window, the answer text keeps appearing on the screen as it is produced while each typed character appears within the established keystroke bound; the typed text stands in the input window unsent and unaltered; rows already shown above the input window are not repeated, rewritten or duplicated; when the answer ends the screen shows the complete answer together with the typed text, which is still sent by Enter; and the declared real-terminal scenario for this situation passes from a fully reset state with no scenario skipped.

## Product Intent

Forgel Code is the real interactive terminal client of the Forgel engine: the owner types continuously while the work is presented, the screen shows in real time what the work is doing, and a message the owner sends never vanishes. Output that arrives must never block the owner's typing, and typing must never lose the output that is arriving.

## User Experience

The owner sends a message and the answer begins to appear piece by piece on the screen. While it is still being written, the owner starts typing the next message: each character appears in the bordered input window at the keystroke, and at the same time the answer continues to grow above it. Nothing already written jumps, repeats or gets rewritten, the text around the input window keeps its place and its frame stays clean, and when the answer ends the whole answer is on the screen with the typed text still standing in the input window, ready to be sent with Enter.

## Roadmap

—

## Goals

- An answer arriving progressively keeps arriving on the screen while the owner types into the input window.
- Every typed character appears in the input window within the established bound while the answer arrives.
- Nothing typed is lost, replaced or sent, and the complete answer stands together with the typed text once the answer ends.
- Rows already shown are not repeated or rewritten, and the input window keeps its place and its clean frame.
- The declared real-terminal scenario for this situation passes from a fully reset state with no scenario skipped and fails on regression.

## Non-Goals

- Changing how the answer is produced, streamed or delivered to the client, or the daemon API: this behaviour lives on the client's side and requires no change there.
- Changing the work reporting delivered in this release: the two-line block below the input window, the concrete actions, code changes and release history in the main area, and the pickup of owner messages between steps.
- Re-opening or altering the already delivered requirements for typing latency, progressive answers, clean resize redraw, selection and copying, message visibility, questions and answers, slash commands, or sending with Enter; they stay in force.
- Adding, removing or renaming the release's declared real-terminal scenarios; this change makes the existing scenario for this situation pass.
- Adding a new client surface, a new repository or a new messaging channel.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The Forgel Code client must be a real interactive terminal environment, not a console utility with one input-output stream; non-linear I/O, real keyboard handling and Markdown rendering are required. | D-008, D-009, D-010, D-011 |
| — | The current client must be usable in a real terminal; the reported input lag and terminal handling defects must be fixed rather than worked around. | D-018 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios; verification on stubs or simulated input does not count. | D-019, D-020 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051, D-071 |
| — | Every end-to-end scenario has a deterministic, verifiable outcome, and state is fully reset between scenarios or their groups with a reset cost proportionate to the goal. | D-122, D-142 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123, D-143 |
| — | The client shows real-time progress of the work as the actual actions of the model and runtime, and a persistent live indicator shows the current action while a request is processed. | D-066, D-070 |
| — | A message sent in Forgel Code must stay continuously visible until the work output for it appears. | D-156 |
| — | The main area shows concrete actions, code diffs limited to one page with a truncation marker, and the history of work on the release. | D-160 |
| — | Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | D-162 |

## Functional Requirements

- **FR-1**: While an answer is being written progressively to the owner in the Forgel Code window, keys pressed in the input window never stop the answer from continuing to appear: text produced after typing began appears on the screen as it arrives, for as long as the owner keeps typing, and the answer is never held back until typing stops.
- **FR-2**: Typed characters keep appearing in the input window promptly while an answer arrives: a character is visible in the input window within 100 milliseconds of its keystroke, for the first character, the last character and every character in between.
- **FR-3**: Neither side replaces or loses the other: the input window holds exactly what was typed, unsent and unaltered, the answer keeps its own text and its own place on the screen, and once the answer ends the screen shows the complete answer with the typed text still standing in the input window.
- **FR-4**: The answer keeps its progressive character in this situation: what was already delivered stays on the screen, later parts appear as they are produced rather than all at once when the answer ends, and the behaviour is the same whether the answer arrives in many pieces or in one piece.
- **FR-5**: Nothing already shown above the input window is disturbed by the arriving answer while the owner types: rows already written are not written again, duplicated or re-wrapped, the input window and the text around it keep their place and its frame stays clean with no stray characters, and each added row of the answer appears exactly once.
- **FR-6**: The rest of the delivered terminal behaviour still holds in this situation: the shown text can be scrolled, selected and copied; the areas of the screen (the project and work state, the block below the input window, and the main area with actions, code changes and release history) keep showing and updating what they showed; and after the answer ends the typed text is still sent unchanged when the owner sends it.
- **FR-7**: The client's declared real-terminal verification covers the owner typing while an answer is arriving: that scenario passes from a fully reset state and turns red when the answer stops arriving while the owner types or when a typed character appears later than the 100-millisecond bound.

## User Stories

- As the owner, I want the answer to keep arriving while I type the next message, so that I do not have to wait for the answer to finish before I can write.
- As the owner, I want each typed character to appear at the keystroke while the answer is still being written, so that typing never feels blocked.
- As the owner, I want nothing already written on the screen to be repeated or to jump while the answer arrives and I type, so that I can trust and read what is there.
- As the owner, I want my typed text to stay exactly as I typed it until I send it, so that nothing I write is lost, altered or sent by accident.
- As the owner, I want the real-terminal verification to fail if this behaviour breaks again, so that the defect cannot return unnoticed.

## Acceptance Criteria

- **AC-1**: In the real-terminal run of the client, with an answer arriving in many pieces, typing a message into the input window leaves the answer text continuing to arrive on the screen as the pieces are produced, and when the answer ends the screen shows the complete answer while the typed text still stands in the input window, unsent and unaltered.
- **AC-2**: In the same run every typed character, the first and the last included, is visible in the input window within 100 milliseconds of its keystroke while the answer arrives; the answer is shown progressively rather than only at the end; and nothing already shown above the input window is repeated, rewritten or duplicated.
- **AC-3**: In the same run, after the answer has ended, sending the typed message still delivers it unchanged, and the screen still shows the work state, the block below the input window and the main area as delivered, with the text on the screen scrollable, selectable and copyable.
- **AC-4**: Every declared real-terminal scenario of the release, including the scenario in which the owner types while an answer is arriving, passes from a fully reset state with no scenario skipped, and the run fails when the answer stops arriving while the owner types or when a typed character appears later than 100 milliseconds after its keystroke.

## Work Packages

### 1. An arriving answer keeps arriving while the owner types
- While an answer is being written progressively to the owner in the Forgel Code window, keys pressed in the input window never stop the answer from continuing to appear: text produced after typing began appears on the screen as it arrives, for as long as the owner keeps typing, and the answer is never held back until typing stops.
- Typed characters keep appearing in the input window promptly while an answer arrives: a character is visible in the input window within 100 milliseconds of its keystroke, for the first character, the last character and every character in between.
- Neither side replaces or loses the other: the input window holds exactly what was typed, unsent and unaltered, the answer keeps its own text and its own place on the screen, and once the answer ends the screen shows the complete answer with the typed text still standing in the input window.
- The answer keeps its progressive character in this situation: what was already delivered stays on the screen, later parts appear as they are produced rather than all at once when the answer ends, and the behaviour is the same whether the answer arrives in many pieces or in one piece.
- In the real-terminal run of the client, with an answer arriving in many pieces, typing a message into the input window leaves the answer text continuing to arrive on the screen as the pieces are produced, and when the answer ends the screen shows the complete answer while the typed text still stands in the input window, unsent and unaltered.
- In the same run every typed character, the first and the last included, is visible in the input window within 100 milliseconds of its keystroke while the answer arrives; the answer is shown progressively rather than only at the end; and nothing already shown above the input window is repeated, rewritten or duplicated.

### 2. Delivered terminal behaviour stays true alongside the arriving answer
- Nothing already shown above the input window is disturbed by the arriving answer while the owner types: rows already written are not written again, duplicated or re-wrapped, the input window and the text around it keep their place and its frame stays clean with no stray characters, and each added row of the answer appears exactly once.
- The rest of the delivered terminal behaviour still holds in this situation: the shown text can be scrolled, selected and copied; the areas of the screen (the project and work state, the block below the input window, and the main area with actions, code changes and release history) keep showing and updating what they showed; and after the answer ends the typed text is still sent unchanged when the owner sends it.
- In the same run, after the answer has ended, sending the typed message still delivers it unchanged, and the screen still shows the work state, the block below the input window and the main area as delivered, with the text on the screen scrollable, selectable and copyable.

### 3. The real-terminal verification of this situation
- The client's declared real-terminal verification covers the owner typing while an answer is arriving: that scenario passes from a fully reset state and turns red when the answer stops arriving while the owner types or when a typed character appears later than the 100-millisecond bound.
- Every declared real-terminal scenario of the release, including the scenario in which the owner types while an answer is arriving, passes from a fully reset state with no scenario skipped, and the run fails when the answer stops arriving while the owner types or when a typed character appears later than 100 milliseconds after its keystroke.

## End-to-end Scope

—

## Scope Boundaries

- The terminal client's behaviour as delivered in this change: how the answer that is arriving and the text the owner is typing share the screen at the same time.
- The established keystroke bound, the progressive display of the answer and the absence of stray redraw in this situation.
- Keeping the rest of the delivered terminal behaviour unchanged while an answer arrives and the owner types: scrolling, selection and copying, the screen areas, and sending the typed text after the answer ends.
- The real-terminal verification of this behaviour in the release's declared real-terminal set, run from a fully reset state with no scenario skipped.
- Changing how the answer is produced, streamed or delivered to the client, or the daemon API: this behaviour lives on the client's side and requires no change there.
- Changing the work reporting delivered in this release: the two-line block below the input window, the concrete actions, code changes and release history in the main area, and the pickup of owner messages between steps.
- Re-opening or altering the already delivered requirements for typing latency, progressive answers, clean resize redraw, selection and copying, message visibility, questions and answers, slash commands, or sending with Enter; they stay in force.
- Adding, removing or renaming the release's declared real-terminal scenarios; this change makes the existing scenario for this situation pass.
- Adding a new client surface, a new repository or a new messaging channel.

## Risks

- Letting each keystroke bypass the screen update can break the opposite property: a typed character then waits behind a slow rendering of a long answer. Both must hold in the same run.
- Writing newly arrived answer rows while the owner types can turn into stray redraw — rows written twice, the input window moving, duplicated frame characters; the verification checks the arriving answer and the typing at the same time.
- Timing in a real terminal is sensitive: a change that serialises typing behind the rendering of the answer can pass intermittently and fail the run.
- The change touches a shared screen-drawing path also used by the block below the input window and by the main-area entries, so a regression there appears in other declared real-terminal scenarios.
- The scenario that proves this behaviour is declared outside this change and is not modified here; if the observed failure were the answer not being produced at all while the session is busy, that would lie outside this change and need separate work.
- A real-terminal run that does not start from a fully reset state can make the outcome depend on the preceding scenario and hide the regression.

## Open Questions

- None.

## Assumptions

- The established bound is the one already delivered for the input window: a typed character is visible no later than 100 milliseconds after its keystroke.
- The answer reaches the client as it is produced, piece by piece over time, through the existing delivery of the engine's answer; an answer delivered in one piece must behave the same way without stalling typing or the answer.
- The real-terminal scenario that exercises typing while an answer arrives already exists in the release's declared real-terminal set and runs against the installed client; it is not modified here, and this change makes the client behave so that it passes.
- The reset between real-terminal scenarios returns the environment to its starting state and opens a fresh terminal session, so the outcome does not depend on the order in which scenarios run.
- The behaviour covers every way the owner types while an answer arrives: ordinary characters, editing keys within the text, and pasted text.
- What the main area shows for actions, code changes and release history already keeps arriving without disturbing the input window, and that behaviour stays as delivered rather than being redesigned here.

## Related Documents

- FORGEL.md
- AGENTS.md
- README.md
- CHANGELOG.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — Initial specification for this task: an arriving answer keeps arriving while the owner types, with the previously delivered real-terminal behaviour kept and the declared real-terminal scenarios passing from reset state.
- 1.1.0 — Reworked after the planner's defect report: requirements and acceptance grouped into three cohesive work packages with integer indices, and implementation detail (commands, paths, identifiers) removed from every product-behaviour field.
