# Task Spec: Bound the history shown on client startup

## Document Information

| Field | Value |
|-------|-------|
| Feature | Bound the history shown on client startup |
| Project | — |
| Task | `20261214190835_bound-the-history-shown-on-client-startu` |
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

On start Forgel Code prints the accumulated conversation history into the terminal until it fills the whole window, which makes the opening screen unreadable and leaves the working regions and the input area outside the visible screen.

**Outcome:** Starting Forgel Code with any amount of recorded history shows only a bounded, readable recent portion of that history; the logo, versions, coloured regions, work state and bordered input remain visible; the complete stored history stays available during the session; and live messages after startup are not affected by the startup bound.

## Product Intent

Forgel Code must feel like Claude Code: it opens uncluttered with a readable, limited amount of history instead of being flooded by the whole accumulated history, while keeping its established startup identity and screen regions.

## User Experience

The owner starts Forgel Code in a real terminal with a long prior conversation. The screen opens with only a limited recent part of the history, so the logo, both versions, the distinct coloured regions, the compact work-state section and the bordered input area are all visible. The owner can still scroll back to older history in the session, and any new messages or live work output after startup appear normally.

## Roadmap

—

## Goals

- Open Forgel Code with a readable, bounded amount of prior history instead of filling the terminal.
- Keep the input area, the compact work-state section, the logo and both versions visible on startup.
- Keep the full stored history intact and reachable during the session.
- Demonstrate the bounded startup screen in a real interactive terminal and fail if history again floods the startup screen.

## Non-Goals

- Limiting or clipping live conversation messages and live work output after startup.
- Deleting, shortening or rewriting stored history.
- Changing the engine, its commands or its message contract.
- Fixing window-resize redraw artifacts, the structured task list, the in-flight action indicator, the agent question UI, slash-command entry, paste behaviour or project modes; those are separate work.
- Adding pagination, search or a history browser beyond the existing ability to scroll the displayed history.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | On start the displayed history must be limited and must not fill the terminal. | D-068, owner's message item 3 |
| — | On start the client shows an ASCII logo together with the engine version and the Forgel Code version. | D-030 and D-034, owner's remarks |
| — | The screen regions are visibly distinct with different colours, and the input window has a border. | D-031 and D-035, owner's remarks |
| — | Real-terminal end-to-end verification is mandatory, does not accept stub or simulated input as evidence, and must fail on regression. | D-051, D-071, and earlier D-019, D-020 |
| — | The client remains a thin UI over the engine's parameterized commands and does not perform engine work itself. | D-002 |
| — | Tests that read documentation text are forbidden; documentation correctness is judged by review. | D-023 |

## Functional Requirements

- **FR-1**: When Forgel Code starts with pre-existing conversation history whose displayed content would exceed the terminal window, the initial screen shows only a bounded, readable portion of the most recent history instead of the whole history; the amount shown does not grow with the stored history and does not occupy the whole terminal window, leaving the input area and the work-state region visible.
- **FR-2**: The startup bound holds for any terminal height and width and for any amount of stored history, including histories far larger than the window; starting in a small terminal never moves the input area or the work-state region outside the visible screen.
- **FR-3**: Bounding is display-only: stored history is neither deleted nor shortened, and older entries not shown at startup remain reachable by scrolling the displayed history during the session.
- **FR-4**: Messages and work output that arrive after startup are not subject to the startup bound and are displayed normally.
- **FR-5**: The startup screen continues to show the existing ASCII logo, the engine version, the client version, visually distinct coloured regions and a bordered input area; bounding the history must not remove, duplicate, overlap or misplace them.
- **FR-6**: When there is no history, or the history fits within the bound, the startup screen is unchanged from existing behaviour, with no truncation marker, placeholder or extra blank content introduced by the bound.

## User Stories

- As the owner, I want the client to open with only a limited recent part of the history so that the startup screen stays readable instead of being flooded.
- As the owner, I want the full stored history to remain available while I work so that limiting the startup view does not lose anything.
- As the owner, I want the logo, both versions, coloured regions and bordered input to remain visible on startup so that the client keeps its established appearance.
- As the owner, I want messages sent after startup to appear normally so that live conversation and live work output are not clipped by the startup limit.

## Acceptance Criteria

- **AC-1**: Starting the client in a real interactive terminal on the full product stack with a recorded history long enough to exceed the window shows only a bounded recent portion of that history; the input area and the work-state region remain visible, the window is not wholly filled by history, and the verification fails if startup again floods the screen with history.
- **AC-2**: Across several terminal sizes, including a short and a narrow window, the same long history does not overfill the startup screen: the input area remains visible and no region overlaps or lies outside the visible screen.
- **AC-3**: After startup, scrolling the displayed history exposes older entries, and the complete stored history remains intact and unchanged.
- **AC-4**: After startup, a newly sent message and newly arriving live work output are shown in full and are not clipped by the startup bound.
- **AC-5**: Starting with a long history still shows the ASCII logo, both versions, the distinct coloured regions and the bordered input area, judged on the startup screen in a real terminal.
- **AC-6**: Starting with empty or short history produces the same readable startup screen as before, without a truncation marker, placeholder or extra blank content.

