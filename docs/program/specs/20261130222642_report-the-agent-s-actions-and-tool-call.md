# Task Spec: Report the agent's actions and tool calls while the session runs

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report the agent's actions and tool calls while the session runs |
| Project | — |
| Task | `20261130222642_report-the-agent-s-actions-and-tool-call` |
| Plan | `20261130220006_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T22:26:42+00:00 |
| Source | Plan `20261130220006_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine runs a task's work, but a program that drives a run learns what happened only after the run has ended: the final text and the report. A thin client may not read project files, call the model or run checks itself (D-002), so while an agent works it has nothing to show except the finished result. The interactive environment that must replace the line-based console therefore cannot display what the agent is doing, in which order, and with what outcome. This task makes a running task's work observable as it happens, from the engine side.

**Outcome:** While a task run continues, a program that follows the run receives each action the agent performs at the moment it is performed — what the action acted upon and how it ended, in the order performed — including the substance of file changes — and is told when and how the run ended. Following a run changes nothing about the run: with nobody following, the engine behaves exactly as before, and neither joining nor leaving alters the task's outcome or its recorded state.

## Product Intent

Forgel Code must be an interactive agent environment over the Forgel engine comparable to Claude Code by the 20/80 principle, not a console wrapper around one ask-answer flow. The engine owns the model, the sandbox, independent QA, review and release approval (D-002); therefore the engine must be able to report its own work while it happens, so a separate client can show the agent's actions, with their targets and results, as they occur.

## User Experience

A person working in the client sees, while the agent is still working, what the agent is doing: which files it inspects or changes, which checks it runs, in what order, and how each of those ended — including failures with their reasons — instead of seeing only the final text after everything has finished. A file change is shown with its added and removed content and ends up as the content the account describes, and the person can see when the run has finished and whether it waits for their decision. When nobody is watching, the work proceeds unattended exactly as before.

## Roadmap

—

## Goals

- A program driving a run can show what the agent is doing while it is doing it, in order, with each action's target and result.
- An action that changes a file carries enough substance for the change to be shown as added and removed content.
- Following a run is an observation only: unattended operation, the run's outcome and the run's recorded state are untouched.
- The account is complete for the run, including repetition and actions performed before a follower joined, and tells the follower when and how the run ended.

## Non-Goals

- Building the client's interface, layout, keyboard input, scrolling, markdown rendering or in-interface confirmation of changes — those belong to the client repository and to later tasks.
- Changing how a task is submitted, queued, run, checked, reviewed or accepted, and changing any gate, approval or release step.
- Changing how the engine reaches the model, where credentials come from, or requiring the model to answer in a structured form.
- Requiring a person to be present, or adding any confirmation to unattended work.
- Publishing or deploying anything; the runtime owns release and deploy.
- Introducing a second durable record of a run that competes with the state the engine already keeps, or a user-facing history that replaces it.
- A documentation-only change: prose alone does not deliver this behaviour.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin UI over the engine's own operations; it does not call the model, read project files or run checks itself. Model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, user 2026-11-16 18:31 |
| — | D-003: The base parameterized capability set stays in the engine; the separate client replaces the interactive chat mode. | User decision log, user 2026-11-16 18:31 |
| — | D-006: The work happens in order — machine-readable engine capabilities first, then the client repository and the console move, then removal of the replaced chat mode from the engine. | User decision log, user accepted the proposal 2026-11-16 18:34 |
| — | D-007: A free-form request reaches the engine through a single free-text entry point; each client-facing operation is a self-contained request yielding one result, and the active project is an engine-side session with a default identity. | User decision log, user accepted the proposal 2026-11-16 18:34 |
| — | Every action the agent performs during an answer must be displayed with its target and its result, in the order it happened, so the client shows what the agent is doing rather than only the final text. | Recorded request 2026-11-30, functional requirement FR-7 and acceptance AC-8 for the interactive client |

## Functional Requirements

