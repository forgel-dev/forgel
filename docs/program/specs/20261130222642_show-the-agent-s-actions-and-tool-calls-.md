# Task Spec: Show the agent's actions and tool calls in the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show the agent's actions and tool calls in the session |
| Project | — |
| Task | `20261130222642_show-the-agent-s-actions-and-tool-calls-` |
| Plan | `20261130220006_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T22:26:42+00:00 |
| Source | Plan `20261130220006_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Forgel Code client renders an answer as one block of final text, so the owner sees the conclusion but not the work behind it. During an answer the agent performs steps and calls, yet the session shows neither which steps were taken, nor what each acted on, nor its result. That makes the dialogue read as a one-shot ask-answer console rather than an interactive agent environment comparable to the reference the owner named.

**Outcome:** During a session the owner sees each action the agent performs, in the order it happened, together with what the action acted on and its result. Actions are interleaved with the answer as it is produced, remain visible after the answer completes, survive scroll-back and a client restart, and are clearly distinguishable from the agent's prose and the owner's own messages. A failed action is shown as failed rather than hidden.

## Product Intent

Forgel Code is a terminal client over the Forgel agent that behaves like Claude Code by the 20/80 principle. The model, sandbox, checks, review and releases stay on the agent side, which reports its work while it happens, and the client renders that work. Showing every action and call, not only the final answer, is part of that interactive-agent parity.

## User Experience

Working in a repository, the owner asks the agent to do something and reads the answer as it arrives. Beside or beneath the streamed text, each step the agent takes appears in order — what it touched and what came back — so the owner can follow the work instead of guessing it. The owner scrolls back later and still sees those steps, restarts the client and the earlier steps and dialog are still there, continues in the same context, and can tell a successful step from a failed one at a glance.

## Roadmap

—

## Goals

- The session shows the agent's actions and calls, in order, with their target and result, instead of showing only the final answer.
- The action display coexists with the answer as it is produced, with later scroll-back, and across a restart, without losing or overwriting actions.
- The owner can tell the work apart from the answer, and a failed action apart from a successful one.

## Non-Goals

- Rendering file changes as diffs and confirming or rejecting them in the session (a separate task)
- Markdown rendering of the agent's prose (a separate task)
- The keyboard-driven input editor, multiline entry and input history (separate tasks)
- Changing the agent side, its behaviour, or how it performs, checks and reports its work
- Changing the existing non-interactive usage surface
- Making the client perform, reproduce or invent actions, or do any of the agent's work itself
- A pixel-identical reproduction of another product's screen

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: The interactive client lives in a separate public repository in the same organization as the engine. | User, 2026-11-16 21:14 |
| — | D-002: The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks, and the model, sandbox, QA, review and release approval stay in the engine. | User, 2026-11-16 18:31 |
| — | D-003: The base parameterized command line stays in the engine; the separate client replaces the interactive chat mode. | User, 2026-11-16 18:31 |
| — | D-004: The client's working name is Forgel Code, installed as forgel-code, following a Pareto 20/80 scope and importing nothing from the engine. | User accepted the proposal, 2026-11-16 18:34 |
| — | D-005: The client repository is public and lives in the same organization as the engine (forgel-dev). | User, 2026-11-16 21:14 |
| — | D-006: Work proceeds in order — machine-readable engine commands first, then the client repository and the console move, then removal of the replaced chat mode from the engine. | User accepted the proposal, 2026-11-16 18:34 |
| — | D-007: The single free-text engine entry point is forgel say; every client-facing operation is a parameterized command with an optional single JSON object on stdout, with the active project as an engine-side session. | User accepted the proposal, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: R1: During an answer, every action the agent performs is shown in the session in the order it occurred, with what the action acted on and its result.
- **FR-2**: R2: Actions are interleaved with the answer text as it is produced, at the point in the answer where they occur, not only collected after the answer.
- **FR-3**: R3: Actions already shown remain visible after the answer completes and can be reached by scrolling back.
- **FR-4**: R4: Actions are persisted with the dialog so that after the client is restarted the earlier actions are still shown and a new message continues in the same context.
- **FR-5**: R5: Actions are visually distinguishable from the agent's prose and from the owner's messages.
- **FR-6**: R6: The state of an action is visible while it is in progress and after it completes; a failed action is shown as failed with a readable result or reason and is never hidden or shown as successful.
- **FR-7**: R7: When many actions happen within one answer, or the session shows a long answer, earlier actions are not lost, overwritten or truncated and the session stays usable.
- **FR-8**: R8: When an answer performs no actions, no empty action display appears.
- **FR-9**: R9: The session's own wording around actions follows the owner's language while the recorded target and result text is shown as the agent reported it.

## User Stories

- As the owner of a repository, I want to see each step the agent takes, in order, with what it touched and what came back, so that I can follow the work instead of only reading the final answer.
- As the owner, I want the steps to stay visible when I scroll back or restart the client and continue in the same context, so that the dialog shows the work that produced the answer.

## Acceptance Criteria

