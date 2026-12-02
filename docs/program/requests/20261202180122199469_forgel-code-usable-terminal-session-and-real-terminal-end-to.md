# Feature: Forgel Code: usable terminal session and real-terminal end-to-end verification

## Document Information

| Field | Value |
|-------|-------|
| Feature | Forgel Code: usable terminal session and real-terminal end-to-end verification |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-02T18:01:22+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- None recorded.

## Overview

The owner reports that the released Forgel Code client cannot be used in practice: almost any terminal action (scrolling, selecting text) makes the status message print again, a mouse selection immediately disappears so text cannot be copied, and typed characters appear with a visible delay of roughly half a second. The owner suspects the interactive behaviour was never exercised in a real terminal and asks for a full end-to-end verification that drives the real client in a real terminal (container-based or equivalent) through the main usage scenarios: typing text, entering commands, scrolling, selecting and copying, and the different answer formats such as diffs and markdown. The request is to make the client behave like a normal terminal application and to prove it with real-terminal end-to-end verification that fails when these basic behaviours regress.

## Product Intent

Forgel Code is the owner's everyday interactive terminal client over the Forgel engine, aiming at the experience of Claude Code. The owner wants to open it in a repository and work in it like in any well-behaved terminal application: typing is instant, the screen is stable, the terminal's own scrolling and text selection work, and everything the client promises in its answers (diffs, markdown and code, long output, multiline input, continued session) actually works in a real terminal. The owner does not accept verification that only exercises simulated input; the released experience must be proven in a real terminal.

## User Experience

The owner runs the client in a terminal inside a repository. Typed characters appear as they are typed; nothing is redrawn or reprinted because of typing, idling or resizing the window. Scrolling through earlier output with the mouse wheel or keys shows the earlier content normally, without extra status lines appearing and without duplication. Selecting text with the mouse keeps the selection while dragging and after the button is released, and the selected text can be copied into the system clipboard. Everything the client offers works in that session: multi-line input, commands, a detailed view of tool activity, diffs shown with a confirmation step, markdown and code without broken formatting, and continuing an earlier conversation. This replaces the current behaviour where the session is unusable in a normal terminal and where that was never checked in a real terminal.

## Roadmap

- Stop the repeated status output and constant redrawing: typing, idling, scrolling and resizing produce no extra printed lines and no flicker.
- Restore standard terminal behaviours: scrolling through earlier output and keeping a mouse text selection so the selected text can be copied.
- Make input immediate: typed characters appear without a perceptible delay.
- Confirm, and repair where needed, every interactive capability the client promises (multi-line input, commands, detailed activity view, diffs with confirmation, markdown and code, long output, continued session) inside a real terminal session.
- Add automated end-to-end verification that runs the real client in a real terminal session and covers typing, commands, scrolling, selection and copying, diffs, markdown and code, long output, multi-line input and session continuation.
- Make that verification fail when any of these basic behaviours regress.

## Goals

- Typed characters appear in the interface as they are typed, without a perceptible delay.
- Typing, idling, scrolling, selecting text or resizing the terminal window does not print or reprint the status or informational message.
- Any status or informational message about the current session appears once for the state it describes and is not repeated while that state does not change.
- The interface does not flicker or redraw visibly in response to typing, idling, scrolling, selection or window resizing.
- Scrolling to earlier output shows that earlier content as it was produced, without duplication, reordering or interleaved repeated lines.
- A text selection made with the mouse or trackpad stays visible while the pointer moves and after the button is released, and is not cleared by the client's own output.
- Selected text can be copied into the system clipboard by the usual means of the terminal, and the copied content equals the text that was selected.
- Resizing the terminal window keeps the current view readable and does not produce repeated output or a corrupted view.
- Interrupting the running activity returns to the prompt with a usable view, and the session can continue afterwards.
- Everything the client offers works in a real terminal session: entering and editing text, submitting commands, reading the detailed activity view, reading a diff before confirming it, reading markdown and code with correct formatting, reading output longer than the window, multi-line input, and continuing an earlier conversation.
- A delivery of the client includes an automated end-to-end verification that drives the real client in a real terminal session and covers at least typing text, entering commands, scrolling through earlier output, selecting and copying text, a diff with confirmation, a markdown and code answer, output longer than the window, multi-line input and session continuation.
- The end-to-end verification reports a failure when the client prints a repeated status message on scrolling or selection, when a selection is lost, when typing is perceptibly delayed, when formatting is broken, or when an offered capability does not respond.
- The end-to-end verification uses the real interactive client and a real terminal session; simulated input sources or stand-in components that bypass the client's own screen handling do not satisfy this requirement.

