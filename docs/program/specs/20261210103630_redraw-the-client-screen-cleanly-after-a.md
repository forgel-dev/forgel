# Task Spec: Redraw the client screen cleanly after a terminal resize

## Document Information

| Field | Value |
|-------|-------|
| Feature | Redraw the client screen cleanly after a terminal resize |
| Project | — |
| Task | `20261210103630_redraw-the-client-screen-cleanly-after-a` |
| Plan | `20261210101435_make-the-forgel-code-terminal-client-red` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-10T14:29:34+00:00 |
| Source | Plan `20261210101435_make-the-forgel-code-terminal-client-red` |
| Author | Forgel requirements writer |

## Research

—

## Overview

After a terminal resize Forgel Code leaves stray frame characters and misplaced text at the bottom of the screen, so the owner cannot trust what is displayed. A previous formulation also required the client to re-lay out already-written dialogue at the new width while forbidding it to rewrite finished rows, which cannot both hold on a terminal that truncates rather than rewraps what it holds.

**Outcome:** When the task is done, resizing the terminal at any time leaves the client's own live region correct at the new size with no bottom artefacts, while finished dialogue is left to the terminal's own layout and is never rewritten, reprinted or duplicated; the input, colours, border and working-state section remain correct and usable, and the real-terminal resize verification passes and fails on regression.

## Product Intent

Make Forgel Code a genuinely usable, Claude Code-level interactive terminal client: a screen that stays correct when resized.

## User Experience

The owner resizes the window while the client is open; the live area reflows to the new width, nothing broken or stray remains at the bottom, finished history is not duplicated, scrolling and selection still work, and the input and working state remain in place and usable.

## Roadmap

—

## Goals

- Resizing the terminal leaves the live region correct for the new size with no leftover frame characters or misplaced text at the bottom.
- Finished dialogue stays untouched by the client and is neither duplicated nor lost, so scrollback and selection keep working.
- The input window, the established colours, the border and the working-state section survive a resize and stay usable.
- The real-terminal resize verification proves the behaviour and fails when it regresses.

## Non-Goals

- Redesigning the client's look or changing the established colours, border, identity display or working-state layout.
- Changing project selection modes, paste handling, agent questions or slash-command entry.
- Changing the engine or its command surface.
- Having the client re-lay out, rewrite or reprint finished dialogue; that layout belongs to the terminal.
- Changing how releases are audited or published.
- Requiring or accepting any automated check that reads a documentation file.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Bottom-of-screen artefacts on resize must be removed. | D-042; owner message 2026-12-10, item 1 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051; D-019, D-020, D-041 and the owner message of 2026-12-10 |
| — | The previously delivered screen, colour and real-terminal requirements stay in force. | D-041; the conversation about the client screen and the owner message of 2026-12-10 |
| — | The screen's regions — current project, task list, input window and current work — are visibly distinct with different colours, and the input window has a border. | D-035; owner message 'Замечания по Forgel Code', item 3 |
| — | The working-state section shows the current task, the last completed task with a completed count when there are any, and the next queued task with a remaining count when there are any, in at most two rows. | D-032; owner message 'Замечания по Forgel Code', item 1 |
| — | The task section shows only the current project; when no project is selected it says so instead of showing tasks of other projects. | D-033; owner message 'Замечания по Forgel Code', item 1 |
| — | On start the client shows an identity display with the engine version and the Forgel Code version. | D-034; owner message 'Замечания по Forgel Code', item 2 |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios. | D-019; owner message 2026-12-02 |
| — | Verification on stubs or simulated input does not count. | D-020; owner message 2026-12-02 |
| — | The client must not reprint the status message on ordinary terminal actions and must not make a selection vanish. | D-018; owner message 2026-12-02 |
| — | The client is a thin UI over the engine's commands and does not talk to a language model, read project files or run checks itself. | D-002; owner 2026-11-16 18:31 |
| — | The client takes nothing from the engine's internals and works only through its commands. | D-004; owner accepted the proposal 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: Live-region redraw — the client lays its own live region out again for the new width and height whenever the window is resized, grown, shrunk or resized repeatedly, so that once resizing stops that region is shown correctly for the final size.
- **FR-2**: Live-region redraw — after resizing, nothing stale remains at the bottom of the screen: no leftover frame characters, no broken or orphaned border fragments and no text placed outside the region it belongs to.
- **FR-3**: Live-region redraw — at every window size the live region stays inside the screen; when space is short the regions give way to one another instead of drawing outside the screen, over unrelated text or leaving stale content behind.
- **FR-4**: Live-region redraw — after a resize the input window keeps its border, the text already typed and a visible cursor, and ordinary typing and sending still work.
- **FR-5**: Finished dialogue — only the live region is laid out again by the client; rows of finished dialogue are never rewritten, reprinted or duplicated by the client and keep the layout the terminal gives them at the new width.
- **FR-6**: Finished dialogue — resizing while an answer or progress is already on screen neither restarts, duplicates nor cuts off text already shown, and later output continues in the correct region at the new width.
- **FR-7**: Finished dialogue — after a resize, scrolling and selecting text over finished dialogue work without the client reprinting a status message or drawing over the selection, and the selected text can be copied.
- **FR-8**: Finished dialogue — after a resize, typing in the input, moving within it with the arrow keys and sending ordinary text with Enter behave exactly as they did before the resize.

