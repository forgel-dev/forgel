# Task Spec: Run one live session screen with a streaming answer

## Document Information

| Field | Value |
|-------|-------|
| Feature | Run one live session screen with a streaming answer |
| Project | — |
| Task | `20261130233039_run-one-live-session-screen-with-a-strea` |
| Plan | `20261130230805_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T23:30:39+00:00 |
| Source | Plan `20261130230805_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The client behaves like a console wrapper: no part of a reply is visible until a whole turn is finished, the screen is a single linear prompt loop, there is no place for an answer in progress and no indication of whether the agent is working, finished or waiting. The owner cannot read a partial answer, cannot tell a finished turn from an answer still being produced, and sees nothing until the turn is over.

**Outcome:** Starting the client opens one session screen instead of a prompt loop. Finished turns are written into the conversation once and stay readable when the owner scrolls back. The answer currently being produced grows progressively in a live area above the input line, and a status line states whether the agent is working, has finished or is waiting for the owner. No turn is held back until it is complete, and the input line and status line stay available for the whole session.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle: a live, non-serial conversation in which the answer appears while the owner reads and types, instead of a single ask-answer console flow. Only the client is rebuilt; the engine stays as published and the client stays a thin front end over it.

## User Experience

The owner starts the client and lands directly in a working session: an input line at the bottom, a status line saying what the agent is doing, finished turns above it as permanent conversation, and a live area where the current answer appears piece by piece. The owner reads the answer as it arrives, moves back through what was already said without losing the running answer, and always sees whether the agent is busy, done or waiting for input.

## Roadmap

—

## Goals

- Starting the client opens one live session screen instead of a prompt loop.
- The answer currently being produced is visible progressively and never withheld until the turn completes.
- Finished turns are written into the conversation once and stay readable afterwards.
- The status line always says whether the agent is working, finished or waiting.
- The input line and status line stay visible and usable while answers arrive, including for long answers and busy turns.

## Non-Goals

- Interrupting an answer in progress and holding a message typed while the agent works (covered by a later part of this backlog)
- Keyboard editing behaviour: cursor movement, line and word editing, unlimited-length paste and input history (covered by a later part of this backlog)
- Markdown rendering of replies (covered by a later part of this backlog)
- Showing each action the agent performs with its target and result (covered by a later part of this backlog)
- Showing file changes as diffs and confirming them inside the session (covered by a later part of this backlog)
- Saving the dialog so that it survives a restart and continues in the same context (covered by a later part of this backlog)
- The session's own wording and localization
- Any change to the engine or to its published behaviour
- Changing the client's non-interactive command surface

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: The interactive client lives in a separate public repository in the same organization as the engine. | User, 2026-11-16 21:14; project user decision log |
| — | D-002: The client is a thin front end over the engine; model access, the sandbox, the independent checks and the decisions taken around results stay in the engine, and the client neither acts on the model nor on project content itself. | User, 2026-11-16 18:31; project user decision log |
| — | D-004: The client's working name is Forgel Code; it is a standalone client that follows a Pareto 20/80 scope and does not depend on the engine's internals. | User accepted the proposal, 2026-11-16 18:34; project user decision log |
| — | D-005: The client repository is public and lives in the same organization as the engine. | User, 2026-11-16 21:14; project user decision log |
| — | An interrupted answer is kept and marked as interrupted, and a message typed while the agent works is accepted and processed as soon as the current answer ends, so nothing is lost. | Owner decision carried into this backlog; implemented by the turn-lifecycle part of the backlog that follows this one |

## Functional Requirements

- **FR-1**: The client opens one continuous session screen made of the conversation so far, a live answer area, a status line and an input line, instead of a sequence of one-off prompts whose output appears only after a whole turn.
- **FR-2**: From the moment a request is submitted, whatever part of the answer has arrived is visible and is extended as more of it arrives; no part of an answer is withheld until the turn ends.
- **FR-3**: When a turn ends, its content joins the conversation, is written there once, remains complete and readable when the owner moves back through the conversation later, and is never rewritten or repeated by later turns.
- **FR-4**: The live answer area holds only the turn currently being produced; content of earlier turns never reappears in it.
- **FR-5**: The status line states that the agent is working while a turn is in progress, that the turn has finished when it completes and that the client waits for the owner when idle, and it changes at each of these transitions without further owner action.
- **FR-6**: The conversation, the live answer area, the status line and the input line are separate regions: growth of the answer or of the conversation never overwrites the input line or the status line, and moving back through the conversation never removes the answer being produced.
- **FR-7**: The input line is present and accepts text for the next message at all times while the session is open, including while an answer is being produced.
- **FR-8**: When an answer is very long or a single turn produces many lines, the session stays usable: the input line and the status line remain visible and the conversation can still be browsed without losing the answer being produced.

## User Stories

- As the owner, I want the answer to appear while it is being produced so that I can start reading instead of staring at an empty screen.
- As the owner, I want finished turns to stay in place and remain readable when I move back through the conversation so that I can follow the work as a conversation.
- As the owner, I want a status line that tells me whether the agent is working, finished or waiting for me so that I know whether anything is expected from me.
- As the owner, I want the input line to stay available and readable at all times so that I can prepare the next message whenever I am ready, even during a long answer.

## Acceptance Criteria

