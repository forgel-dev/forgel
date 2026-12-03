# Task Spec: Confine in-place redrawing to the line being edited

## Document Information

| Field | Value |
|-------|-------|
| Feature | Confine in-place redrawing to the line being edited |
| Project | — |
| Task | `20261203120319_confine-in-place-redrawing-to-the-line-b` |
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

The released Forgel Code client rewrites rows it has already finished writing above the line the owner is composing. Because earlier output is rewritten, the terminal's own copy of that output is destroyed, and a mouse selection made over it disappears at once, so the text cannot be copied. The owner can open the client but cannot work in it like a normal terminal application.

**Outcome:** The client performs in-place rewriting only on the input line it is currently composing. Every row it has finished writing stays as first written, in the order produced, for the rest of the session; new answer content appears below it. Idling, scrolling, moving the pointer, focusing the window and resizing produce no rewriting of finished rows. A selection made over finished rows therefore stays while the pointer moves and after the button is released, and copying it yields exactly the selected characters. This is shown on the real interactive client driven with real typed input, and the already-delivered capabilities keep working in the same session.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code. The owner expects to open it in a terminal and work in it like in any well-behaved terminal application: the screen stays stable, earlier output can be scrolled back to, and text can be selected and copied with the terminal's own means.

## User Experience

The owner runs the installed client in a terminal. Answers appear and stay on screen; new content is added below the previous content and nothing already shown changes afterwards. Scrolling back over the session shows every earlier line once, exactly as it was produced. The owner drags the pointer across an earlier answer, the highlight stays while dragging and after releasing the button, and copying it puts exactly that text into the system clipboard. Nothing happens on screen while the owner is idle, scrolls, moves the pointer, switches window focus or changes the window size, apart from the prompt and the line being composed being placed correctly.

## Roadmap

—

## Goals

- Finished rows above the input line are never rewritten for the rest of the session.
- The only in-place rewriting the client performs is on the input line being composed.
- Idling, scrolling, pointer movement, focus change and resizing cause no rewriting of finished rows.
- A pointer selection over finished rows survives and copies to exactly the selected characters.
- This is shown on the real interactive client driven with real typed input, with the already-delivered capabilities still working.

## Non-Goals

- The perceptible typing delay; it is fixed by the separate typing-responsiveness step of this release.
- The repeating status or informational message; its once-per-state behaviour is the subject of a separate earlier step.
- Rendering answers as structure — diffs, markdown, code, tables; that is the separate answer-format step.
- Building the automated real-terminal end-to-end run; it is the final step of this release.
- Any new client capability; the delivered Pareto feature set stays as it is.
- Redesigning answer content or the engine's answers.
- The installation path and the release publication itself.
- Asking the owner to repair or work around anything by hand.
- Verification that substitutes a simulated screen, a fake terminal or a replayed transcript for the real client.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-018: The current Forgel Code client is unusable in a real terminal; the reported defects — status message reprinted on almost any terminal action, selection immediately disappearing so text cannot be copied, input lag of roughly half a second — must be fixed rather than worked around. | Owner message, 2026-12-02: «почти любое действие в терминале (прокрутка, выделение текста) приводит к повторному выводу статусного сообщения… текст не копируется — выделение сразу слетает… ввод работает с большой задержкой» |
| — | D-019: Verification must be a full end-to-end run in a real terminal covering typing text, entering commands, scrolling, selection and copying, diffs, markdown and the rest of the requirements. | Owner message, 2026-12-02: «нужен полноценный e2e в реальном терминале (докер или что-то такое) покрывающий основные сценарии использования…» |
| — | D-020: Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | Owner message, 2026-12-02: «Скорее всего e2e тестирование не проводилось либо проводилось на каких-то заглушках» |
| — | D-025: The release is replanned; already-started client work is carried into the new ordered step list rather than discarded, and work proceeds by that order, followed by verification, audit and publication of 0.5.0. | Owner: «Перепланируй релиз» (repeated); the replan recorded one superseded task, the new ordered list and the carried-over in-flight work |
| — | D-026: Changing the engine itself is permitted in this release where the agreed terminal experience requires it, and each such change must be justified when the work is delivered. | Owner: «Да можешь менять движок в этом релизе если это требуется» |
| — | D-002 / D-012: Forgel Code is a thin client over the engine's parameterised operations; the parameterised engine command line stays, and the replaced chat mode is what the client substitutes. | Owner accepted the proposal, 2026-11-16; and «Claude Code работает напрямую с моделью, Forgel Code - как тонкий UI-клиент поверх основного движка харнеса» |

