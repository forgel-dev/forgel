# Task Spec: Paint one session screen with separate regions

## Document Information

| Field | Value |
|-------|-------|
| Feature | Paint one session screen with separate regions |
| Project | — |
| Task | `20261201000618_paint-one-session-screen-with-separate-r` |
| Plan | `20261130234209_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:06:18+00:00 |
| Source | Plan `20261130234209_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The interactive session currently renders as an append-only stream: the conversation, the answer being produced, the composer and the work state share one linear flow, so each new piece of content displaces the ones before it and nothing stays in place on the visible screen. Until the session occupies one composed screen with separate regions, the client cannot behave like an agent environment, and the later work on live answers, action display and file changes has no surface to draw on.

**Outcome:** Opening the interactive session fills the visible screen with one continuously composed layout made of distinct regions — the conversation, the answer currently being produced, the composer with its visible cursor, and a state line — that update without leaving stale or duplicated content, wrap to the width available at the moment, and scroll so earlier conversation stays reachable while the newest part remains visible.

## Product Intent

Forgel Code must be a real interactive agent environment on top of the Forgel engine, functionally comparable to Claude Code by the 20/80 principle — the key requirement every earlier iteration failed by shipping a linear ask-answer console. The composed screen is the foundation of that parity: the reference product keeps the dialog, the running answer, the work state and the input visible together instead of printing one line after another.

## User Experience

The owner starts the client in a repository and sees one screen that stays put: the dialog above, the answer being produced below it, the input line with a visible cursor, and a state line telling what the agent is doing. Typing does not disturb the rest of the screen, long content wraps instead of running off the edge, the owner can move back through earlier conversation and return to the newest part, and the input stays usable the whole time.

## Roadmap

—

## Goals

- Replace the append-only line stream of the session with one continuously composed screen.
- Give the session separate, non-overlapping regions for the dialog, the answer being produced, the composer with its cursor, and the work state.
- Lay out every region to the width available at the moment and keep the layout intact when that width changes.
- Make earlier conversation reachable by scrolling while the newest content and the input stay usable.
- Keep the state line and the composer visible and readable at all times during the session.

## Non-Goals

- Displaying an answer incrementally while it is produced, interrupting it, and accepting the next message while it is in progress — delivered by the later streaming task of the same milestone.
- Rendering replies as marked-up text — delivered by the later markup task.
- Displaying the agent's actions and their results — delivered by the later action-display task.
- Showing file changes as diffs and confirming them inside the session — delivered by the later diff task.
- Keeping the dialog across a restart and continuing it in the same context — delivered by the later history task.
- Changing the rule that the client is a thin surface over the engine's parameterized operations.
- Any change to the engine or to the client's non-interactive operation surface.
- A pixel-identical reproduction of another product's screen, colours or key bindings that the owner did not ask for.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized operations; the model, sandbox, checks, review and release approval stay in the engine. | D-002, user decision log |
| — | The base parameterized command surface stays in the engine; the separate client replaces the interactive chat mode. | D-003, user decision log |
| — | The client is named Forgel Code, is installed as one command, follows a Pareto 20/80 scope and imports nothing from the engine. | D-004, user decision log |
| — | Work proceeds in order: engine operations first, then the client repository, then removal of the replaced chat mode from the engine. | D-006, user decision log |
| — | The single free-text entry point is the engine's say operation; every client-facing operation is parameterized and the active project is an engine-side session. | D-007, user decision log |

## Functional Requirements

- **FR-1**: When the interactive session opens, the visible screen shows at the same time a conversation region, a region for the answer currently being produced, a composer carrying the owner's text with a visible cursor, and a state line for the work state.
- **FR-2**: Content shown in one region never appears within the area of another region, never erases or duplicates content of another region, and dialog turns keep their chronological order while other regions change.
- **FR-3**: An update replaces the previous picture of the screen completely, leaving no stale fragment, half-written line, repeated line or leftover text from an earlier update.
- **FR-4**: An update that happens while the owner is typing preserves the composer's text, the cursor position inside that text and the current content of the state line.
- **FR-5**: All screen content is laid out to the width available at the moment, so no line extends beyond the visible width and nothing is cut off at the edge.
- **FR-6**: When the available width changes while the session is open, the screen re-lays out to the new width without losing the shown dialog, the answer region's content or the composer's text.
- **FR-7**: A single unbroken run of characters longer than the available width remains fully readable across successive lines instead of being truncated or dropped.
- **FR-8**: The composer grows with multi-line input up to a bounded share of the screen, while the conversation and the state line both remain visible.
- **FR-9**: By default the conversation region shows the newest content, and the owner can move back to earlier turns and forward again to the newest.
- **FR-10**: Scrolling reaches the whole dialog retained for the session, and while the owner is scrolled back the composer and the state line remain visible and usable.
- **FR-11**: Content that arrives while the owner is scrolled back does not move the view away from the position the owner chose, and returning to the newest position shows that incoming content.
- **FR-12**: The conversation occupies exactly the space left by the other regions and never appears within the area of the composer or the state line, including when the answer region grows or shrinks.
- **FR-13**: The state line states what the session is doing and which project or session it is working in, and stays visible and readable for as long as the session is open.
- **FR-14**: The screen's own interface wording follows the owner's language, while the text the owner types reaches the engine exactly as typed, neither altered nor translated.
- **FR-15**: Every region stays usable when an answer is very long, when the conversation holds many turns and when the available width is small.