- **FR-1**: While a task run continues, a program that follows that run learns of each action the agent performs at the moment it is performed, rather than only after the run has ended.
- **FR-2**: The actions reach the following program in the order the agent performed them, and that order agrees with what the run's own recorded account of the same run says happened.
- **FR-3**: Every action the agent performs appears in the account, including repeated occurrences of the same kind of action; an action performed several times in a row appears that many times, each with what it acted upon, rather than being collapsed or dropped.
- **FR-4**: A program that begins following a run after it has started first receives the actions already performed, in order, and then the ones that follow, so the account at the join is neither incomplete nor repeated.
- **FR-5**: Each reported action states what it acted upon and how it ended, and an action that failed states the reason it failed.
- **FR-6**: A reported action that changes a file makes the added content and the removed content distinguishable, and reports success only when the change took effect.
- **FR-7**: Reporting never alters the run: with nobody following, the run proceeds exactly as it does today, and a follower joining, stopping or leaving during a run changes neither the task's outcome nor its recorded state.
- **FR-8**: A program following a run learns when the run has ended and how it ended, including when the run has stopped because a person's decision is awaited.

## User Stories

- As the owner working in the client, I want to see each action the agent performs while it is working, in order and with its result, so that I know what it is doing instead of waiting for a finished answer.
- As the owner, I want a file change to arrive with what was added and what was removed, so that I can see the change itself and not just a note that a file was written.
- As the owner, I want the session to tell me when the agent has finished and whether it is waiting for my decision, so that I know when the work has stopped.
- As the project maintainer, I want following a run to be observation only, so that unattended work keeps running exactly as it does today and nothing new can stall the queue.

## Acceptance Criteria

- **AC-1**: In a run that performs several actions, a program following the run is informed of the first action while the run is still in progress and before the task reaches a final state.
- **AC-2**: For a run in which the agent performs the same kind of action several times in a row, the follower's sequence shows that repetition the same number of times and in the same order as the run's own recorded account.
- **AC-3**: A follower that attaches after several actions have already been performed receives those actions first, in order, then the later ones, with no action missing and none received twice.
- **AC-4**: Each received action names what it acted upon and how it ended; an action that failed names the reason, and the run continues afterwards as its recorded state shows.
- **AC-5**: A file change reported as succeeded is accompanied by an account in which the added and the removed content are both distinguishable, and the file's content afterwards matches what that account describes as added and removed.
- **AC-6**: A run with nobody following it ends in the same state as before this behaviour existed, and a follower that attaches and then stops during a run leaves the task's outcome and recorded state unchanged.
- **AC-7**: A program following a run is told when the run ended and how it ended, and a run that has stopped for a person's decision is reported as waiting for that decision.

## Work Packages

### 1. Live account of the agent's work during a run
- While a task run continues, a program that follows that run learns of each action the agent performs at the moment it is performed, rather than only after the run has ended.
- The actions reach the following program in the order the agent performed them, and that order agrees with what the run's own recorded account of the same run says happened.
- Every action the agent performs appears in the account, including repeated occurrences of the same kind of action; an action performed several times in a row appears that many times, each with what it acted upon, rather than being collapsed or dropped.
- In a run that performs several actions, a program following the run is informed of the first action while the run is still in progress and before the task reaches a final state.
- For a run in which the agent performs the same kind of action several times in a row, the follower's sequence shows that repetition the same number of times and in the same order as the run's own recorded account.

### 2. Joining a run that is already in progress
- A program that begins following a run after it has started first receives the actions already performed, in order, and then the ones that follow, so the account at the join is neither incomplete nor repeated.
- A follower that attaches after several actions have already been performed receives those actions first, in order, then the later ones, with no action missing and none received twice.

### 3. Outcome of an action and the substance of a file change
- Each reported action states what it acted upon and how it ended, and an action that failed states the reason it failed.
- A reported action that changes a file makes the added content and the removed content distinguishable, and reports success only when the change took effect.
- Each received action names what it acted upon and how it ended; an action that failed names the reason, and the run continues afterwards as its recorded state shows.
- A file change reported as succeeded is accompanied by an account in which the added and the removed content are both distinguishable, and the file's content afterwards matches what that account describes as added and removed.

### 4. Observation without interference and a visible end of the run
- Reporting never alters the run: with nobody following, the run proceeds exactly as it does today, and a follower joining, stopping or leaving during a run changes neither the task's outcome nor its recorded state.
- A program following a run learns when the run has ended and how it ended, including when the run has stopped because a person's decision is awaited.
- A run with nobody following it ends in the same state as before this behaviour existed, and a follower that attaches and then stops during a run leaves the task's outcome and recorded state unchanged.
- A program following a run is told when the run ended and how it ended, and a run that has stopped for a person's decision is reported as waiting for that decision.