## Functional Requirements

- **FR-1**: Any row the client has finished writing above the input line keeps its first content for the rest of the session; the client never clears, erases or rewrites such a row afterwards.
- **FR-2**: Answer content that arrives in several parts is appended below the parts already shown, in the order received, and each earlier part keeps the content and position it was first shown with.
- **FR-3**: Scrolling back through a session shows every earlier line exactly once, in the order it was produced, with no duplicated, dropped or interleaved lines.
- **FR-4**: The only part of the screen the client rewrites in place is the input line the owner is composing.
- **FR-5**: When the text being typed makes the input line occupy more than one row, only the rows of that input line are rewritten, and no finished row above is touched.
- **FR-6**: While the owner is not typing and no new answer content arrives, the client produces no output at all.
- **FR-7**: Scrolling with the pointer or the keyboard, moving the pointer and changing the window's focus cause no client output and no rewriting of finished rows.
- **FR-8**: Resizing the window rewrites no finished row; afterwards the view is readable, the input line is placed correctly, and the session continues without repeated output.
- **FR-9**: A selection made over finished rows stays visible while the pointer moves and after the button is released, and copying it yields exactly the characters that were selected.
- **FR-10**: All of the above holds for the client as a user runs it — in a real interactive session started and driven with real typed input, whose actual output is what is judged; a simulated screen, a fake terminal or a replayed transcript never stands in for it.
- **FR-11**: In that same session the already-delivered capabilities still work: multi-line input, submitting a command, reading a diff before confirming it, reading markdown and code answers, reading output longer than the window, and continuing an earlier conversation.

## User Stories

- As the owner, I want to drag the pointer across an earlier answer and keep the highlight until I release the button, so that I can copy exactly the text I selected.
- As the owner, I want the client to stop rewriting what it has already shown, so that scrolling back through a session behaves like in any other terminal program.
- As the owner, I want an idle or untouched window to stay completely still, so that the screen does not change behind my back while I read.
- As the owner, I want this shown on the client I actually run with my own typing, so that a delivery cannot look finished while the basic terminal behaviour is still broken.

## Acceptance Criteria

- **AC-1**: After an answer is fully displayed above the input line in a real interactive session driven with real typed input, nothing the client produces afterwards clears, overwrites or rewrites any of its rows. Judged by review of the session's own output.
- **AC-2**: When an answer arrives in several parts, each earlier part remains exactly as first shown and later parts appear below it in order. Judged by review of the session's own output.
- **AC-3**: Scrolling back over a session of many messages shows every line once, in production order, with no repeated or dropped lines. Judged by review of the session's own output.
- **AC-4**: Across a whole session the only rows ever rewritten are the rows of the input line being composed at that moment. Judged by review of the session's own output.
- **AC-5**: Typing a line long enough to occupy several rows rewrites only the rows of that input line, and earlier rows are unchanged. Judged by review of the session's own output.
- **AC-6**: A session left idle with no input and no arriving answer content produces no output at all. Judged by review of the session's own output over an observed idle period.
- **AC-7**: Scrolling, moving the pointer and changing the window's focus produce no client output and leave finished rows untouched. Judged by review of the session's own output.
- **AC-8**: Resizing the window leaves earlier rows untouched, keeps the view readable, and lets the session continue without repeated lines. Judged by review of the session's own output.
- **AC-9**: A selection held over finished rows is not cleared while the pointer moves or after the button is released, copying yields exactly the selected characters, and the reason it survives is that the client never rewrites a finished row. Judged by review.
- **AC-10**: The evidence for the other criteria comes from the real interactive client driven with real typed input, with the output it actually produced inspected; no simulated screen, fake terminal or replayed transcript stands in for it. Judged by review.
- **AC-11**: In that same session multi-line input, submitting a command, a diff shown before confirmation, a markdown and code answer, output longer than the window and continuing an earlier conversation all still work. Judged by review of the same session.