## User Stories

- As the owner, I want the session to occupy one composed screen with separate regions so that I can read the dialog, watch what the agent is doing and edit my next message at the same time.
- As the owner, I want long content to wrap to the space I actually have instead of running off the edge so that nothing the agent produced becomes unreadable.
- As the owner, I want to scroll back through the conversation and return to the newest part without losing my place in the input so that a long session stays workable.
- As the owner, I want the input line and the state line to stay visible while the rest of the screen changes so that I always know where I am typing and what is happening.

## Acceptance Criteria

- **AC-1**: In a fresh session the screen shows the conversation, the answer region, the composer with a visible cursor and the state line at the same time; judged by review.
- **AC-2**: While the answer region and the conversation change, content from one region never appears within the area of another region and dialog turns keep their chronological order; judged by review of a real session.
- **AC-3**: After several successive updates, including updates made while the owner types, no stale fragment, half-written line or repeated line remains anywhere on the screen, and the composer's text, cursor position and state line are unchanged; judged by review of a real session.
- **AC-4**: The screen reads as one composed application layout with separate regions, not as an append-only stream of printed lines; judged by review.
- **AC-5**: With the available width small and with it large, no line is cut off at the edge and no content runs past the visible width; judged by review of a real session.
- **AC-6**: Changing the available width while the session is open keeps the dialog, the answer region and the composer's text intact and re-lays them out to the new width; judged by review of a real session.
- **AC-7**: A request containing a single unbroken run of characters longer than the available width is shown in full across successive lines; judged by review.
- **AC-8**: With several lines entered in the composer, the composer stops growing at its bounded share and both the conversation and the state line remain visible; judged by review.
- **AC-9**: The owner can move back through earlier turns and forward to the newest content while the composer and the state line stay visible throughout; judged by review of a real session.
- **AC-10**: While the owner is scrolled back, newly arriving content does not change the shown position, and returning to the newest position shows that content; judged by review.
- **AC-11**: The conversation never appears within the area of the composer or the state line, including when the answer region grows or shrinks; judged by review of a real session.
- **AC-12**: With many turns and a very long answer, the owner can move to the beginning and back without losing content or leaving the screen unreadable; judged by review.
- **AC-13**: The state line names the session's current work state and the project or session in use, stays readable at all times and updates when the work state changes; judged by review of a real session.
- **AC-14**: The session's own wording appears in the owner's language, and a typed request containing that same wording reaches the engine unaltered; judged by review.
- **AC-15**: With a narrow screen, a very long answer and many turns, all regions remain visible and the composer still accepts and displays input; judged by review.

## Work Packages

### 1. One composed screen with separate regions
- When the interactive session opens, the visible screen shows at the same time a conversation region, a region for the answer currently being produced, a composer carrying the owner's text with a visible cursor, and a state line for the work state.
- Content shown in one region never appears within the area of another region, never erases or duplicates content of another region, and dialog turns keep their chronological order while other regions change.
- An update replaces the previous picture of the screen completely, leaving no stale fragment, half-written line, repeated line or leftover text from an earlier update.
- An update that happens while the owner is typing preserves the composer's text, the cursor position inside that text and the current content of the state line.
- In a fresh session the screen shows the conversation, the answer region, the composer with a visible cursor and the state line at the same time; judged by review.
- While the answer region and the conversation change, content from one region never appears within the area of another region and dialog turns keep their chronological order; judged by review of a real session.
- After several successive updates, including updates made while the owner types, no stale fragment, half-written line or repeated line remains anywhere on the screen, and the composer's text, cursor position and state line are unchanged; judged by review of a real session.
- The screen reads as one composed application layout with separate regions, not as an append-only stream of printed lines; judged by review.

### 2. Layout that follows the available width
- All screen content is laid out to the width available at the moment, so no line extends beyond the visible width and nothing is cut off at the edge.
- When the available width changes while the session is open, the screen re-lays out to the new width without losing the shown dialog, the answer region's content or the composer's text.
- A single unbroken run of characters longer than the available width remains fully readable across successive lines instead of being truncated or dropped.
- The composer grows with multi-line input up to a bounded share of the screen, while the conversation and the state line both remain visible.
- With the available width small and with it large, no line is cut off at the edge and no content runs past the visible width; judged by review of a real session.
- Changing the available width while the session is open keeps the dialog, the answer region and the composer's text intact and re-lays them out to the new width; judged by review of a real session.
- A request containing a single unbroken run of characters longer than the available width is shown in full across successive lines; judged by review.
- With several lines entered in the composer, the composer stops growing at its bounded share and both the conversation and the state line remain visible; judged by review.

