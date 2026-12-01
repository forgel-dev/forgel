# Task Spec: Show the agent's actions and tool calls in the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show the agent's actions and tool calls in the session |
| Project | — |
| Task | `20261201003935_show-the-agent-s-actions-and-tool-calls-` |
| Plan | `20261201001510_forgel-code-interactive-agent-environmen` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:39:35+00:00 |
| Source | Plan `20261201001510_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Today the interactive session shows only the agent's replies. The owner cannot see which actions the agent performed while producing an answer, in which order, or with what result, so the work has to be guessed from the final text — the habit that makes a session read as a plain ask-answer console instead of an agent environment.

**Outcome:** In the interactive session every action the agent performs during an answer appears as its own visible entry, in the order it happened, naming what the action was applied to and how it ended, with a failed action visibly different from a successful one. Entries appear while the answer is still being produced and stay part of the dialog when the owner scrolls back, and the session stays truthful and usable when action details are missing, unreadable or extremely long.

## Product Intent

Forgel Code must be a real interactive agent environment, functionally comparable to Claude Code by the 20/80 principle. Following what the agent does step by step belongs to that intent: the owner watches the agent work instead of inferring it from the finished answer.

## User Experience

The owner writes a request and, as the agent works, sees each step appear in the dialog next to the streaming answer: what the agent is touching and how that step ended, with a failure standing out at a glance. The answer keeps arriving and the input line stays usable, so the owner can keep reading, scroll back or type the next message without waiting. Scrolling back over that answer shows the same steps in their original order with the same outcomes. When steps are not available or cannot be read, the session says so plainly instead of inventing them and stays ready for the next message.

## Roadmap

—

## Goals

- The owner can follow every step the agent takes during an answer, in order, with its target and its outcome, without inferring it from the final text.
- The steps live in the same session dialog as the replies and do not interrupt the live behaviour of the session.
- The session stays truthful and usable when action details are absent, unreadable or extremely long.

## Non-Goals

- Deciding which actions the agent performs or how those actions are produced and reported; that behaviour is unchanged by this work.
- Showing file changes as diffs and confirming or rejecting them inside the session; a separate piece of work.
- Markup rendering of the reply text, keyboard editing of the input line and the overall screen composition; each is a separate piece of work.
- Showing the transcript of a conversation after the session has been restarted; that belongs to the context and history work.
- Changing the existing non-interactive behaviour of the client.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client is a separate public product in the same organisation as the first, so this display work belongs to the session side only. | D-001, D-005 (user decision log) |
| — | The client is a thin interface over the engine: it does not call the model, read project files or run checks itself; it shows what is reported to it. | D-002 (user decision log) |
| — | The client is called Forgel Code and follows a Pareto 20/80 scope while remaining functionally comparable to Claude Code in what the owner can do. | D-004 (user decision log) |
| — | The engine may be changed in this release when a required behaviour cannot otherwise be delivered; this display task itself changes only the interactive session. | Owner, conversation 2026-11-30 |

## Functional Requirements

- **FR-1**: Every action the agent performs while producing an answer appears in the session as its own visible entry, separate from the reply text rather than folded into it.
- **FR-2**: The entries appear in the order in which the actions occurred, and that order is preserved when several actions happen within one answer.
- **FR-3**: Each entry states what the action was applied to.
- **FR-4**: Each entry states how the action ended, and an action that ended in failure is visibly distinguishable from one that ended successfully without the owner having to read the reply text.
- **FR-5**: Entries for the actions of an answer appear while that answer is still being produced, not only after it is finished.
- **FR-6**: While entries appear, the reply continues to be displayed as it is produced and the input line remains usable for the next message.
- **FR-7**: When no action details are available for an answer, the session still displays the reply, displays no invented steps, and remains usable for the next message.
- **FR-8**: When action details cannot be interpreted, the session states plainly that the steps of that answer could not be shown and remains usable for the next message.
- **FR-9**: An answer's entries are part of the same session dialog as its reply, so scrolling back over that answer shows the same entries in their original order with their original outcomes.
- **FR-10**: An action whose result is extremely long leaves the reply readable and the input line usable, and its entry stays identifiable in the session.

## User Stories

- As the owner, I want to see each action the agent performs, in order and with what it touched and how it ended, so that I can judge what happened without guessing from the final answer.
- As the owner, I want a failed action to stand out while the answer is still being produced, so that I can interrupt or correct course early.
- As the owner, I want the steps to remain in the dialog when I scroll back, so that I can review how the agent reached its result in the same conversation.
- As the owner, I want the session to tell me plainly when the steps cannot be shown, so that I never mistake an unshown step for a step that did not happen.

## Acceptance Criteria

- **AC-1**: In a session where the agent performs several actions during one answer, each action is visible as its own entry next to the reply, and none of them is merged into the reply text.
- **AC-2**: The visible entries follow the order in which the agent performed the actions, including when several actions happen inside a single answer.
- **AC-3**: Each entry shows what the action was applied to and how it ended.
- **AC-4**: An action that ended in failure is distinguishable from a successful one by its appearance in the session, without reading the reply text.
- **AC-5**: For a long answer, the entries for its actions are visible while the answer is still arriving.
- **AC-6**: While entries are appearing, the owner can scroll the dialog and enter and submit the next message.
- **AC-7**: An answer for which no action details are available leaves the session usable, shows the reply, and shows no steps that were not performed.
- **AC-8**: Action details that cannot be interpreted produce a plain statement in the session that the steps of that answer could not be shown, and the next message is still accepted.
- **AC-9**: After an answer has finished, scrolling back over it shows the same entries in their original order with the same outcomes as when they appeared.
- **AC-10**: An action with an extremely long result leaves the reply readable and the input line usable, and its own entry still identifiable in the session.

## Work Packages

### 1. Every action visible, in order, with its target and its outcome
- Every action the agent performs while producing an answer appears in the session as its own visible entry, separate from the reply text rather than folded into it.
- The entries appear in the order in which the actions occurred, and that order is preserved when several actions happen within one answer.
- Each entry states what the action was applied to.
- Each entry states how the action ended, and an action that ended in failure is visibly distinguishable from one that ended successfully without the owner having to read the reply text.
- In a session where the agent performs several actions during one answer, each action is visible as its own entry next to the reply, and none of them is merged into the reply text.
- The visible entries follow the order in which the agent performed the actions, including when several actions happen inside a single answer.
- Each entry shows what the action was applied to and how it ended.
- An action that ended in failure is distinguishable from a successful one by its appearance in the session, without reading the reply text.

### 2. Steps appear during the answer, and the session stays honest when steps are unavailable
- Entries for the actions of an answer appear while that answer is still being produced, not only after it is finished.
- While entries appear, the reply continues to be displayed as it is produced and the input line remains usable for the next message.
- When no action details are available for an answer, the session still displays the reply, displays no invented steps, and remains usable for the next message.
- When action details cannot be interpreted, the session states plainly that the steps of that answer could not be shown and remains usable for the next message.
- For a long answer, the entries for its actions are visible while the answer is still arriving.
- While entries are appearing, the owner can scroll the dialog and enter and submit the next message.
- An answer for which no action details are available leaves the session usable, shows the reply, and shows no steps that were not performed.
- Action details that cannot be interpreted produce a plain statement in the session that the steps of that answer could not be shown, and the next message is still accepted.

### 3. The steps live in the dialog and survive extreme results
- An answer's entries are part of the same session dialog as its reply, so scrolling back over that answer shows the same entries in their original order with their original outcomes.
- An action whose result is extremely long leaves the reply readable and the input line usable, and its entry stays identifiable in the session.
- After an answer has finished, scrolling back over it shows the same entries in their original order with the same outcomes as when they appeared.
- An action with an extremely long result leaves the reply readable and the input line usable, and its own entry still identifiable in the session.

## Scope Boundaries

- Display of every action the agent performs during an answer as its own entry in the session.
- Ordering of those entries by the order in which the actions happened, including several actions within one answer.
- Content of an entry: what the action was applied to and how it ended.
- Making a failed action distinguishable from a successful one by appearance alone.
- Keeping the entries as part of the session dialog so scrolling back shows them in their original order with their outcomes.
- Appearing while the answer is still being produced, without blocking the streaming reply or the input line.
- Remaining usable and truthful when no action details are available, when they cannot be interpreted, or when one action's result is extremely long.
- Deciding which actions the agent performs or how those actions are produced and reported; that behaviour is unchanged by this work.
- Showing file changes as diffs and confirming or rejecting them inside the session; a separate piece of work.
- Markup rendering of the reply text, keyboard editing of the input line and the overall screen composition; each is a separate piece of work.
- Showing the transcript of a conversation after the session has been restarted; that belongs to the context and history work.
- Changing the existing non-interactive behaviour of the client.

## Risks

- The report of actions this display depends on may carry no target or no outcome for some action; the display must then say so rather than invent a step, or the acceptance cannot be met.
- A very large number of actions in one answer could turn the transcript into an overwhelming record and make the screen unusable again — exactly the failure this milestone exists to remove.
- If entries are drawn into the same region as the streaming reply, entry text and answer text may interleave or overwrite each other, which would be caught only late.
- The exact shape of the reported action information is not fixed by this specification, so the display must tolerate missing and unreadable details by design rather than assume a complete report.
- A display that shows only the most recent action would superficially satisfy 'an action is shown' while failing the intent; the acceptance therefore checks ordering and outcome on every entry.

## Open Questions

- None.

## Assumptions

- The session is provided with a report of each action the agent performs during an answer, what it was applied to and how it ended; the display shows only what is actually reported.
- The steps are shown inside the answer's transcript in the dialog, not on a separate screen, panel or log view the owner has to open.
- A very long result is presented in a shortened form while its entry stays recognisable and identifiable; the full content remains part of the dialog record.
- Similarity to Claude Code means the behaviour described here, not a pixel-identical reproduction of another product's screen.
- The steps shown here are the actions taken during an answer; file changes with their own confirmation are handled by separate work and are not duplicated here.

## Related Documents

- `docs/program/decisions.md`

## Revision History

- 1.0.0 — initial specification for displaying the agent's actions and tool calls in the interactive session.
- 1.1.0 — requirements and acceptance grouped into three cohesive work packages of at most four criteria each; implementation details removed from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions; documentation remains review-only.
- 1.2.0 — every work package given a title.
- 1.3.0 — the requirement and acceptance for an extremely long result reworded so no action on the display surface is implied.
