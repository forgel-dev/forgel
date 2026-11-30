# Task Spec: Emit one conversation turn as an ordered stream of events

## Document Information

| Field | Value |
|-------|-------|
| Feature | Emit one conversation turn as an ordered stream of events |
| Project | — |
| Task | `20261130233039_emit-one-conversation-turn-as-an-ordered` |
| Plan | `20261130230805_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-30T23:30:39+00:00 |
| Source | Plan `20261130230805_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine can only answer a conversation turn with one finished result, so anything that consumes the engine sees nothing until the whole turn is over: no answer text in progress, no sign that the agent is doing something, no statement about how the turn ended. A terminal client built on this engine can therefore only print a completed answer, which is exactly the console-wrapper behaviour the milestone rejects.

**Outcome:** The engine runs one conversation turn in a mode where it reports what happens while it happens: pieces of answer text, every action the agent starts together with what it acts on, every action's outcome, and the end of the turn, each delivered to the consuming program in the order it occurred and readable as it arrives. A consumer can show progress, actions and a live answer instead of waiting for a finished result, and the same turn run without progress reporting behaves exactly as it does today.

## Product Intent

Forgel Code must become a real interactive agent environment over the Forgel engine, functionally comparable to Claude Code by the 20/80 principle. That is only possible if the engine itself tells what is happening while it happens; this task builds the engine side of that ability, so the client stays a thin front-end and never talks to the model, the sandbox or the checks itself.

## User Experience

A program that starts a conversation turn sees the answer arrive in pieces while the turn is still being produced, sees each action the agent performs appear with what it acts on and then with its result, and sees a clear statement when the turn has ended — completed or failed. Nothing appears only at the end, and nothing changes for a program that does not ask for progress reporting.

## Roadmap

—

## Goals

- A consuming program can follow a conversation turn while it happens: answer text in pieces, every action with what it acts on, every outcome, and the end of the turn.
- The assembled answer and the saved conversation of a turn are the same whether or not progress is reported.
- A turn is never silent about its fate: completed or failed, it always ends with an end report and a reason.
- Nothing currently working in the engine changes for consumers that do not ask for progress reporting.
- The engine, not the client, produces everything a client needs to display actions live, so the client can stay thin.

## Non-Goals

- Building or changing the interactive terminal client — its screen layout, keyboard handling, markdown rendering, diff panel or history browsing belong to the client product and to other tasks
- Interrupting an answer in progress and holding a message typed while the agent works — the next task of the milestone
- Removing the engine's interactive chat mode
- Changing the model, the sandbox, the independent checks, review, acceptance or releases
- Moving any execution into a consumer, or letting a consumer reach the model directly
- Changing what a conversation turn is asked to do or how the agent decides its actions

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-001: The interactive client lives in a separate public repository in the same organization as the engine; this task therefore delivers the engine side only. | Project decision log, D-001, recorded 2026-11-16 |
| — | D-002: The client is a thin front-end over the engine's parameterized commands; it does not call the model, read project files or run checks. Model access, the sandbox, independent checks, review and release approval stay in the engine. | Project decision log, D-002, recorded 2026-11-16 |
| — | D-003: The base parameterized command surface stays in the engine; the separate client replaces the interactive chat mode. | Project decision log, D-003, recorded 2026-11-16 |
| — | D-006: The work happens in order — machine-readable engine operations first, then the client product, then removal of the replaced chat mode from the engine. | Project decision log, D-006, recorded 2026-11-16 |
| — | D-007: The engine keeps one free-text entry for a conversation message and exposes every client-facing operation as a parameterized command whose result is one machine-readable object, with the active project held as an engine-side conversation. | Project decision log, D-007, recorded 2026-11-16 |
| — | An interrupted answer is kept and marked as interrupted, and a message typed while the agent is working is accepted and processed as soon as the current answer ends, so nothing is lost. | Owner decision recorded in the milestone replan conversation; binding for the following turn-lifecycle task, not for this one |

## Functional Requirements