### 3. Scrolling the conversation inside the screen
- By default the conversation region shows the newest content, and the owner can move back to earlier turns and forward again to the newest.
- Scrolling reaches the whole dialog retained for the session, and while the owner is scrolled back the composer and the state line remain visible and usable.
- Content that arrives while the owner is scrolled back does not move the view away from the position the owner chose, and returning to the newest position shows that incoming content.
- The conversation occupies exactly the space left by the other regions and never appears within the area of the composer or the state line, including when the answer region grows or shrinks.
- The owner can move back through earlier turns and forward to the newest content while the composer and the state line stay visible throughout; judged by review of a real session.
- While the owner is scrolled back, newly arriving content does not change the shown position, and returning to the newest position shows that content; judged by review.
- The conversation never appears within the area of the composer or the state line, including when the answer region grows or shrinks; judged by review of a real session.
- With many turns and a very long answer, the owner can move to the beginning and back without losing content or leaving the screen unreadable; judged by review.

### 4. Work state, owner's language and heavy sessions
- The state line states what the session is doing and which project or session it is working in, and stays visible and readable for as long as the session is open.
- The screen's own interface wording follows the owner's language, while the text the owner types reaches the engine exactly as typed, neither altered nor translated.
- Every region stays usable when an answer is very long, when the conversation holds many turns and when the available width is small.
- The state line names the session's current work state and the project or session in use, stays readable at all times and updates when the work state changes; judged by review of a real session.
- The session's own wording appears in the owner's language, and a typed request containing that same wording reaches the engine unaltered; judged by review.
- With a narrow screen, a very long answer and many turns, all regions remain visible and the composer still accepts and displays input; judged by review.

## Scope Boundaries

- One continuously composed session screen with four distinct regions: conversation, the answer being produced, the composer with a visible cursor, and a state line.
- Updating the screen without leaving stale fragments, duplicated lines or partly written content from an earlier update.
- Laying out every region to the width available at the moment and re-laying out when that width changes.
- Bounded growth of the composer, so a multi-line entry never takes the state line or the conversation out of view.
- Scrolling the conversation back through the retained dialog and forward to the newest content without disturbing the other regions.
- Keeping the state line visible and readable throughout the session, showing the work state and the session's identity.
- Wording of the screen's own interface text in the owner's language while the owner's request reaches the engine unaltered.
- Displaying an answer incrementally while it is produced, interrupting it, and accepting the next message while it is in progress — delivered by the later streaming task of the same milestone.
- Rendering replies as marked-up text — delivered by the later markup task.
- Displaying the agent's actions and their results — delivered by the later action-display task.
- Showing file changes as diffs and confirming them inside the session — delivered by the later diff task.
- Keeping the dialog across a restart and continuing it in the same context — delivered by the later history task.
- Changing the rule that the client is a thin surface over the engine's parameterized operations.
- Any change to the engine or to the client's non-interactive operation surface.
- A pixel-identical reproduction of another product's screen, colours or key bindings that the owner did not ask for.

## Risks

- No description of the reference product's screen was recorded beyond the owner's list of capabilities; its arrangement, styling and exact behaviour were not documented, so the layout is decided from these requirements and may differ from what the owner remembers.
- A partly presented screen can still be seen on a slow terminal or a slow connection even when each update is correct.
- Width handling can be wrong for wide, combining or zero-width characters and for content containing tabs, which would break the wrapping guarantee.
- Because answers arrive complete here, regions built for a finished answer may need rework when answers arrive in pieces in the following task.
- A width change arriving in the middle of an update can leave the layout inconsistent if the width used is out of date.
- Composer growth and the conversation's remaining space can conflict on short screens, leaving too little room for either.
- The milestone order puts this screen before streaming, actions and file changes; a layout that cannot be extended by those tasks would stall the whole milestone on rework.

## Open Questions

- None.

## Assumptions

- The four regions are arranged vertically as conversation on top, answer region below it, composer under that and a single state line at the bottom; the owner did not specify an arrangement, and any arrangement is acceptable as long as every acceptance criterion holds.
- The state line stays a single line so that it can never be scrolled away or hidden behind other content.
- The composer grows with its content only up to a bounded share of the screen and keeps its earlier content reachable within itself, so a large entry cannot take the rest of the screen away.
- Scrolling is driven by ordinary keyboard navigation; the owner did not specify particular keys.
- The dialog shown by the regions is the dialog of the current session; keeping it after a restart belongs to the later history task.
- Because an answer arrives complete in this task, the answer region shows the whole answer at once; showing it as it arrives belongs to the later streaming task.
- Colours, borders and decoration are not required for this task; distinguishability of the regions and an uninterrupted picture are.
- The owner's language for the screen's own wording is the language the owner writes in, as the session already handles it.

## Related Documents

- README.md

## Revision History

- 1.0.0 — initial specification of the session screen with separate regions for this task; streaming, markup, actions, diffs and durable history recorded as non-goals delivered by sibling tasks of the same milestone.
- 1.1.0 — requirements and acceptance grouped into four cohesive work packages; implementation detail removed and the layout, scrolling and state wording stated as observable behaviour only.
- 1.2.0 — every work package carries its title and integer index lists only; no other content changed.
- 1.3.0 — remaining mechanical wording removed from the problem, scope and assumptions; overlap rules restated as what the owner sees.
