# Task Spec: Jedem Bildschirmbereich eine eigene Farbe geben und das Eingabefenster umranden

## Document Information

| Field | Value |
|-------|-------|
| Feature | Jedem Bildschirmbereich eine eigene Farbe geben und das Eingabefenster umranden |
| Project | — |
| Task | `20261205175634_jedem-bildschirmbereich-eine-eigene-farb` |
| Plan | `20261205174242_rework-the-forgel-code-terminal-client-s` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-05T17:56:34+00:00 |
| Source | Plan `20261205174242_rework-the-forgel-code-terminal-client-s` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The released Forgel Code client draws its whole screen in one undifferentiated colour, so the owner cannot tell the current project, the task list, the current work and the input window apart, and nothing marks where typing happens. The owner asked for the screen's regions to be visually distinct, each in its own colour, with the input window enclosed in a border — without disturbing the behaviour already won back: only the input window is redrawn in place, nothing above it is rewritten, and typing, scrolling, selecting and copying keep working.

**Outcome:** In a real terminal the client's screen is separated by colour: the current project, the task list, the current work and the input window each appear in its own colour and never blur into one another, and the input window is enclosed by a visible border that makes it obvious where the owner is typing. The in-place drawing rule still holds — nothing above the input window is rewritten — so a mouse selection stays and copies, scrolling produces no repeated status output, and typed characters appear at once. The client's real-terminal end-to-end verification observes these colours and this border in what the installed client actually writes, and still fails on repeated status output, a vanishing selection or a delayed keystroke.

## Product Intent

Forgel Code should behave like a polished terminal application rather than a console that dumps engine output: the owner should be able to tell at a glance which part of the screen is the project, which is the task list, which is the current work and where they are typing, instead of reading one undifferentiated stream of text. The client already behaves like a terminal application of the kind the owner asked for and must keep that behaviour: nothing added for sectioning may disturb typing, scrolling, selecting or copying.

## User Experience

The owner starts the client in a real terminal and immediately sees the screen divided into recognisable parts: the current project, the task list, the current work and the input window each rendered in a different colour, and the input window drawn inside a visible border so the eye lands on it without hunting. While the owner types, scrolls, selects and copies, the screen stays still: no status line repeats, the selection keeps its highlight, and characters appear as they are typed. This replaces the current flat, single-colour layout in which the parts of the screen run together.

## Roadmap

—

## Goals

- The owner can tell the current project, the task list, the current work and the input window apart at a glance, each in its own colour.
- The owner always sees where they are typing, because the input window is enclosed in a visible border.
- The in-place drawing rule is preserved, so typing, scrolling, selecting and copying behave exactly as they did before the change.
- The real-terminal end-to-end verification observes the colours and the border on the installed client and keeps failing on repeated status output, a vanishing selection and a delayed keystroke.

## Non-Goals

- Adding the startup identity block (ASCII logo with the engine version and the client version) and its verification — delivered by another task of the same release; this task neither adds it nor verifies it, and does not stand in for it
- Adding the compact working-state section that replaces the full completed-task history, with its counts and its no-project statement — delivered by another task of the same release; this task only colours such content as its region once it exists
- Changing how the engine records, orders or counts tasks and projects
- Redesigning the dialog, the answers, the changes shown for files or the formatted rendering beyond the sectioning asked for
- Any change to the scripted or non-interactive output of the client, which stays plain
- Adding new commands or changing existing ones

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-031: The screen's regions — current project, task list, input window and current work — are made visibly distinct with different colours, and the input window has a border. | Owner's message, remark 3; recorded in the release request and the user decision log |
| — | D-018: The current client is unusable in a real terminal because scrolling or selection reprints the status message, the selection immediately disappears so text cannot be copied, and typed characters lag; these defects must be fixed rather than worked around. | Owner message, 2026-12-02 |
| — | D-019: Verification must be a full end-to-end run in a real terminal covering the main usage scenarios — typing text, entering commands, scrolling, selection and copying, and the different answer formats such as changed files and formatted prose. | Owner message, 2026-12-02 |
| — | D-020: Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | Owner message, 2026-12-02, recorded as an explicit non-acceptance of stand-in verification |
| — | D-107: A respec issue is binding — the rewritten requirements remove the rejected option and stay consistent with the acceptance; the writer decides the remaining details and never leaves an open alternative. | Project instructions |