- **FR-1**: R1: A single conversation turn can be run in a mode that reports what happens during the turn, so a consuming program learns about something before the turn has finished rather than only after it.
- **FR-2**: R2: A report says what kind it is, and the kinds cover: a piece of answer text; an action the agent has started together with what the action is applied to and the parameters it acts with; the outcome of an action, saying whether it succeeded and what resulted; and the end of the turn, saying how the turn ended and carrying either the completed answer or the reason it failed.
- **FR-3**: R3: Each report reaches the consuming program as the thing it describes happens, so a reader that reads while the turn runs observes the answer growing and actions starting and finishing before the turn ends.
- **FR-4**: R4: Reports reach the reader in the order the events happened, and an action's start report always comes before that action's outcome report.
- **FR-5**: R5: The pieces of answer text, taken in arrival order, form exactly the answer the same turn produces when it is run without progress reporting.
- **FR-6**: R6: Every action the agent performs within the turn is reported, in the order performed, with what it acts on and with its parameters; when one turn performs several actions none is merged, hidden or lost.
- **FR-7**: R7: An action's outcome report says whether the action succeeded and carries what resulted, in a form a reader can use, and a result too large to carry whole is shortened but announced as shortened.
- **FR-8**: R8: If a turn fails at any point — before any answer text, during the answer, or while an action is being performed — the reader still receives an end report that says the turn failed and gives a reason, and is never left waiting for a report that will not come.
- **FR-9**: R9: Run without the progress mode, the same conversation turn produces the same answer, leaves the same saved conversation and has the same effects as before this change.
- **FR-10**: R10: A consumer that does not ask for progress reporting keeps its current results and reads nothing new.
- **FR-11**: R11: Each report is understandable on its own to a reader that reads them one at a time without knowing how many will come, and the end of the turn is unmistakable so the reader can stop on its own.
- **FR-12**: R12: If the consuming program stops reading or goes away in the middle of a turn, the turn is ended cleanly and the saved conversation holds one consistent record of that turn, with no partial and no duplicated turn.
- **FR-13**: R13: Progress reporting changes only how a turn is observed: the turn asks the same agent with the same conversation, the actions are still performed inside the engine, and nothing about the work moves to the consumer.
- **FR-14**: R14: Progress reporting works over the same live model channel the engine already uses for its answers, so a turn in progress is reported incrementally there and not only when the model call is stood in for.

## User Stories

- As an owner using the Forgel Code client, I want the engine to report an answer while it is being produced, so that I read the answer as it arrives instead of staring at nothing until it is finished.
- As an owner, I want to see each action the agent performs with what it acts on and what came back, so that I know what the agent is actually doing in my project.
- As a developer of the separate client, I want the engine to deliver what happens in a turn, in order, while it happens, so that I can show progress, actions and a live answer without ever reaching the model myself.
- As a user of the engine's existing tools, I want my current results to stay exactly as they are, so that nothing breaks while the interactive client is built.

## Acceptance Criteria

- **AC-1**: AC-1: In a session running a turn with progress reporting, the consuming program receives an answer piece while the turn is still being produced, before the end of the turn is reported. Check: repository test gate.
- **AC-2**: AC-2: The answer pieces received during a turn, joined in arrival order, are identical to the answer the same turn produces without progress reporting. Check: repository test gate.
- **AC-3**: AC-3: The end of the turn is reported last and says how the turn ended, for both a completed and a failed turn. Check: repository test gate.
- **AC-4**: AC-4: Every action performed during a turn is reported with what it acts on and its parameters before the report of that action's outcome. Check: repository test gate.
- **AC-5**: AC-5: When one turn performs several actions, they are reported in the order performed, each start followed by its own outcome, with none merged or dropped. Check: repository test gate.
- **AC-6**: AC-6: An action that does not succeed produces an outcome report that says it did not succeed and carries what the failure was. Check: repository test gate.
- **AC-7**: AC-7: A turn that fails before producing any answer text still ends with an end report saying the turn failed and giving a reason, and nothing further is awaited afterwards. Check: repository test gate.
- **AC-8**: AC-8: A reader that stops reading in the middle of a turn leaves the saved conversation with one consistent record of that turn, with no partial and no duplicated turn. Check: repository test gate.
- **AC-9**: AC-9: The same turn run without progress reporting gives the same answer, the same saved conversation and the same effects as before the change. Check: repository test gate.
- **AC-10**: AC-10: A consumer that does not ask for progress reporting reads the same results as before the change. Check: repository test gate.
- **AC-11**: AC-11: A reader taking the reports one at a time, without knowing how many will come, can tell where each report ends and where the turn ends. Check: review.
- **AC-12**: AC-12: The reports are delivered incrementally while the real model channel is in use, not only when the model call is stood in for. Check: repository test gate.