## User Stories

- As the owner, I want resizing the terminal to redraw the live area cleanly so that I can trust what I read.
- As the owner, I want finished history and my selection to survive a resize so that I can scroll and copy without losing context.
- As the owner, I want my input, the colours, the border and the working-state section to remain in place after a resize so that I can keep working without restarting.

## Acceptance Criteria

- **AC-1**: Growing, shrinking and repeatedly resizing the window in a real terminal leaves the live region shown at the new width with no stale glyphs, frame fragments, broken borders or misplaced text at the bottom, and the screen settles cleanly at the final size; judged by the declared real-terminal resize scenario.
- **AC-2**: At narrow and short terminal sizes the live region stays inside the screen, nothing is drawn over unrelated text or outside its region, and the input remains usable; judged by the declared real-terminal resize scenario.
- **AC-3**: After a resize the input window shows its border with the typed text and a visible cursor, and the current-project region, working-state section and current-work region keep their established colours and show correct state, including the current task, the last completed task with its completed count when there is one, the next queued task with its remaining count when there is one, or the plain statement that no project is selected; judged by the declared real-terminal resize scenario and, for the established appearance, by review.
- **AC-4**: Finished dialogue above the live region is not rewritten, reprinted or duplicated by the client during or after a resize, the earlier scrollback remains reachable and selected text can still be copied; judged by the declared real-terminal resize scenario.
- **AC-5**: A resize with an answer or progress already on screen does not restart, duplicate or cut off the text already shown, and later output appears at the new width in the correct region; judged by the declared real-terminal resize scenario.
- **AC-6**: After a resize, scrolling and selecting text do not reprint a status message over the selection, and typing, arrow movement and Enter sending ordinary text behave normally; judged by the declared real-terminal resize scenario.

## Work Packages

### 1. Live-region redraw at the new size
- Live-region redraw — the client lays its own live region out again for the new width and height whenever the window is resized, grown, shrunk or resized repeatedly, so that once resizing stops that region is shown correctly for the final size.
- Live-region redraw — after resizing, nothing stale remains at the bottom of the screen: no leftover frame characters, no broken or orphaned border fragments and no text placed outside the region it belongs to.
- Live-region redraw — at every window size the live region stays inside the screen; when space is short the regions give way to one another instead of drawing outside the screen, over unrelated text or leaving stale content behind.
- Live-region redraw — after a resize the input window keeps its border, the text already typed and a visible cursor, and ordinary typing and sending still work.
- Growing, shrinking and repeatedly resizing the window in a real terminal leaves the live region shown at the new width with no stale glyphs, frame fragments, broken borders or misplaced text at the bottom, and the screen settles cleanly at the final size; judged by the declared real-terminal resize scenario.
- At narrow and short terminal sizes the live region stays inside the screen, nothing is drawn over unrelated text or outside its region, and the input remains usable; judged by the declared real-terminal resize scenario.
- After a resize the input window shows its border with the typed text and a visible cursor, and the current-project region, working-state section and current-work region keep their established colours and show correct state, including the current task, the last completed task with its completed count when there is one, the next queued task with its remaining count when there is one, or the plain statement that no project is selected; judged by the declared real-terminal resize scenario and, for the established appearance, by review.