## Functional Requirements

- **FR-1**: Region colouring, R1: in an interactive terminal session the current project, the task list, the current work and the input window are each drawn in a colour different from the other three, and each colour keeps its text readable against the terminal's default background.
- **FR-2**: Region colouring, R2: colour is carried by what a piece of content represents, so every row the session shows for the project carries the project's colour, every row for the task list carries the task list's colour, every row of the current work carries its colour, and the input rows carry the input window's colour, whichever part of the session produced them.
- **FR-3**: Region colouring, R3: where the terminal reports no colour support, or the owner has asked for no colour, the session still runs and shows no colouring at all, and the regions stay tellable apart from their textual labels and from the input window's border.
- **FR-4**: Input window border, R4: the input window is enclosed by a visible border — a continuous boundary above the input rows and one below them, drawn across the width available to the input — so the owner sees where the input begins and ends.
- **FR-5**: Input window border, R5: the border holds for a single-line input, for a multi-line input and when the typed text wraps past the visible height, and the caret stays inside the border in every one of those cases.
- **FR-6**: Input window border, R6: the input window is the only framed part of the screen; no other region acquires a frame of its own.
- **FR-7**: Drawing discipline, R7: redrawing stays confined to the input window — a keystroke, a growing answer, a window resize, a scroll and a mouse selection never rewrite, clear or repeat a row the session already wrote above the input window, and an idle session writes nothing.
- **FR-8**: Drawing discipline, R8: a mouse selection in the terminal persists and can be copied, including over the bordered input window and over the coloured regions.
- **FR-9**: Drawing discipline, R9: typed characters appear without a visible delay with the colours and the border in place, and no status line is printed again on scrolling, on mouse selection or on a window resize.
- **FR-10**: Content fidelity, R10: answers that show changes to files or formatted prose are still drawn with the same content and structure once the colours and the border are added; the sectioning changes appearance, not the answers.
- **FR-11**: Verification, R11: the client's real-terminal end-to-end verification observes the four region colours and the input border in what the installed client actually writes to a real terminal session of the real client against the real engine, and remains failing for repeated status output, a vanishing selection and a delayed keystroke.

## User Stories

- As the owner, I want the current project, the task list, the current work and the input window each in its own colour, so that I can tell the parts of the screen apart at a glance instead of reading one undifferentiated stream.
- As the owner, I want the input window enclosed in a visible border, so that I can see immediately where I am typing.
- As the owner, I want the colours and border to leave typing, scrolling, selecting and copying exactly as they are, so that the improvement does not bring back the defects that made the client unusable.
- As the owner, I want answers that show changes to files and answers of formatted prose still drawn correctly with the new colours and border, so that the sectioning changes appearance and not content.
- As the owner, I want the real-terminal verification to prove these colours and this border on the installed client, so that I am not told it works when it was never exercised that way.

## Acceptance Criteria

- **AC-1**: Region colouring, A1: in a real terminal session of the real client against the real engine, what the client writes shows the current project, the task list, the current work and the input window in four mutually different, readable colours; judged by the real-terminal end-to-end run and by review of the terminal output it captures.
- **AC-2**: Region colouring, A2: in a real terminal session where colour is unavailable or colour is turned off, the session runs normally, shows no colouring, and the four regions are still told apart by their labels and the input border; judged by the real-terminal end-to-end run and by review.
- **AC-3**: Input window border, A3: in a real terminal session the input window is enclosed by a visible boundary above and below its rows across the available width, for a single-line input, for a multi-line input and for text that wraps past the visible height, with the caret always inside the border; judged by the real-terminal end-to-end run.
- **AC-4**: Input window border, A4: in the same real terminal session no other region is enclosed by a frame; judged by review of the captured terminal output.
- **AC-5**: Drawing discipline, A5: through keystrokes, a growing answer, window resizes, scrolling and mouse selection in a real terminal, no row above the input window is rewritten and no status output repeats; judged by the client's own checks together with the real-terminal end-to-end run.
- **AC-6**: Drawing discipline, A6: in a real terminal a mouse selection made over the dialog, over the bordered input window and over the coloured regions stays highlighted and can be copied; judged by the real-terminal end-to-end run.
- **AC-7**: Drawing discipline, A7: in a real terminal each typed character appears at once with the colours and border present, and an idle session writes nothing; judged by the real-terminal end-to-end run.
- **AC-8**: Content fidelity, A8: in a real terminal an answer that shows changes to files and an answer of formatted prose are drawn with the same content and structure as before the sectioning, with the colours and border in place; judged by the real-terminal end-to-end run and by review of the captured output.
- **AC-9**: Verification, A9: the real-terminal end-to-end verification is shown to fail when a region loses its distinct colour or the input border disappears, and it still fails for repeated status output, a vanishing selection and a delayed keystroke; judged by review of the scenarios it exercises and of the failures it produces for those regressions.

