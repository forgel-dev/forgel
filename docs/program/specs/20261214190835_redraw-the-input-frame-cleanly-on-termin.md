# Task Spec: Redraw the input frame cleanly on terminal resize

## Document Information

| Field | Value |
|-------|-------|
| Feature | Redraw the input frame cleanly on terminal resize |
| Project | — |
| Task | `20261214190835_redraw-the-input-frame-cleanly-on-termin` |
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

Resizing the Forgel Code terminal window still leaves stray frame fragments, duplicated input-box borders and misplaced characters on screen, including while the input area is being drawn. The client must keep the visible screen clean at any terminal size so the input area and running work remain readable.

**Outcome:** After any terminal window resize, including repeated resizes and resizes during active drawing or live work updates, the screen is laid out for the new size with exactly one complete input frame, no stray or duplicated border fragments, and the typed input and visible session state preserved. The behaviour is proven in a real interactive terminal session and fails on regression.

## Product Intent

Forgel Code is the owner's real interactive terminal client over the Forgel engine and must feel like Claude Code: its screen must stay clean and readable at any terminal size, and the input area must never break into stray or duplicated frame pieces while work is running.

## User Experience

The owner resizes the terminal mid-session, including while the input box is visible and while work or progress is being shown. The screen adapts to the new dimensions with one correctly drawn input box, no leftover frame characters or duplicated borders, and the typed input and visible work remain where the owner expects them.

## Roadmap

—

## Goals

- Remove all stray frame fragments, duplicated borders and misplaced characters caused by terminal resize.
- Guarantee exactly one complete input frame at every supported terminal size and during active drawing.
- Preserve typed input, cursor position and visible session state across resize.
- Keep resize behaviour proven in a real interactive terminal session with regression detection.

## Non-Goals

- Redesigning the screen's visual identity, palette, layout, border style, logo or version block.
- Changing live progress content or streaming behaviour delivered by the background runtime.
- Changing the bounded startup history, structured task list, task detail view or in-flight request indicator.
- Changing project modes, agent question interface, typed command entry, paste behaviour or other previously delivered client behaviour.
- Changing the background runtime's behaviour, outputs or release mechanics.
- Adding pagination, search or new task-list features.
- Changing release policy, publication flow or roadmap mechanics.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-067: Window resize must leave no frame artifacts; the input border must redraw cleanly. | Current owner message, item 2 |
| — | D-042: Bottom-of-screen artefacts on resize must be removed. | Owner message, item 1 (earlier resize remark) |
| — | D-035: The screen's regions — current project, task list, input window and current work — are made visibly distinct with different colours, and the input window has a border. | Owner message 'Замечания по Forgel Code', item 3 |
| — | D-071: Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | Earlier decisions D-019, D-020, D-051 |

## Functional Requirements

- **FR-1**: After a terminal size change, the screen is laid out for the new dimensions and the input area appears as exactly one complete bordered box with every corner and edge present once at the correct positions, without border fragments, duplicated edges or characters left from the previous layout.
- **FR-2**: The clean result holds for both growing and shrinking window sizes, and for narrow, short and large terminal sizes: no missing border, extra border, truncated frame or overlapping text.
- **FR-3**: Once a resize settles, no stray frame characters, partial borders, duplicated corners or edges, misplaced fragments or stale characters remain anywhere on the screen, in particular in and below the input area.
- **FR-4**: A resize that happens while a request is being processed, while output, progress or status is updating, or while other screen regions are visible leaves a clean final layout with a single complete input border, the distinct region colours intact and the current work still visible.
- **FR-5**: Resizing preserves the typed input exactly, including multi-line and wrapped text, keeps the cursor at its corresponding position within that text, and keeps the visible conversation and work state; text is not lost, duplicated, reset or moved to a wrong line.
- **FR-6**: A burst of window size changes settles into a clean screen for the final size and stays stable there, without further stray redraws, reprinted status output or recurring artifacts.
- **FR-7**: The resize behaviour is demonstrable in a real interactive terminal session with real resize events, and a regression that brings back stray fragments or duplicated input borders counts as a failure.

## User Stories

- As the owner, I want resizing the terminal mid-session to leave one clean input box with no stray frame fragments, so that I can keep working without visual corruption.
- As the owner, I want long multi-line input to remain intact and correctly wrapped after a resize, so that I do not lose or misplace what I typed.
- As the owner, I want the screen to stay clean while work and progress update during a resize, so that running work stays readable.
- As the owner, I want real-terminal verification to fail when resize artifacts return, so that this defect does not come back unnoticed.

## Acceptance Criteria

- **AC-1**: After a single window size change while the input area is visible and holds short text, the screen shows exactly one complete input box with every corner and edge once and no stray fragments or characters left from the previous layout.
- **AC-2**: After resizing to a narrow, a short and a larger size, and from a larger to a smaller size, the input box stays complete and within the visible screen with readable text and no truncated, missing or duplicated border.
- **AC-3**: Repeatedly resizing while the input area is being drawn or updated leaves no partial borders, duplicated corners or misplaced fragments once the final size is reached.
- **AC-4**: With a long multi-line input wrapped across several lines and the cursor in the middle of the text, resizing smaller and then larger keeps all typed text in order, wrapped for the new width, with the cursor at the corresponding text position and exactly one clean input box.
- **AC-5**: While work output, progress or status is updating, resizing keeps the current visible work shown at the new size, leaves the input border single and complete, removes stale lines and fragments, and keeps existing region colours distinct.
- **AC-6**: A rapid sequence of different window sizes ending at a known final size leaves the screen clean and stable at that size, preserves the typed input and visible history, and leaves no duplicated border or stray fragments anywhere, including at the bottom of the screen.
- **AC-7**: In a real interactive terminal session with real resize events, resizing while the input area is drawn and work is visible produces a clean final screen; if stray fragments or duplicated input borders appear, the verification fails.