## Work Packages

### 1. Finished output is written once
- Any row the client has finished writing above the input line keeps its first content for the rest of the session; the client never clears, erases or rewrites such a row afterwards.
- Answer content that arrives in several parts is appended below the parts already shown, in the order received, and each earlier part keeps the content and position it was first shown with.
- Scrolling back through a session shows every earlier line exactly once, in the order it was produced, with no duplicated, dropped or interleaved lines.
- After an answer is fully displayed above the input line in a real interactive session driven with real typed input, nothing the client produces afterwards clears, overwrites or rewrites any of its rows. Judged by review of the session's own output.
- When an answer arrives in several parts, each earlier part remains exactly as first shown and later parts appear below it in order. Judged by review of the session's own output.
- Scrolling back over a session of many messages shows every line once, in production order, with no repeated or dropped lines. Judged by review of the session's own output.

### 2. Rewriting is confined to the composed input line
- The only part of the screen the client rewrites in place is the input line the owner is composing.
- When the text being typed makes the input line occupy more than one row, only the rows of that input line are rewritten, and no finished row above is touched.
- While the owner is not typing and no new answer content arrives, the client produces no output at all.
- Across a whole session the only rows ever rewritten are the rows of the input line being composed at that moment. Judged by review of the session's own output.
- Typing a line long enough to occupy several rows rewrites only the rows of that input line, and earlier rows are unchanged. Judged by review of the session's own output.
- A session left idle with no input and no arriving answer content produces no output at all. Judged by review of the session's own output over an observed idle period.

### 3. Terminal actions leave history and selection untouched
- Scrolling with the pointer or the keyboard, moving the pointer and changing the window's focus cause no client output and no rewriting of finished rows.
- Resizing the window rewrites no finished row; afterwards the view is readable, the input line is placed correctly, and the session continues without repeated output.
- A selection made over finished rows stays visible while the pointer moves and after the button is released, and copying it yields exactly the characters that were selected.
- Scrolling, moving the pointer and changing the window's focus produce no client output and leave finished rows untouched. Judged by review of the session's own output.
- Resizing the window leaves earlier rows untouched, keeps the view readable, and lets the session continue without repeated lines. Judged by review of the session's own output.
- A selection held over finished rows is not cleared while the pointer moves or after the button is released, copying yields exactly the selected characters, and the reason it survives is that the client never rewrites a finished row. Judged by review.

### 4. Proven on the real interactive client
- All of the above holds for the client as a user runs it — in a real interactive session started and driven with real typed input, whose actual output is what is judged; a simulated screen, a fake terminal or a replayed transcript never stands in for it.
- In that same session the already-delivered capabilities still work: multi-line input, submitting a command, reading a diff before confirming it, reading markdown and code answers, reading output longer than the window, and continuing an earlier conversation.
- The evidence for the other criteria comes from the real interactive client driven with real typed input, with the output it actually produced inspected; no simulated screen, fake terminal or replayed transcript stands in for it. Judged by review.
- In that same session multi-line input, submitting a command, a diff shown before confirmation, a markdown and code answer, output longer than the window and continuing an earlier conversation all still work. Judged by review of the same session.

## Scope Boundaries