## Work Packages

### 1. Region colouring
- Region colouring, R1: in an interactive terminal session the current project, the task list, the current work and the input window are each drawn in a colour different from the other three, and each colour keeps its text readable against the terminal's default background.
- Region colouring, R2: colour is carried by what a piece of content represents, so every row the session shows for the project carries the project's colour, every row for the task list carries the task list's colour, every row of the current work carries its colour, and the input rows carry the input window's colour, whichever part of the session produced them.
- Region colouring, R3: where the terminal reports no colour support, or the owner has asked for no colour, the session still runs and shows no colouring at all, and the regions stay tellable apart from their textual labels and from the input window's border.
- Region colouring, A1: in a real terminal session of the real client against the real engine, what the client writes shows the current project, the task list, the current work and the input window in four mutually different, readable colours; judged by the real-terminal end-to-end run and by review of the terminal output it captures.
- Region colouring, A2: in a real terminal session where colour is unavailable or colour is turned off, the session runs normally, shows no colouring, and the four regions are still told apart by their labels and the input border; judged by the real-terminal end-to-end run and by review.

### 2. Input window border
- Input window border, R4: the input window is enclosed by a visible border — a continuous boundary above the input rows and one below them, drawn across the width available to the input — so the owner sees where the input begins and ends.
- Input window border, R5: the border holds for a single-line input, for a multi-line input and when the typed text wraps past the visible height, and the caret stays inside the border in every one of those cases.
- Input window border, R6: the input window is the only framed part of the screen; no other region acquires a frame of its own.
- Input window border, A3: in a real terminal session the input window is enclosed by a visible boundary above and below its rows across the available width, for a single-line input, for a multi-line input and for text that wraps past the visible height, with the caret always inside the border; judged by the real-terminal end-to-end run.
- Input window border, A4: in the same real terminal session no other region is enclosed by a frame; judged by review of the captured terminal output.

### 3. Drawing discipline
- Drawing discipline, R7: redrawing stays confined to the input window — a keystroke, a growing answer, a window resize, a scroll and a mouse selection never rewrite, clear or repeat a row the session already wrote above the input window, and an idle session writes nothing.
- Drawing discipline, R8: a mouse selection in the terminal persists and can be copied, including over the bordered input window and over the coloured regions.
- Drawing discipline, R9: typed characters appear without a visible delay with the colours and the border in place, and no status line is printed again on scrolling, on mouse selection or on a window resize.
- Drawing discipline, A5: through keystrokes, a growing answer, window resizes, scrolling and mouse selection in a real terminal, no row above the input window is rewritten and no status output repeats; judged by the client's own checks together with the real-terminal end-to-end run.
- Drawing discipline, A6: in a real terminal a mouse selection made over the dialog, over the bordered input window and over the coloured regions stays highlighted and can be copied; judged by the real-terminal end-to-end run.
- Drawing discipline, A7: in a real terminal each typed character appears at once with the colours and border present, and an idle session writes nothing; judged by the real-terminal end-to-end run.