## Work Packages

### 1. A live turn as it happens
- R1: A single conversation turn can be run in a mode that reports what happens during the turn, so a consuming program learns about something before the turn has finished rather than only after it.
- R2: A report says what kind it is, and the kinds cover: a piece of answer text; an action the agent has started together with what the action is applied to and the parameters it acts with; the outcome of an action, saying whether it succeeded and what resulted; and the end of the turn, saying how the turn ended and carrying either the completed answer or the reason it failed.
- R3: Each report reaches the consuming program as the thing it describes happens, so a reader that reads while the turn runs observes the answer growing and actions starting and finishing before the turn ends.
- R4: Reports reach the reader in the order the events happened, and an action's start report always comes before that action's outcome report.
- R5: The pieces of answer text, taken in arrival order, form exactly the answer the same turn produces when it is run without progress reporting.
- AC-1: In a session running a turn with progress reporting, the consuming program receives an answer piece while the turn is still being produced, before the end of the turn is reported. Check: repository test gate.
- AC-2: The answer pieces received during a turn, joined in arrival order, are identical to the answer the same turn produces without progress reporting. Check: repository test gate.
- AC-3: The end of the turn is reported last and says how the turn ended, for both a completed and a failed turn. Check: repository test gate.

### 2. Every action visible while it happens
- R6: Every action the agent performs within the turn is reported, in the order performed, with what it acts on and with its parameters; when one turn performs several actions none is merged, hidden or lost.
- R7: An action's outcome report says whether the action succeeded and carries what resulted, in a form a reader can use, and a result too large to carry whole is shortened but announced as shortened.
- AC-4: Every action performed during a turn is reported with what it acts on and its parameters before the report of that action's outcome. Check: repository test gate.
- AC-5: When one turn performs several actions, they are reported in the order performed, each start followed by its own outcome, with none merged or dropped. Check: repository test gate.
- AC-6: An action that does not succeed produces an outcome report that says it did not succeed and carries what the failure was. Check: repository test gate.

### 3. A turn never goes silent and its reports read one at a time
- R8: If a turn fails at any point — before any answer text, during the answer, or while an action is being performed — the reader still receives an end report that says the turn failed and gives a reason, and is never left waiting for a report that will not come.
- R11: Each report is understandable on its own to a reader that reads them one at a time without knowing how many will come, and the end of the turn is unmistakable so the reader can stop on its own.
- AC-7: A turn that fails before producing any answer text still ends with an end report saying the turn failed and giving a reason, and nothing further is awaited afterwards. Check: repository test gate.
- AC-11: A reader taking the reports one at a time, without knowing how many will come, can tell where each report ends and where the turn ends. Check: review.

### 4. A turn ends cleanly when the reader disappears
- R12: If the consuming program stops reading or goes away in the middle of a turn, the turn is ended cleanly and the saved conversation holds one consistent record of that turn, with no partial and no duplicated turn.
- AC-8: A reader that stops reading in the middle of a turn leaves the saved conversation with one consistent record of that turn, with no partial and no duplicated turn. Check: repository test gate.

### 5. Nothing changes for existing use of the engine
- R9: Run without the progress mode, the same conversation turn produces the same answer, leaves the same saved conversation and has the same effects as before this change.
- R10: A consumer that does not ask for progress reporting keeps its current results and reads nothing new.
- R13: Progress reporting changes only how a turn is observed: the turn asks the same agent with the same conversation, the actions are still performed inside the engine, and nothing about the work moves to the consumer.
- AC-9: The same turn run without progress reporting gives the same answer, the same saved conversation and the same effects as before the change. Check: repository test gate.
- AC-10: A consumer that does not ask for progress reporting reads the same results as before the change. Check: repository test gate.

### 6. Progress reported over the live model channel
- R14: Progress reporting works over the same live model channel the engine already uses for its answers, so a turn in progress is reported incrementally there and not only when the model call is stood in for.
- AC-12: The reports are delivered incrementally while the real model channel is in use, not only when the model call is stood in for. Check: repository test gate.