### 2. Finished dialogue untouched and the client still usable after a resize
- Finished dialogue — only the live region is laid out again by the client; rows of finished dialogue are never rewritten, reprinted or duplicated by the client and keep the layout the terminal gives them at the new width.
- Finished dialogue — resizing while an answer or progress is already on screen neither restarts, duplicates nor cuts off text already shown, and later output continues in the correct region at the new width.
- Finished dialogue — after a resize, scrolling and selecting text over finished dialogue work without the client reprinting a status message or drawing over the selection, and the selected text can be copied.
- Finished dialogue — after a resize, typing in the input, moving within it with the arrow keys and sending ordinary text with Enter behave exactly as they did before the resize.
- Finished dialogue above the live region is not rewritten, reprinted or duplicated by the client during or after a resize, the earlier scrollback remains reachable and selected text can still be copied; judged by the declared real-terminal resize scenario.
- A resize with an answer or progress already on screen does not restart, duplicate or cut off the text already shown, and later output appears at the new width in the correct region; judged by the declared real-terminal resize scenario.
- After a resize, scrolling and selecting text do not reprint a status message over the selection, and typing, arrow movement and Enter sending ordinary text behave normally; judged by the declared real-terminal resize scenario.

## End-to-end Scope

—

## Scope Boundaries

- Resize handling for the client's live region at any window size, including repeated growth and shrinking.
- A clean final screen after resizing, with no leftover frame characters, broken borders or misplaced text at the bottom.
- Preservation of finished dialogue, scrollback and text selection across a resize.
- Keeping the current-project region, the working-state section, the current-work region, the input window with its border and the established colours intact and correct through a resize.
- Real-terminal verification of the resize behaviour that fails on regression.
- Redesigning the client's look or changing the established colours, border, identity display or working-state layout.
- Changing project selection modes, paste handling, agent questions or slash-command entry.
- Changing the engine or its command surface.
- Having the client re-lay out, rewrite or reprint finished dialogue; that layout belongs to the terminal.
- Changing how releases are audited or published.
- Requiring or accepting any automated check that reads a documentation file.

## Risks

- If acceptance is read as requiring the client to re-lay out finished dialogue, this task again contradicts its own no-rewrite guarantee; this specification assigns finished-row layout to the terminal.
- Terminals behave differently: one that truncates finished rows leaves them at their earlier wrapping. That is expected behaviour of the terminal, not a client defect.
- Rapid resizing can leave stale live content if the final redraw does not reflect the settled size.
- Very narrow or short windows may not fit every region; the collapse must not draw outside the screen, overwrite unrelated text or leave artefacts.
- A redraw can reset colours, the input border or the working-state content, regressing appearance that has already been delivered.
- Reprinting the start-up identity display on resize would duplicate finished history and break scrollback.
- A resize while output is arriving can restart or truncate an answer that is already visible.
- Real-terminal verification can be slow and intermittent; replacing it with something simulated would leave the reported defect unproven.

## Open Questions

- None.

## Assumptions

- The live region the client keeps is the current-project region, the working-state section, the current-work region and the input window; the start-up identity display becomes finished output once it has been written.
- A terminal may reflow finished rows or truncate them; either outcome is acceptable for finished dialogue as long as the client neither rewrites nor duplicates those rows.
- Resize notifications may arrive in rapid succession; only the settled final size must be clean, and intermediate states need not be.
- The real-terminal resize scenario exercises growth, shrinking, repeated resizing, narrow and short sizes, a resize while text is already typed and a resize while output is already on screen; a state not exercised there is still covered by the requirement, but the real-terminal evidence for the resize surface is mandatory.
- Ordinary arrow and Enter behaviour in the input is already correct and is only required to survive a resize unchanged.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial task specification.
- 1.1.0 — Rewritten to resolve the rejection: only the live region is laid out again by the client, finished rows are left to the terminal and are never rewritten, reprinted or duplicated.
- 1.2.0 — Work packages given titles and regrouped so each package covers at most four acceptance criteria.