## Work Packages

### 1. Bounded startup history
- When Forgel Code starts with pre-existing conversation history whose displayed content would exceed the terminal window, the initial screen shows only a bounded, readable portion of the most recent history instead of the whole history; the amount shown does not grow with the stored history and does not occupy the whole terminal window, leaving the input area and the work-state region visible.
- The startup bound holds for any terminal height and width and for any amount of stored history, including histories far larger than the window; starting in a small terminal never moves the input area or the work-state region outside the visible screen.
- Bounding is display-only: stored history is neither deleted nor shortened, and older entries not shown at startup remain reachable by scrolling the displayed history during the session.
- Messages and work output that arrive after startup are not subject to the startup bound and are displayed normally.
- Starting the client in a real interactive terminal on the full product stack with a recorded history long enough to exceed the window shows only a bounded recent portion of that history; the input area and the work-state region remain visible, the window is not wholly filled by history, and the verification fails if startup again floods the screen with history.
- Across several terminal sizes, including a short and a narrow window, the same long history does not overfill the startup screen: the input area remains visible and no region overlaps or lies outside the visible screen.
- After startup, scrolling the displayed history exposes older entries, and the complete stored history remains intact and unchanged.
- After startup, a newly sent message and newly arriving live work output are shown in full and are not clipped by the startup bound.

### 2. Startup identity and regions preserved
- The startup screen continues to show the existing ASCII logo, the engine version, the client version, visually distinct coloured regions and a bordered input area; bounding the history must not remove, duplicate, overlap or misplace them.
- When there is no history, or the history fits within the bound, the startup screen is unchanged from existing behaviour, with no truncation marker, placeholder or extra blank content introduced by the bound.
- Starting with a long history still shows the ASCII logo, both versions, the distinct coloured regions and the bordered input area, judged on the startup screen in a real terminal.
- Starting with empty or short history produces the same readable startup screen as before, without a truncation marker, placeholder or extra blank content.

## End-to-end Scope

—

## Scope Boundaries

- Bounding the pre-existing conversation history displayed on the initial client screen.
- Keeping the full stored history intact and reachable during the session.
- Preserving the existing startup identity, versions, coloured regions, work-state section and bordered input area.
- Real-terminal verification of the bounded startup screen with long history and different window sizes.
- Limiting or clipping live conversation messages and live work output after startup.
- Deleting, shortening or rewriting stored history.
- Changing the engine, its commands or its message contract.
- Fixing window-resize redraw artifacts, the structured task list, the in-flight action indicator, the agent question UI, slash-command entry, paste behaviour or project modes; those are separate work.
- Adding pagination, search or a history browser beyond the existing ability to scroll the displayed history.

## Risks

- Implementers may confuse conversation history with the compact task work-state section or with live progress output, and bound the wrong thing; this task bounds only the pre-existing history shown at startup.
- A fixed bound independent of terminal size could still fill a small terminal or move the input area outside the visible screen; the bound must keep the input and work-state regions visible at every terminal size.
- A display bound could accidentally truncate or discard stored history instead of only limiting the initial view; stored history must stay complete and reachable.
- Existing real-terminal startup coverage may not include a history long enough to exceed the window; the behaviour still requires real-terminal verification with such history, and a missing check is a verification gap.
- Applying the bound to messages arriving after startup would hide live work; live output must remain unaffected.
- Changing the startup layout could regress the previously delivered logo, versions, coloured regions or input border.

## Open Questions

- None.

## Assumptions

- The history that must be bounded is the previously recorded conversation and session transcript shown at client startup, not the compact task work-state section delivered earlier.
- The bound is a purely visual startup bound and may adapt to the terminal dimensions; its exact size is left to implementation so long as the input area and work-state region stay visible.
- The complete stored history remains available in the session and can be reached by the already delivered scrolling behaviour.
- No new user setting is required to control the bound.
- The engine already supplies enough stored history for the client to display a bounded recent portion without engine changes.
- Real-terminal verification covers client startup with a history long enough to overflow the window, and the bounded-history behaviour is additionally checked against long recorded history and multiple terminal sizes.

## Related Documents

- docs/engine-contract.md

## Revision History

- 1.0.0 — Initial specification for bounding the history shown on Forgel Code startup.
- 1.1.0 — Grouped requirements and acceptance into two work packages and removed implementation detail from the requirement text.
- 1.2.0 — Added titles to the work packages.
- 1.3.0 — Removed implementation wording from the problem, requirements, acceptance and risks.