## Scope Boundaries

- Actions the agent performs during a task run are reported to a following program while the run is in progress.
- Each reported action carries what it acted upon and how it ended, with the reason for a failure.
- The order of the report matches the order performed and the run's own recorded account.
- A reported file change carries its substance so that added and removed content are distinguishable.
- A program joining a run already in progress receives the actions already performed and then the following ones.
- The end of a run and how it ended, including a wait for a person's decision, are visible to a following program.
- Following a run never alters the run's behaviour, outcome or recorded state, and unattended operation is unchanged.
- Building the client's interface, layout, keyboard input, scrolling, markdown rendering or in-interface confirmation of changes — those belong to the client repository and to later tasks.
- Changing how a task is submitted, queued, run, checked, reviewed or accepted, and changing any gate, approval or release step.
- Changing how the engine reaches the model, where credentials come from, or requiring the model to answer in a structured form.
- Requiring a person to be present, or adding any confirmation to unattended work.
- Publishing or deploying anything; the runtime owns release and deploy.
- Introducing a second durable record of a run that competes with the state the engine already keeps, or a user-facing history that replaces it.
- A documentation-only change: prose alone does not deliver this behaviour.

## Risks

- The engine currently asks the model for a single text answer and does not require a structured reply. A reader may expect the model itself to declare its actions and judge a correct result as the wrong thing; the specification therefore states the actions in behaviour terms.
- A recorded product decision frames client-facing operations as one self-contained request yielding one result. Read literally, that framing leaves no room for observing a run while it happens. This specification proceeds on the reading that the decision governs one-shot operations only and that the milestone's requirement to report work while it happens extends it; if the owner meant the narrower reading, this task's form is wrong.
- If a reported file change omits its added and removed content, a thin client cannot show the change at all (it may not read project files under D-002). A report that only says a file was written would satisfy the letter of the task and still leave the milestone unmet, so the acceptance requires the change's substance.
- A live account invites a design in which the run waits for, or depends on, a follower. That would break unattended operation, which is guarded only by the non-interference acceptance criterion.
- Actions omitted under very long output or very many actions would surface only as a divergence from the run's own record, so ordering and completeness are judged together.
- This is the engine side of a two-repository product; nothing here renders anything, and the visible result of the milestone depends on the client tasks that follow.
- The release carrying this work is blocked, and the previous attempt stalled on an empty review verdict rather than on content; a specification that leaves a product choice open invites the same non-verdict, so the remaining details are decided here and only behaviour is judged.

## Open Questions

- A recorded product decision describes each client-facing operation as one self-contained request yielding one result. That wording could be read as forbidding any capability beyond one-shot exchanges. This specification decides it covers one-shot operations only and that observing a run while it happens is an additional, non-conflicting capability; whether the owner meant the literal restricted reading cannot be settled from the record. This does not block the work — it is recorded for the review.

## Assumptions

- The agent's actions mean what it does while working — inspecting a file, changing a file, enumerating project files, running a declared check, looking something up outside the repository — because the engine asks the model for a single answer and works from it as text; the model is not asked to answer in a structured form.
- Following a run is opt-in: nothing is made observable anywhere unless a program asks to follow, and the absence of such a program changes nothing.
- How the account reaches a following program is left to the implementer; only the observable behaviour is required here.
- The run's durable record remains as it is; the live account is an observation of the same run, not a second source of truth.
- The client is a separate repository rebuilt in other tasks; this task's side of the boundary is to make the work observable and to carry enough substance for a change to be shown as added and removed content, because a thin client may not read project files itself.
- Similarity to a familiar command-line agent product means the described behaviour, not a particular presentation of it.

## Related Documents

- PLAN.md
- AGENTS.md
- FORGEL.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification for the engine-side report of the agent's actions while a run continues.
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages (no package above four acceptance criteria), restated the remaining text as observable behaviour only, and removed technical detail from constraints, risks, assumptions and open questions.
- 1.2.0 — gave every work package an explicit title and removed the last implementation detail from the non-goals, risks and assumptions.