- **AC-1**: A1: While the agent works, each action it performs is shown with its target and its result, in the order the actions happened.
- **AC-2**: A2: With a live answer, the actions appear interleaved with the answer text at the points they occur.
- **AC-3**: A3: After the answer completes, the actions remain visible and can be reached by scrolling back.
- **AC-4**: A4: After restarting the client, the earlier actions are shown and a new message continues in the same context.
- **AC-5**: A5: A failed action is shown as failed with a readable result or reason, distinct from a successful action.
- **AC-6**: A6: When many actions happen in one answer, the earlier actions remain intact and the session stays usable.
- **AC-7**: A7: An answer that performs no actions shows no empty action display.
- **AC-8**: A8: The displayed actions are distinguishable from the agent's prose and from the owner's messages.

## Work Packages

### 1. Live action display
- R1: During an answer, every action the agent performs is shown in the session in the order it occurred, with what the action acted on and its result.
- R2: Actions are interleaved with the answer text as it is produced, at the point in the answer where they occur, not only collected after the answer.
- R8: When an answer performs no actions, no empty action display appears.
- A1: While the agent works, each action it performs is shown with its target and its result, in the order the actions happened.
- A2: With a live answer, the actions appear interleaved with the answer text at the points they occur.
- A7: An answer that performs no actions shows no empty action display.

### 2. Persistence and scroll-back
- R3: Actions already shown remain visible after the answer completes and can be reached by scrolling back.
- R4: Actions are persisted with the dialog so that after the client is restarted the earlier actions are still shown and a new message continues in the same context.
- A3: After the answer completes, the actions remain visible and can be reached by scrolling back.
- A4: After restarting the client, the earlier actions are shown and a new message continues in the same context.

### 3. Failure state and distinguishability
- R5: Actions are visually distinguishable from the agent's prose and from the owner's messages.
- R6: The state of an action is visible while it is in progress and after it completes; a failed action is shown as failed with a readable result or reason and is never hidden or shown as successful.
- R9: The session's own wording around actions follows the owner's language while the recorded target and result text is shown as the agent reported it.
- A5: A failed action is shown as failed with a readable result or reason, distinct from a successful action.
- A8: The displayed actions are distinguishable from the agent's prose and from the owner's messages.

### 4. Resilience under many actions
- R7: When many actions happen within one answer, or the session shows a long answer, earlier actions are not lost, overwritten or truncated and the session stays usable.
- A6: When many actions happen in one answer, the earlier actions remain intact and the session stays usable.

## Scope Boundaries

- Displaying each action the agent performs during an answer, in the order it occurred
- Showing, for each action, what it acted on and its result
- Interleaving actions with the answer as it is produced, at the points they occur
- Keeping shown actions visible after the answer completes and in scroll-back
- Persisting actions with the dialog so a restarted client shows them and continues the same context
- Distinguishing actions from the agent's prose and from the owner's messages
- Showing an action in progress and after it completes, and showing a failed action as failed with its result
- Keeping earlier actions intact when many actions happen in one answer or the session holds a long answer
- Not showing an empty action display when an answer performs no actions
- Wording the session in the owner's language while recorded target and result text is shown as the agent reported it
- Rendering file changes as diffs and confirming or rejecting them in the session (a separate task)
- Markdown rendering of the agent's prose (a separate task)
- The keyboard-driven input editor, multiline entry and input history (separate tasks)
- Changing the agent side, its behaviour, or how it performs, checks and reports its work
- Changing the existing non-interactive usage surface
- Making the client perform, reproduce or invent actions, or do any of the agent's work itself
- A pixel-identical reproduction of another product's screen

## Risks

- If the agent's reported work does not carry each action with its target and result, the session cannot show them from the client side alone; that reporting is outside this change.
- Interleaving actions as they arrive with the answer and supporting scroll-back can cause actions or text to overwrite each other.
- Very long answers or many actions can make earlier actions hard to reach.
- Wide or non-Latin characters in targets and results can break alignment and readability.
- Making actions look like prose, or prose look like actions, would fail distinguishability even when the content is present.

## Open Questions

- Whether the agent already reports each action with its target and its result while an answer is produced; if it reports only the final answer, this client task alone cannot show the work and needs that reporting on the agent side.

## Assumptions

- The agent reports each action it performs, with its target and outcome, while the answer is produced; the client renders what it receives and does not generate actions.
- An action or call means any work step the agent reports while answering, since the agent side owns the sandbox, checks, review and release decisions.
- The dialog, including actions, persists so a restart shows the same conversation and continues it.
- Similarity to the reference product the owner named means the behaviour described here, not a pixel-identical copy of its screen.
- The session's own labels and wording follow the owner's language, while recorded target and result text is shown as reported.

## Related Documents

- docs/engine-contract.md
- CHANGELOG.md

## Revision History

- 1.0.0 — 2026-11-30 — Initial specification for the task showing the agent's actions and calls in the interactive session.
- 1.1.0 — 2026-11-30 — Split requirements and acceptance into cohesive work packages of at most four acceptance criteria.
- 1.2.0 — 2026-11-30 — Gave each work package a title and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions.
- 1.3.0 — 2026-11-30 — Reworded the risk about long answers so it states the observable effect instead of an implementation step.