- **AC-1**: Starting the client shows one session screen with the conversation, the live answer area, the status line and the input line present, and no one-off prompt loop (review).
- **AC-2**: With a request submitted, part of the answer is already visible before the turn completes, and more of it appears while the turn continues (review).
- **AC-3**: When a turn completes, its content appears once in the conversation and is still complete and readable after the owner moves back through the conversation following later turns (review).
- **AC-4**: After a turn has finished, later output never rewrites or repeats it, and the live answer area never shows an earlier turn again (review).
- **AC-5**: The status line shows working during a turn, finished at its end and waiting when idle, and changes at each transition without owner action (review).
- **AC-6**: While the answer grows and while the owner moves back through the conversation, the input line and the status line remain intact and no region overwrites another (review).
- **AC-7**: Text can be typed into the input line while an answer is being produced, and the typed text is neither lost nor overwritten (review).
- **AC-8**: With an answer spanning many screens and a turn producing many lines, the input line and the status line stay visible and the conversation remains browsable (review).

## Work Packages

### 1. One session screen with a progressively produced answer
- The client opens one continuous session screen made of the conversation so far, a live answer area, a status line and an input line, instead of a sequence of one-off prompts whose output appears only after a whole turn.
- From the moment a request is submitted, whatever part of the answer has arrived is visible and is extended as more of it arrives; no part of an answer is withheld until the turn ends.
- When a turn ends, its content joins the conversation, is written there once, remains complete and readable when the owner moves back through the conversation later, and is never rewritten or repeated by later turns.
- The live answer area holds only the turn currently being produced; content of earlier turns never reappears in it.
- Starting the client shows one session screen with the conversation, the live answer area, the status line and the input line present, and no one-off prompt loop (review).
- With a request submitted, part of the answer is already visible before the turn completes, and more of it appears while the turn continues (review).
- When a turn completes, its content appears once in the conversation and is still complete and readable after the owner moves back through the conversation following later turns (review).
- After a turn has finished, later output never rewrites or repeats it, and the live answer area never shows an earlier turn again (review).

### 2. Status line, separate regions and an always-available input line
- The status line states that the agent is working while a turn is in progress, that the turn has finished when it completes and that the client waits for the owner when idle, and it changes at each of these transitions without further owner action.
- The conversation, the live answer area, the status line and the input line are separate regions: growth of the answer or of the conversation never overwrites the input line or the status line, and moving back through the conversation never removes the answer being produced.
- The input line is present and accepts text for the next message at all times while the session is open, including while an answer is being produced.
- The status line shows working during a turn, finished at its end and waiting when idle, and changes at each transition without owner action (review).
- While the answer grows and while the owner moves back through the conversation, the input line and the status line remain intact and no region overwrites another (review).
- Text can be typed into the input line while an answer is being produced, and the typed text is neither lost nor overwritten (review).

### 3. Long answers and busy turns stay usable
- When an answer is very long or a single turn produces many lines, the session stays usable: the input line and the status line remain visible and the conversation can still be browsed without losing the answer being produced.
- With an answer spanning many screens and a turn producing many lines, the input line and the status line stay visible and the conversation remains browsable (review).

## Scope Boundaries

- One continuous session screen with conversation, live answer area, status line and input line
- Progressive display of the answer currently being produced in a live area above the input line
- Finished turns written into the conversation once and readable afterwards when the owner moves back through it
- A status line reflecting working, finished and waiting-for-the-owner states
- Region separation so that the live answer, the conversation, the status line and the input line never overwrite one another
- Keeping the input line and status line visible and the session usable for long answers and for turns that produce many lines
- Interrupting an answer in progress and holding a message typed while the agent works (covered by a later part of this backlog)
- Keyboard editing behaviour: cursor movement, line and word editing, unlimited-length paste and input history (covered by a later part of this backlog)
- Markdown rendering of replies (covered by a later part of this backlog)
- Showing each action the agent performs with its target and result (covered by a later part of this backlog)
- Showing file changes as diffs and confirming them inside the session (covered by a later part of this backlog)
- Saving the dialog so that it survives a restart and continues in the same context (covered by a later part of this backlog)
- The session's own wording and localization
- Any change to the engine or to its published behaviour
- Changing the client's non-interactive command surface

## Risks

- Whether an answer appears progressively or only after the turn completes cannot be judged from a finished transcript alone; the evidence must come from live use of a session.
- If an answer reaches the client only once it is complete, the client can at best pace its display locally, and the goal of never waiting for a whole turn is missed.
- Changing the size of the session view during an answer can leave the screen unreadable if the regions do not accommodate the new width.
- Long answers and turns producing many lines can leave the input line and the status line outside the visible area, which the acceptance forbids.
- The judgement that the whole session reads as an interactive agent environment belongs to a later part of this backlog; this task must not be credited with it.
- Presenting the new session surface through shared paths can regress the client's existing non-interactive behaviour.

## Open Questions

- None.

## Assumptions

- An answer reaches the client in pieces that can be shown as they come; this task guarantees the client's display behaviour, not how the engine produces the pieces.
- The session screen remains the default surface when the client is started in a project.
- The owner moves back through the conversation with the ordinary browsing behaviour of the session, so finished turns remain reachable there.
- The live answer area sits above the input line and the status line sits directly next to the input line.
- Progressive display, status transitions and the availability of the input line are judged from live use of a session, since a finished turn alone cannot show that nothing was withheld.
- An owner who types while an answer is being produced keeps the typed text; sending it is covered by a later part of this backlog.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial task specification: one live session screen with a progressively produced answer, region separation, status line and finished turns kept in the conversation.
- 1.1.0 — 2026-11-30 — Respec: requirements and acceptance grouped into cohesive work packages with titles, residual non-functional wording removed.