## Work Packages

### 1. Clean input frame after a terminal resize
- After a terminal size change, the screen is laid out for the new dimensions and the input area appears as exactly one complete bordered box with every corner and edge present once at the correct positions, without border fragments, duplicated edges or characters left from the previous layout.
- The clean result holds for both growing and shrinking window sizes, and for narrow, short and large terminal sizes: no missing border, extra border, truncated frame or overlapping text.
- Once a resize settles, no stray frame characters, partial borders, duplicated corners or edges, misplaced fragments or stale characters remain anywhere on the screen, in particular in and below the input area.
- After a single window size change while the input area is visible and holds short text, the screen shows exactly one complete input box with every corner and edge once and no stray fragments or characters left from the previous layout.
- After resizing to a narrow, a short and a larger size, and from a larger to a smaller size, the input box stays complete and within the visible screen with readable text and no truncated, missing or duplicated border.
- Repeatedly resizing while the input area is being drawn or updated leaves no partial borders, duplicated corners or misplaced fragments once the final size is reached.

### 2. Typed input and visible state preserved across a resize
- Resizing preserves the typed input exactly, including multi-line and wrapped text, keeps the cursor at its corresponding position within that text, and keeps the visible conversation and work state; text is not lost, duplicated, reset or moved to a wrong line.
- With a long multi-line input wrapped across several lines and the cursor in the middle of the text, resizing smaller and then larger keeps all typed text in order, wrapped for the new width, with the cursor at the corresponding text position and exactly one clean input box.

### 3. Clean screen while work is live and through repeated resizes
- A resize that happens while a request is being processed, while output, progress or status is updating, or while other screen regions are visible leaves a clean final layout with a single complete input border, the distinct region colours intact and the current work still visible.
- A burst of window size changes settles into a clean screen for the final size and stays stable there, without further stray redraws, reprinted status output or recurring artifacts.
- While work output, progress or status is updating, resizing keeps the current visible work shown at the new size, leaves the input border single and complete, removes stale lines and fragments, and keeps existing region colours distinct.
- A rapid sequence of different window sizes ending at a known final size leaves the screen clean and stable at that size, preserves the typed input and visible history, and leaves no duplicated border or stray fragments anywhere, including at the bottom of the screen.

### 4. Resize proven in a real interactive terminal
- The resize behaviour is demonstrable in a real interactive terminal session with real resize events, and a regression that brings back stray fragments or duplicated input borders counts as a failure.
- In a real interactive terminal session with real resize events, resizing while the input area is drawn and work is visible produces a clean final screen; if stray fragments or duplicated input borders appear, the verification fails.

## End-to-end Scope

—

## Scope Boundaries

- Correct screen layout and redraw behaviour after terminal resize events in Forgel Code.
- A single complete input frame at any terminal width and height, including narrow and short windows.
- Clean screen after repeated or rapid resizes, including while the input area is being drawn or updated.
- Clean screen while active work, progress or status output is being shown.
- Preservation of typed input, cursor position within that input, and visible conversation or work state across resizes.
- Real-terminal verification of resize behaviour, including resizing while the input area is drawn.
- Redesigning the screen's visual identity, palette, layout, border style, logo or version block.
- Changing live progress content or streaming behaviour delivered by the background runtime.
- Changing the bounded startup history, structured task list, task detail view or in-flight request indicator.
- Changing project modes, agent question interface, typed command entry, paste behaviour or other previously delivered client behaviour.
- Changing the background runtime's behaviour, outputs or release mechanics.
- Adding pagination, search or new task-list features.
- Changing release policy, publication flow or roadmap mechanics.

## Risks

- Resize events can arrive in bursts and interleave with active rendering or streaming output, so a fix that only handles an idle screen can still leave fragments during active work.
- Reflowing long wrapped multi-line input without stale characters from the previous width can regress cursor placement or duplicate text if handled narrowly.
- Differences between terminal emulators in scrollback and redraw timing could hide the defect in one environment and reproduce it in another.
- A redraw fix can regress already delivered behaviours such as selection and copying, scrolling, distinct region colours or the visible work state.
- The real-terminal resize verification is defined at the program level while the fix is on the client's side, so the change must satisfy the existing verification without altering it.

## Open Questions

- None.

## Assumptions

- The remaining resize defect lies in the client's on-screen handling when the terminal size changes; the background runtime's behaviour and outputs stay as delivered.
- The real-terminal resize verification already defined for the program is the acceptance path for this task and is not modified by the task.
- Every terminal size the terminal can provide is supported; no new minimum size, layout mode or user configuration is introduced.
- The visual design, region colours and input border style stay as delivered; only their correctness at new sizes is in scope.
- The real-terminal verification uses the terminal stack the project already declares and requires no new external service or access.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for clean input-frame redraw on terminal resize in Forgel Code.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages and restated them as observable behaviour only.
- 1.2.0 — titled every work package explicitly.