- Confining the client's in-place rewriting to the input line the owner is composing.
- Keeping every finished row above the input line as first written for the whole session, in the order produced.
- Appending newly arriving answer content below the finished rows instead of redrawing the screen.
- Producing no output while the owner is idle, scrolls, moves the pointer or changes window focus.
- Keeping finished rows untouched when the window is resized, with a readable view and a session that continues.
- Making a held pointer selection over finished rows survive, so that the copied text equals the selected text.
- Showing this behaviour on the real interactive client driven by real typed input, and confirming the already-delivered capabilities still work in the same session.
- The perceptible typing delay; it is fixed by the separate typing-responsiveness step of this release.
- The repeating status or informational message; its once-per-state behaviour is the subject of a separate earlier step.
- Rendering answers as structure — diffs, markdown, code, tables; that is the separate answer-format step.
- Building the automated real-terminal end-to-end run; it is the final step of this release.
- Any new client capability; the delivered Pareto feature set stays as it is.
- Redesigning answer content or the engine's answers.
- The installation path and the release publication itself.
- Asking the owner to repair or work around anything by hand.
- Verification that substitutes a simulated screen, a fake terminal or a replayed transcript for the real client.

## Risks

- The redrawing may also serve multi-line input, so confining rewriting could require reworking how the input area is shown; a partial fix leaves the reported defect while the task looks finished.
- If the client currently shows its session in a full-screen view that replaces the terminal's normal content, no write discipline will restore scrollback or selection and a structural change is required — larger than this step assumes.
- The root cause may sit in the periodic refresh shared with the status-repetition step; fixing only the visible symptom without making what is written depend on actual change would leave the defect.
- Terminal emulators differ in how they keep scrollback and how they hold a pointer selection, so behaviour confirmed in one may not hold in another; the common macOS and Linux terminals must all be considered.
- The copy outcome cannot be proven within this step, because the real-terminal run is a later step; a finished step therefore does not yet prove the owner can copy, and the gap must stay visible until that run exists.
- The typing-responsiveness and answer-format steps change the same rendering behaviour; done without preserving this discipline, the selection defect can return unnoticed.
- Existing checks may encode the current redrawing behaviour and would have to change; changing them could hide a regression if coverage is reduced.
- The owner has already been given an unusable client once; another delivery that looks finished but still fails in a real terminal would repeat that loss of trust.

## Open Questions

- None.

## Assumptions

- The terminal's own behaviour is used for scrollback, pointer selection and copying, rather than a selection mechanism invented by the client.
- The client itself has no concept of a selection; a selection survives exactly as long as the client does not write over the rows it covers.
- A status or informational message may still appear once for each state it describes; repetition is handled by an earlier step of this release.
- Answers are currently shown as plain wrapped text, and giving them structure is a separate step; this task judges only where rows are placed and whether they are rewritten.
- Output longer than the window is read through the terminal's own ability to scroll back.
- Proving the copy outcome in a real terminal arrives with the automated real-terminal run later in this release; this step's judgement rests on the write discipline, and the copy outcome stays recorded as a gap until that run exists.
- The typing-responsiveness and status-repetition steps touch the same rendering behaviour, so the guarantees here are written so that later changes must preserve them.
- The observed defect is consistent with the client redrawing an area larger than the input line; the fix makes what is written depend on what actually changed rather than on a periodic refresh.

## Related Documents

- docs/engine-contract.md
- releases/0.4.0/observation.md

## Revision History

- 1.0.0 — initial specification of the step confining in-place redrawing to the composed input line, within release 0.5.0 of the client repository.
- 1.1.0 — regrouped requirements and acceptance into four cohesive work packages of at most four acceptance criteria each, with every index appearing exactly once.
- 1.2.0 — each work package carries a title; constraints, assumptions and risks restated as observable behaviour without implementation detail; every acceptance check expressed as review of the observed behaviour rather than a command or automated check.
