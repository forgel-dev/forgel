# Task Spec: Report the agent's actions and their results in the session

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report the agent's actions and their results in the session |
| Project | — |
| Task | `20261201000618_report-the-agent-s-actions-and-their-res` |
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

The owner currently sees only the final prose of an answer, so the work the agent performs on their behalf is invisible: which actions were taken, on what, in which order and with what result, and which of them failed. Without that trace the session reads as an ask-answer console rather than an agent environment, and the owner cannot follow or judge the work as it happens.

**Outcome:** While an answer is produced, every action reported to the session appears as its own entry, in the order it happened, naming what is being done and, when reported, what it is being done to, with an in-progress marker that becomes exactly one finished outcome or a visible failure. Nothing is invented, nothing is duplicated, the answer keeps being displayed alongside the trace, and a session that fails before outcomes arrive stays open and says what happened.

## Product Intent

Forgel Code must be a real interactive agent environment over the engine, functionally comparable to the reference terminal agent by the 20/80 principle — the key requirement every previous iteration failed to meet. Showing what the agent actually does, in order, with target and result, is the part of that intent that turns the session from reading prose into following work.

## User Experience

The owner types a request and, instead of a blank screen followed by a wall of text, sees the agent work: each action appears as a line of its own — what it is doing, to what — marked as in progress, then settles into a short outcome, or stands out as a failure with its reason. The answer text keeps arriving between and after these entries in the same session. When something fails, the owner sees which action failed and can continue the conversation without the session ending.

## Roadmap

—

## Goals

- The session shows each reported action in order, with its target and result, while the work is happening.
- The owner can tell a successful action from a failed one and read what failed.
- The trace never invents, duplicates or loses an action it was shown.
- The answer text and the trace coexist in one session instead of replacing each other.
- A failed run leaves the session open and explains what was left unfinished.

## Non-Goals

- Displaying file changes as diffs — a separate task in the same release
- Confirming or rejecting a file change inside the session — a separate task in the same release
- Rendering replies as marked-up text — a separate task in the same release
- Saving the dialog so a restart shows it again — a separate task in the same release
- The keyboard input layer, the separate screen regions and the live answer stream as such — separate tasks in the same release; this task only guarantees that the trace does not replace or block the answer text
- Performing, repeating or undoing any of the agent's actions on the client side
- Any change to the engine or to its release

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The interactive client is a thin surface over the engine's parameterized operations. It does not reach the model, read project files or run checks itself. Model access, the sandbox, independent checking, review and release approval stay in the engine. | User, 2026-11-16 18:31 |
| — | D-003: The base parameterized command line stays in the engine. The separate interactive client replaces the chat mode that lived there. | User, 2026-11-16 18:31 |
| — | D-004: The client's working name is Forgel Code. It is installed as one command, follows a Pareto 20/80 scope and imports nothing from the engine. | User accepted the proposal, 2026-11-16 18:34 |
| — | D-007: The single free-text entry point reaches the engine unaltered. Every client-facing operation is a parameterized operation answering one structured object, and the active project is an engine-side session with the default key `local`. | User accepted the proposal, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: While an answer is being produced, every action reported to the session appears as its own entry in the session, in the order it was reported.
- **FR-2**: Each entry states what the agent is doing and, when it is reported, what the action is directed at.
- **FR-3**: Actions reported during one answer stay grouped with that answer, so the owner can tell which answer they belong to.
- **FR-4**: An action shown as still in progress becomes exactly one finished entry when its outcome arrives, and no second entry is created for it.
- **FR-5**: A finished action shows a short outcome.
- **FR-6**: An action whose outcome is reported without a preceding start still appears once, as a finished entry.
- **FR-7**: A failed action is distinguishable from a successful one at a glance and carries its failure text.
- **FR-8**: A long outcome is shown shortened, keeping what the action was, whether it succeeded or failed, and enough of the outcome to identify it.
- **FR-9**: The session never displays an action, a target, an outcome or a failure that was not reported to it.
- **FR-10**: An answer with no reported actions shows only its text, with no action entries.
- **FR-11**: While actions are reported, the answer text keeps being displayed in the same session alongside them.
- **FR-12**: When work ends in failure before outcomes arrive, the session states that it failed, names the actions left without an outcome and stays ready for further messages.

## User Stories

- As the owner, I want to see each action the agent takes while it works, in order and with its target, so that I can follow the work instead of guessing from the final text.
- As the owner, I want a failed action to stand out with its reason, so that I understand why the result is not what I asked for.
- As the owner, I want the trace to sit beside the answer text rather than replace it, so that reading the reply and following the work are one experience.

## Acceptance Criteria

- **AC-1**: In a session where actions are reported during an answer, each one appears as a separate entry in the order reported.
- **AC-2**: Each entry names the action and, when one was reported, its target.
- **AC-3**: The action entries of one answer appear together with that answer and not scattered across earlier ones.
- **AC-4**: An action first shown as in progress later appears as finished in that same single entry, with no duplicate.
- **AC-5**: A finished action shows a short outcome.
- **AC-6**: An action reported only with its outcome appears once, as finished.
- **AC-7**: A failing action is visibly distinguishable from a successful one and carries its failure text.
- **AC-8**: A long outcome is shortened, yet the entry still shows the action, whether it succeeded or failed, and the beginning of the outcome.
- **AC-9**: An answer with no reported actions shows only its text and produces no action entries.
- **AC-10**: The answer text continues to appear in the same session while action entries are being added.
- **AC-11**: When work fails before outcomes arrive, the session states the failure, names the actions left without an outcome, and remains ready for a further message.
- **AC-12**: A reader following a recorded session can tell, for every action, what was done, on what, and with what result.