### 4. Content fidelity and real-terminal proof
- Content fidelity, R10: answers that show changes to files or formatted prose are still drawn with the same content and structure once the colours and the border are added; the sectioning changes appearance, not the answers.
- Verification, R11: the client's real-terminal end-to-end verification observes the four region colours and the input border in what the installed client actually writes to a real terminal session of the real client against the real engine, and remains failing for repeated status output, a vanishing selection and a delayed keystroke.
- Content fidelity, A8: in a real terminal an answer that shows changes to files and an answer of formatted prose are drawn with the same content and structure as before the sectioning, with the colours and border in place; judged by the real-terminal end-to-end run and by review of the captured output.
- Verification, A9: the real-terminal end-to-end verification is shown to fail when a region loses its distinct colour or the input border disappears, and it still fails for repeated status output, a vanishing selection and a delayed keystroke; judged by review of the scenarios it exercises and of the failures it produces for those regressions.

## Scope Boundaries

- Assigning each of the four screen regions — current project, task list, current work and input window — its own colour, mutually different from the other three
- Enclosing the input window in a visible border that sets it apart from everything above it
- Colouring regions by what they represent, so content belonging to a region carries that region's colour whoever produced it
- Keeping the in-place drawing rule: only the input window is redrawn, nothing above it is rewritten
- Continuing to render changed files and formatted prose correctly with the new colours and border present
- Extending the client's real-terminal end-to-end verification to observe the region colours and the input border, and to keep failing on repeated status output, a vanishing selection and a delayed keystroke
- Adding the startup identity block (ASCII logo with the engine version and the client version) and its verification — delivered by another task of the same release; this task neither adds it nor verifies it, and does not stand in for it
- Adding the compact working-state section that replaces the full completed-task history, with its counts and its no-project statement — delivered by another task of the same release; this task only colours such content as its region once it exists
- Changing how the engine records, orders or counts tasks and projects
- Redesigning the dialog, the answers, the changes shown for files or the formatted rendering beyond the sectioning asked for
- Any change to the scripted or non-interactive output of the client, which stays plain
- Adding new commands or changing existing ones

## Risks

- Drawing a coloured header or border again in place can bring back the repeated status output and the lost selection that the previous release fixed.
- The border adds rows that must be drawn again on every keystroke; if it is drawn as part of what lies above the input, rows above the input get rewritten and a selection made there is lost.
- Colours chosen without regard to the terminal's default background can make text unreadable, trading one unusable screen for another.
- A terminal without colour support can leave the regions indistinguishable if the border and the labels do not carry the separation.
- The verification may end up observing a stand-in rather than the installed client's real terminal output, in which case colour support is never actually proved.
- The real-terminal verification can become unstable under load, and an unstable check is never a pass.
- This task delivers only the region separation; if the tasks adding the startup identity block and the compact working-state section do not land, the release as a whole still misses the owner's other remarks even though this task passes.
- The dialog and the current work may still be confused with each other if their difference rests on hue alone and not on the position and structure of what they show.

## Open Questions

- None.

## Assumptions

- The four named regions map onto the screen as follows: the current project is where the session states which project is in use; the task list is where it states the tasks of that project; the current work is where the dialog and the answer being produced appear; the input window is where the owner composes a message.
- Which colour each region gets is the implementer's choice, as long as the four are mutually distinct and readable; the owner named no palette.
- Showing the input window's border again as the owner types counts as redrawing the input window, never as drawing above it.
- Whether the terminal shows colour is taken from what the terminal itself reports together with the owner's wish for no colour; a terminal without colour degrades to labels and the border rather than failing.
- The startup identity block and the compact working-state section arrive from other tasks of the same release; whatever content they write is coloured as its region once it exists, but this task neither adds nor verifies them.
- When a region has nothing to show — for example a project with no tasks — it still carries its colour while stating that fact instead of disappearing.

## Related Documents

- docs/engine-contract.md
- README.md
- CHANGELOG.md
- releases/0.5.0/plan.md
- releases/0.5.0/release.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the task giving each screen region its own colour and the input window a visible border, with the in-place drawing rule preserved and proved by the client's real-terminal end-to-end verification
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages, removed implementation detail from every field, and restated verification as observed behaviour rather than a check
- 1.2.0 — gave each work package an explicit title and removed the remaining process and repository wording from the acceptance and decision sources
