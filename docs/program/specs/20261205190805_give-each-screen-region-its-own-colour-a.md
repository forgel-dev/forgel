# Task Spec: Give each screen region its own colour and border the input window

## Document Information

| Field | Value |
|-------|-------|
| Feature | Give each screen region its own colour and border the input window |
| Project | — |
| Task | `20261205190805_give-each-screen-region-its-own-colour-a` |
| Plan | `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-05T19:08:05+00:00 |
| Source | Plan `20261205185120_rework-the-forgel-code-terminal-client-s` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code interactive screen currently renders its areas — the current project, the task list, the current work area and the input window — as one undifferentiated stream of text, so the owner cannot tell at a glance where they are or where typing lands, and the input window is not visually enclosed. The screen must gain per-region colour and a bordered input window without reintroducing the terminal defects the owner already reported: a status message reprinted on scrolling or selection, a selection that disappears, and delayed echo of typed characters.

**Outcome:** In an interactive session each of the four screen regions is drawn in its own colour, distinct from the other three, and the input window is enclosed by a visible border; the distinction survives redraws, work updates and terminal resizing; on a terminal without colour support the regions are still separable and readable with no raw colour text printed; and typing, scrolling, selecting, copying, resizing, diffs and markdown answers behave exactly as before.

## Product Intent

Forgel Code should behave like a polished terminal application rather than a console that dumps engine output: the owner should be able to tell the screen regions apart at a glance instead of reading one undifferentiated stream of text, and should always know where they are typing. The client already behaves like Claude Code and must keep that behaviour — nothing added for this feature may disturb typing, scrolling, selecting or copying.

## User Experience

The owner runs the client in a real terminal. The current project block, the task list block, the current work area and the input window are immediately distinguishable by colour, and the input window sits inside a visible frame, so the owner never has to guess where typing lands. Answers, diffs and markdown, the status line and the compact work-state section look as they did before; scrolling, selecting and copying work as in any normal terminal application. On a terminal that does not support colour, the regions are still clearly separated and nothing looks broken.

## Roadmap

—

## Goals

- Make the current project, the task list, the current work area and the input window immediately distinguishable by colour in the interactive session.
- Enclose the input window in a visible border so the owner always knows where typing lands.
- Keep the screen readable and separable on terminals without colour support.
- Preserve immediate keystroke echo, stable selection and copying, and correct diff and markdown rendering with the new styling in place.

## Non-Goals

- Changing how the engine records, orders or counts tasks and projects
- Redesigning the dialog, answers, diffs or markdown rendering beyond applying region colour and the input border
- Adding a theme, palette configuration or colour-selection command
- Changing the scripted or non-interactive output of the client
- Adding new commands or changing existing commands
- Replacing the terminal's own scrollback, selection or clipboard with an in-application mechanism
- Re-laying out the screen regions' positions or contents; only their visual distinction changes

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The screen's regions — current project, task list, input window and current work — are made visibly distinct with different colours, and the input window has a border. | docs/program/decisions.md D-031 and D-035 (owner's message 'Замечания по Forgel Code', item 3) |
| — | The current Forgel Code client was unusable in a real terminal (status message reprinted on scrolling or selection, selection disappearing so text could not be copied, delayed typing) and those defects must be fixed rather than worked around. | docs/program/decisions.md D-018 (owner message 2026-12-02) |
| — | Verification must be a full end-to-end run in a real terminal covering typing, commands, scrolling, selection and copying, and the different answer formats such as diffs and markdown. | docs/program/decisions.md D-019 (owner message 2026-12-02) |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | docs/program/decisions.md D-020 |
| — | The client is a thin user interface over the engine's parameterized commands and does not call the model, read project files or run checks itself. | docs/program/decisions.md D-002 |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | docs/program/decisions.md D-033 (owner's message 'Замечания по Forgel Code', item 1) |

## Functional Requirements

- **FR-1**: When the interactive screen is drawn, the current project region, the task list region, the current work area and the input window each carry a colour that differs from the colour of the other three, all visible on the same screen.
- **FR-2**: The four distinct region colours are present on the startup screen and on every later drawing of the interactive screen, including after new current work arrives and after the terminal is resized; no region silently reverts to the undifferentiated default while the others stay coloured.
- **FR-3**: Every region keeps its own colour in every state it can show, including the plain statement that no project is selected and an empty task list, rather than falling back to the default text colour.
- **FR-4**: Whenever the interactive input window is shown, it is enclosed on all drawn sides by a visible border surrounding the editable area.
- **FR-5**: The border adapts to input that spans several lines and to terminal resizing: it never truncates, overlaps or hides typed text, and typed text never spills outside the frame.
- **FR-6**: When colour is unsupported or disabled, the four regions are still tellable apart by non-colour means such as frames, separators or labels, the layout stays readable, and no raw colour markings appear as printed characters.
- **FR-7**: With region colours and the input border present, typed characters still appear in the input window as they are typed, without waiting for the engine or for a redraw.
- **FR-8**: With region colours and the input border present, scrolling, mouse selection, copying and window resizing neither reprint the status message again nor clear a mouse selection, including over coloured regions and the bordered input window.
- **FR-9**: Answers containing a diff or formatted markdown are still drawn completely and correctly with region colours and the input border in place; region colour never alters, truncates or drops answer content.
- **FR-10**: Scripted and redirected output is unchanged: it stays plain, with no region colour and no input border added.

## User Stories

- As the owner working in a real terminal, I want the current project, the task list, the current work area and the input window to look different from each other so that I can find my place on the screen at a glance.
- As the owner typing a long request, I want the input window to sit inside a visible frame so that I always know where my keystrokes land.
- As the owner on a terminal without colour, I want the regions to remain clearly separated and the screen readable so that nothing looks broken.
- As the owner who already suffered a reprinting status line and disappearing selections, I want the new look to leave typing, scrolling, selecting and copying untouched.

## Acceptance Criteria

- **AC-1**: In the drawn interactive screen, the current project region, the task list region, the current work area and the input window each have a colour different from the other three, on the same screen.
- **AC-2**: The four region colours are still present after work moves on (a new current task, a newly completed task, a change of selected project) and after a terminal resize, with no region falling back to the default text colour.
- **AC-3**: Every region keeps its colour in the empty states: the plain statement that no project is selected and an empty task list are drawn in their region's colour.
- **AC-4**: In a real interactive terminal session of the client, the current project, the task list, the current work area and the input window are told apart by colour alone.
- **AC-5**: Whenever the input window is drawn it is enclosed by a visible border around the editable area, including when nothing has been typed yet.
- **AC-6**: With input spanning several lines and after a terminal resize, the border still fully encloses the typed text, no text is hidden or truncated, and no text is drawn outside the frame.
- **AC-7**: In a real interactive terminal session, the input window is visibly framed and the frame surrounds the text being typed.
- **AC-8**: With colour unavailable or disabled, the current project, the task list, the current work area and the input window remain tellable apart, the layout reads normally, and no raw colour markings are visible as printed characters.
- **AC-9**: With region colours and the input border present, typed characters appear in the input window as they are typed, with no visible delay.
- **AC-10**: With region colours and the input border present, scrolling, mouse selection, copying and window resizing produce no repeated status output and no lost selection, including over coloured regions and the bordered input window.
- **AC-11**: A diff answer and a markdown-formatted answer are still drawn completely and correctly with region colours and the input border in place.
- **AC-12**: Scripted and redirected output remains plain and unchanged, with no region colour and no input border added.

## Work Packages

### 1. Region colours
- When the interactive screen is drawn, the current project region, the task list region, the current work area and the input window each carry a colour that differs from the colour of the other three, all visible on the same screen.
- The four distinct region colours are present on the startup screen and on every later drawing of the interactive screen, including after new current work arrives and after the terminal is resized; no region silently reverts to the undifferentiated default while the others stay coloured.
- Every region keeps its own colour in every state it can show, including the plain statement that no project is selected and an empty task list, rather than falling back to the default text colour.
- In the drawn interactive screen, the current project region, the task list region, the current work area and the input window each have a colour different from the other three, on the same screen.
- The four region colours are still present after work moves on (a new current task, a newly completed task, a change of selected project) and after a terminal resize, with no region falling back to the default text colour.
- Every region keeps its colour in the empty states: the plain statement that no project is selected and an empty task list are drawn in their region's colour.
- In a real interactive terminal session of the client, the current project, the task list, the current work area and the input window are told apart by colour alone.

### 2. Bordered input window
- Whenever the interactive input window is shown, it is enclosed on all drawn sides by a visible border surrounding the editable area.
- The border adapts to input that spans several lines and to terminal resizing: it never truncates, overlaps or hides typed text, and typed text never spills outside the frame.
- Whenever the input window is drawn it is enclosed by a visible border around the editable area, including when nothing has been typed yet.
- With input spanning several lines and after a terminal resize, the border still fully encloses the typed text, no text is hidden or truncated, and no text is drawn outside the frame.
- In a real interactive terminal session, the input window is visibly framed and the frame surrounds the text being typed.

### 3. Readable without colour
- When colour is unsupported or disabled, the four regions are still tellable apart by non-colour means such as frames, separators or labels, the layout stays readable, and no raw colour markings appear as printed characters.
- With colour unavailable or disabled, the current project, the task list, the current work area and the input window remain tellable apart, the layout reads normally, and no raw colour markings are visible as printed characters.

### 4. Terminal behaviour preserved
- With region colours and the input border present, typed characters still appear in the input window as they are typed, without waiting for the engine or for a redraw.
- With region colours and the input border present, scrolling, mouse selection, copying and window resizing neither reprint the status message again nor clear a mouse selection, including over coloured regions and the bordered input window.
- Answers containing a diff or formatted markdown are still drawn completely and correctly with region colours and the input border in place; region colour never alters, truncates or drops answer content.
- Scripted and redirected output is unchanged: it stays plain, with no region colour and no input border added.
- With region colours and the input border present, typed characters appear in the input window as they are typed, with no visible delay.
- With region colours and the input border present, scrolling, mouse selection, copying and window resizing produce no repeated status output and no lost selection, including over coloured regions and the bordered input window.
- A diff answer and a markdown-formatted answer are still drawn completely and correctly with region colours and the input border in place.
- Scripted and redirected output remains plain and unchanged, with no region colour and no input border added.

## Scope Boundaries

- Per-region colour for the current project, the task list, the current work area and the input window in the interactive session
- A visible border enclosing the input window
- Graceful, readable rendering when colour is unsupported or disabled
- Preserving the existing terminal behaviour of the interactive client while the new styling is present
- Changing how the engine records, orders or counts tasks and projects
- Redesigning the dialog, answers, diffs or markdown rendering beyond applying region colour and the input border
- Adding a theme, palette configuration or colour-selection command
- Changing the scripted or non-interactive output of the client
- Adding new commands or changing existing commands
- Replacing the terminal's own scrollback, selection or clipboard with an in-application mechanism
- Re-laying out the screen regions' positions or contents; only their visual distinction changes

## Risks

- Redrawing coloured regions in place can reintroduce the repeated status printing and the disappearing selection the owner already reported.
- Colours can be illegible on some terminal backgrounds, defeating the purpose of making the regions clearer.
- A terminal without colour support can end up less separable than the plain screen unless the fallback separators are actually present.
- The input frame can consume columns or rows on narrow terminals and squeeze answers or typed text.
- The real-terminal experience is proven separately from the client's own drawing; if that proof is skipped or stands in with simulated input, the feature is not proven.
- Colouring the current work area can conflict with the compact work-state section's own layout and make the two look like one region.

## Open Questions

- None.

## Assumptions

- The four regions exist as the current screen already lays them out; this task colours and frames them and does not move or restyle their content.
- The palette, the frame characters and the separators are left to implementation, provided the regions are immediately distinguishable and remain readable when colour is absent.
- Region colour applies to the whole region, including its heading or label and any placeholder or empty-state text such as the no-project statement.
- Colour is applied on every interactive drawing, not only on the first screen, and the existing discipline of drawing finished content once remains in force.
- When colour is unsupported or switched off, the client falls back to frames, separators or labels instead of dropping the distinction.
- No new user-facing setting or command is introduced for colours; the styling is inherent to the interactive screen.
- The result is judged from the interactive screen itself; the terminal's own scrollback, selection and clipboard remain the terminal's own.

## Related Documents

- docs/engine-contract.md
- releases/0.5.0/plan.md

## Revision History

- 1.0.0 — initial specification: per-region colour, bordered input window, no-colour fallback, and preservation of existing terminal behaviour.
- 1.1.0 — regrouped requirements and acceptance into four bounded work packages with integer indices and removed process and tooling detail from the specification.
- 1.2.0 — gave every work package its own title so each package is addressable.