## Work Packages

### 1. Actions appear as they happen, in order and with their answer
- While an answer is being produced, every action reported to the session appears as its own entry in the session, in the order it was reported.
- Each entry states what the agent is doing and, when it is reported, what the action is directed at.
- Actions reported during one answer stay grouped with that answer, so the owner can tell which answer they belong to.
- In a session where actions are reported during an answer, each one appears as a separate entry in the order reported.
- Each entry names the action and, when one was reported, its target.
- The action entries of one answer appear together with that answer and not scattered across earlier ones.

### 2. Each started action settles into exactly one finished entry
- An action shown as still in progress becomes exactly one finished entry when its outcome arrives, and no second entry is created for it.
- A finished action shows a short outcome.
- An action whose outcome is reported without a preceding start still appears once, as a finished entry.
- An action first shown as in progress later appears as finished in that same single entry, with no duplicate.
- A finished action shows a short outcome.
- An action reported only with its outcome appears once, as finished.

### 3. Failures and long outcomes stay readable
- A failed action is distinguishable from a successful one at a glance and carries its failure text.
- A long outcome is shown shortened, keeping what the action was, whether it succeeded or failed, and enough of the outcome to identify it.
- A failing action is visibly distinguishable from a successful one and carries its failure text.
- A long outcome is shortened, yet the entry still shows the action, whether it succeeded or failed, and the beginning of the outcome.

### 4. Nothing invented, nothing lost, and a failed run leaves the session open
- The session never displays an action, a target, an outcome or a failure that was not reported to it.
- An answer with no reported actions shows only its text, with no action entries.
- While actions are reported, the answer text keeps being displayed in the same session alongside them.
- When work ends in failure before outcomes arrive, the session states that it failed, names the actions left without an outcome and stays ready for further messages.
- An answer with no reported actions shows only its text and produces no action entries.
- The answer text continues to appear in the same session while action entries are being added.
- When work fails before outcomes arrive, the session states the failure, names the actions left without an outcome, and remains ready for a further message.
- A reader following a recorded session can tell, for every action, what was done, on what, and with what result.

## Scope Boundaries

- Displaying every action reported during an answer as its own entry in the session, in the order reported
- Showing what each action is and, when reported, its target
- Marking an action as in progress and turning it into exactly one finished entry when its outcome arrives
- Showing a short outcome for each finished action and a distinguishable failure with its text
- Shortening a long outcome while keeping the action, its success or failure and its beginning
- Keeping the action entries grouped with the answer during which they happened
- Keeping the answer text displayed in the same session while actions are reported
- Stating, when work fails before outcomes arrive, that it failed and which actions were left without an outcome, and keeping the session open
- Showing nothing that was not reported
- Displaying file changes as diffs — a separate task in the same release
- Confirming or rejecting a file change inside the session — a separate task in the same release
- Rendering replies as marked-up text — a separate task in the same release
- Saving the dialog so a restart shows it again — a separate task in the same release
- The keyboard input layer, the separate screen regions and the live answer stream as such — separate tasks in the same release; this task only guarantees that the trace does not replace or block the answer text
- Performing, repeating or undoing any of the agent's actions on the client side
- Any change to the engine or to its release

## Risks

- The installed engine may not yet report actions while the agent works, in which case the trace stays empty and a correct client cannot be observed on the real pair; the display must therefore be exercised against reports of every form the client is prepared to accept.
- The client's recorded description of what the engine reports does not cover a per-action report, so a reported form not anticipated could be misclassified or not shown; the display must degrade to showing the report as reported rather than losing it.
- Misclassification could show a file change or a request for the owner's decision as an ordinary action, duplicating what the diff and confirmation tasks in the same release will show.
- A large number of actions within one answer could crowd out the answer text and undermine the readability the task exists for.
- Shortening outcomes too aggressively can hide the very result the owner needs to judge, while showing them in full can make a long answer unreadable — the balance is a judgement call.
- The owner's stated requirement is parity with the reference product at large; this task covers only the action trace, so meeting it does not by itself satisfy the release intent.

## Open Questions

- None.

## Assumptions

- The action trace is displayed in the same session surface as the answer text, interleaved with it rather than on a separate screen.
- "Short outcome" means a bounded excerpt rather than the whole text of a long result; the exact bound is a developer decision as long as the entry still identifies what happened.
- A report the client cannot classify into an action, a file change or a request for the owner's decision is still shown rather than silently dropped, except where a later task in the same release owns that report form.
- An action entry uses words from the session's own language for its own markers, while the reported action, target and outcome are shown as they were reported.
- Preserving the trace across a restart belongs to the session-history task; this task guarantees the trace only for the session in which it happens.
- Grouping with an answer means the entries appear between that answer's start and its end, or immediately after its end when the answer closes first.

## Related Documents

- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — Initial specification for the task of reporting the agent's actions and their results in the session.
- 1.1.0 — Removed platform and tooling detail from requirements, acceptance, constraints, goals, risks and assumptions.
- 1.2.0 — Grouped requirements and acceptance into four work packages, each carrying its own title and identifier, with every index appearing once and no package exceeding four acceptance criteria.