## Non-Goals

- None stated.

## User Decisions

| — | No explicit user decisions were recorded in this conversation. | — |

## Functional Requirements

- **FR-1**: Typed characters appear in the interface as they are typed, without a perceptible delay.
- **FR-2**: Typing, idling, scrolling, selecting text or resizing the terminal window does not print or reprint the status or informational message.
- **FR-3**: Any status or informational message about the current session appears once for the state it describes and is not repeated while that state does not change.
- **FR-4**: The interface does not flicker or redraw visibly in response to typing, idling, scrolling, selection or window resizing.
- **FR-5**: Scrolling to earlier output shows that earlier content as it was produced, without duplication, reordering or interleaved repeated lines.
- **FR-6**: A text selection made with the mouse or trackpad stays visible while the pointer moves and after the button is released, and is not cleared by the client's own output.
- **FR-7**: Selected text can be copied into the system clipboard by the usual means of the terminal, and the copied content equals the text that was selected.
- **FR-8**: Resizing the terminal window keeps the current view readable and does not produce repeated output or a corrupted view.
- **FR-9**: Interrupting the running activity returns to the prompt with a usable view, and the session can continue afterwards.
- **FR-10**: Everything the client offers works in a real terminal session: entering and editing text, submitting commands, reading the detailed activity view, reading a diff before confirming it, reading markdown and code with correct formatting, reading output longer than the window, multi-line input, and continuing an earlier conversation.
- **FR-11**: A delivery of the client includes an automated end-to-end verification that drives the real client in a real terminal session and covers at least typing text, entering commands, scrolling through earlier output, selecting and copying text, a diff with confirmation, a markdown and code answer, output longer than the window, multi-line input and session continuation.
- **FR-12**: The end-to-end verification reports a failure when the client prints a repeated status message on scrolling or selection, when a selection is lost, when typing is perceptibly delayed, when formatting is broken, or when an offered capability does not respond.
- **FR-13**: The end-to-end verification uses the real interactive client and a real terminal session; simulated input sources or stand-in components that bypass the client's own screen handling do not satisfy this requirement.

## User Stories

- None stated.

## Acceptance Criteria

- **AC-1**: In a real terminal session, typing a sentence shows each character as it is typed, with no perceptible delay between keypress and appearance.
- **AC-2**: In a real terminal session, scrolling up and down through the session output adds no extra status or informational lines and shows earlier content unchanged.
- **AC-3**: In a real terminal session, idling and resizing the window produce no repeated output and no visible flicker or corrupted view.
- **AC-4**: In a real terminal session, a selection made with the pointer remains after release and the copied text matches the selected text.
- **AC-5**: In a real terminal session, a diff is shown before it is confirmed, markdown and code are formatted correctly, and output longer than the window can be read by scrolling.
- **AC-6**: In a real terminal session, multi-line input is entered and submitted, an interrupt returns to a usable prompt, and an earlier conversation continues.
- **AC-7**: The automated real-terminal end-to-end verification runs the scenarios above and passes on a correct client; when any of the reported defects is reintroduced the verification fails.
- **AC-8**: Repository review confirms that the offered capabilities were each exercised in the real-terminal verification rather than through simulated input.

## Work Packages

—

## Scope Boundaries

- The verification must drive the actual interactive client in an actual terminal session; a container-based terminal environment is acceptable, a simulated input source is not.
- Terminals in ordinary use must benefit: the default macOS terminal, iTerm2 and common Linux xterm-compatible terminals.
- The verification must be reproducible on the project's machines without a human watching the screen.
- The engine's behaviour and answers stay unchanged; this is about the client's terminal experience.

## Risks

- None stated.

## Open Questions

- None.

## Assumptions

- The repeated status output comes from the client refreshing the session state on a timer and reprinting the status line; rendering must become event-driven and only on actual change.
- Standard xterm-compatible behaviour for scrollback, pointer selection and clipboard is expected, rather than a custom selection mechanism inside the client.
- A containerised terminal environment with a virtual display is acceptable for the automated verification, and the environment provides a clipboard service.
- Perceptible delay means a character appearing after the keypress is noticeable to a person typing normally.
- A status message may appear once per state change and must not be repeated while the state stays the same.
- Existing repository checks stay in place and are extended, not weakened.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-02 — Initial request recorded.