## Scope Boundaries

- A single conversation turn can be run in a mode that reports what happens during the turn, delivered while the turn is running
- Reports cover answer text arriving in pieces, each action started with what it acts on, each action's outcome, and the end of the turn
- Reports reach the consuming program in the order the events occurred and are readable one at a time as they arrive
- The answer assembled from the pieces equals the answer the same turn produces without progress reporting
- A turn that fails at any point still ends with an end report stating that it failed and why
- The behaviour, answer and saved conversation of turns run without progress reporting stay unchanged
- Programs that already consume the engine keep their current results
- Building or changing the interactive terminal client — its screen layout, keyboard handling, markdown rendering, diff panel or history browsing belong to the client product and to other tasks
- Interrupting an answer in progress and holding a message typed while the agent works — the next task of the milestone
- Removing the engine's interactive chat mode
- Changing the model, the sandbox, the independent checks, review, acceptance or releases
- Moving any execution into a consumer, or letting a consumer reach the model directly
- Changing what a conversation turn is asked to do or how the agent decides its actions

## Risks

- The published reference for the model service's incremental delivery could not be retrieved while writing this specification, so the exact incremental behaviour is taken from what the engine already targets; if it differs, pieces may be missing or the turn may appear to hang.
- If anything on the path from the engine to the reader gathers reports and releases them only when the turn ends, the whole goal fails while every small check still passes.
- The work environment may have neither a reachable model nor model access at all, so incremental reporting over the live channel may be unobservable and could be shown only against a locally served channel.
- Existing consumers of the engine read one finished result; adding a progress mode can silently change their results if the new mode is not strictly separate.
- Saving the conversation at the end of a reported turn while the reader may disappear mid-turn can duplicate or truncate the saved conversation if the two are not kept consistent.
- Very long answers or many actions in one turn make the reports many; a reader that stalls on them can stall the turn itself.
- The client tasks of the milestone depend on this contract; if reports do not carry what an action acts on and what resulted, later client work cannot show actions at all and the milestone stalls again.
- Reporting adds work inside a turn that already has bounded step and cost limits; a mistake here can make turns slower or hit an existing limit earlier.

## Open Questions

- Research gap, not an owner decision: the authoritative reference for the model service's incremental delivery could not be fetched while writing this specification. The exact incremental behaviour — what a piece of answer looks like, how the delivery ends and how a failure inside the delivery is announced — must be confirmed from that reference before the live channel is judged conformant; if no reference can be reached, the gap is recorded for the review rather than decided here.

## Assumptions

- Progress reporting is chosen per turn; a turn started without it behaves exactly as today, and no consumer is forced to change.
- The turn being reported is the project conversation turn the engine already runs today — an answer plus the actions the agent performs — not a coding task execution.
- Order means the order the engine observed the events; pieces of answer text are neither re-ordered nor merged.
- A reader of these reports is another program running alongside the engine as part of the same installed pair, not a remote service.
- The answer kept in the saved conversation for a turn is the same text the pieces assemble into, so a reader and the saved conversation do not diverge.
- Where a turn already records something in the saved conversation today, progress reporting adds no second record of the same turn.
- Following a turn while it runs is how this behaviour is observed, not a feature that must exist for every turn.
- A live model may not be reachable from the work environment; the live channel is then exercised against a locally served channel that delivers an answer incrementally in the same way.

## Related Documents

- PLAN.md
- docs/program/decisions.md
- docs/program/state.md
- docs/engine-behaviour.md
- docs/limits.md
- docs/prompts.md

## Revision History

- 1.0.0 — Initial specification for the engine task that turns one conversation turn into an ordered stream of events: answer pieces, action starts with their parameters, action outcomes and the end of the turn, delivered as they occur, with existing behaviour unchanged.
- 1.1.0 — Requirements and acceptance grouped into six cohesive work packages of at most four acceptance criteria each; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks, open questions and assumptions; checks restated as repository test gate or review without commands.
- 1.2.0 — Every work package now carries a title, with integer requirement and acceptance indices; the live-channel wording no longer names a provider or an interface and checks carry no commands or automated documentation checks.
