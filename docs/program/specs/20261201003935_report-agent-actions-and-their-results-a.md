# Task Spec: Report agent actions and their results as session events

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report agent actions and their results as session events |
| Project | — |
| Task | `20261201003935_report-agent-actions-and-their-results-a` |
| Plan | `20261201001510_forgel-code-interactive-agent-environmen` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-01T00:39:35+00:00 |
| Source | Plan `20261201001510_forgel-code-interactive-agent-environmen` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine produces an answer but gives no account of the work behind it. While the agent consults, changes or checks something, a consumer receives only the final text, so nothing can show what the agent did, in which order, or with what result. A client that must display the work as it happens has nothing to display. This task makes the work itself visible in the same live session output that carries the answer.

**Outcome:** While an answer is being produced, the session reports every action the agent performs — what kind of action it is, what it acted on, when it started, when it ended, whether it succeeded or failed and what it produced — in the same live output as the answer text, in the order the actions really happened. Someone who watches only the live session, never the final text, can list the actions and their results before the answer is complete. The agent's behaviour, the results it obtains and every existing way of using the engine stay exactly as they were.

## Product Intent

Forgel Code must be a real interactive agent environment over the Forgel engine, comparable to the reference product the owner named by the 20/80 principle — the key requirement every previous iteration failed by shipping a different product. The owner stated that the session must show which tools and actions the agent performs, in which order and with what result, not only the final text. Showing them is the client's work, but the information can only exist if the engine reports it while it works; this task delivers that side.

## User Experience

The owner asks for something in a working session and, instead of a silent screen until the final text appears, sees the work as it happens: an action starts, it says what it acted on, it finishes and says how it ended. The actions appear in the order they really happened, a failing step shows as a failure rather than hiding inside the final answer, and the answer text keeps arriving next to them. When the agent only answers, no invented steps appear. The owner's own words reach the agent unchanged and the work is the same as it would be without anyone watching.

## Roadmap

—

## Goals

- The engine exposes every action the agent performs during an answer — its kind, its target, its order, its outcome and its result — inside the live session output.
- A watcher can show the work as it happens, giving the interactive client real information instead of an inference from the final text.
- Nothing already working changes: existing operations, existing consumers and the agent's own behaviour stay as they are.

## Non-Goals

- Presenting actions, diffs or markdown on a screen — that is the interactive client's work, not this repository's
- Confirming or rejecting a proposed file change inside the session — that is a separate change that follows this one
- Producing the incremental answer output itself — that is the change this one builds on
- Cost and acceptance accounting per task
- Any new interactive chat surface or any new command surface
- Changes to model access, the sandbox, independent checks, review or release behaviour

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The interactive client is a thin surface over the engine's parameterized operations: it does not reach the model, read project files or run checks itself. Model access, the sandbox, independent checks, review and release approval stay in the engine. | D-002, user 2026-11-16 18:31 |
| — | The engine keeps its parameterized command surface; the interactive chat mode is what the separate client replaces. | D-003, user 2026-11-16 18:31 |
| — | Client-facing operations are parameterized commands with opt-in machine-readable answers; free text reaches the engine through one dedicated engine entry point; the active project is held as an engine-side session with a default identity. | D-007, user 2026-11-16 18:34 |
| — | Work proceeds in order: machine-readable engine operations first, then the client repository, then removal of the replaced chat mode from the engine. | D-006, user 2026-11-16 18:34 |
| — | For this release the engine may be changed where the interactive behaviour the owner requires cannot be delivered otherwise. | Owner statement 2026-11-30: 'Да можешь менять движок в этом релизе если это требуется' |

## Functional Requirements

- **FR-1**: The engine reports every action the agent performs while answering as a session event in the same live output that carries the answer text, so the event arrives before the answer finishes.
- **FR-2**: Each action is reported twice: once when it starts and once when it ends, so a watcher can tell that work is in progress and not only that it happened.
- **FR-3**: Each action event conveys the kind of action and the target it acted on, exactly as the action used them and not paraphrased.
- **FR-4**: Each finished action conveys whether it succeeded or failed and a readable summary of what it produced; a failed action conveys a description of the failure.
- **FR-5**: Within one answer the actions are reported in the order they were really performed, with every action reported once and none dropped, truncated or reordered, including when a long answer contains many actions.
- **FR-6**: An answer produced without any action produces no action event; the session contains nothing the agent did not do.
- **FR-7**: Reporting leaves the owner's request, the actions the agent performs and the results it obtains unchanged; the same request produces the same work whether or not anything is watching the session.
- **FR-8**: Every existing engine operation and every existing consumer of the session behaves as before, and a consumer that ignores session events is unaffected by their presence.

## User Stories

- As the owner of a working session, I want to see which actions the agent performs, on what and in which order, so that I understand the work instead of only reading its conclusion.
- As the owner, I want a failing step to show as a failure while the session continues, so that one error does not look like an empty or broken answer.
- As the builder of the interactive client, I want the work to arrive as it happens with its targets and results, so that I can display it without reconstructing it from the final text.

## Acceptance Criteria

- **AC-1**: Within one answer, each action the agent performs becomes visible in the live session while the answer is still being produced.
- **AC-2**: For each action its start is visible before its ending, and its ending is visible before the answer finishes.
- **AC-3**: An answer produced without any action shows no action in the session.
- **AC-4**: Every action shown in the session carries its kind and the target it acted on, matching what the action really used.
- **AC-5**: Every finished action shows success or failure with a readable summary of its result, and a failed action shows a description of the failure.
- **AC-6**: After an action fails the session stays usable: later actions still appear and the final answer still arrives.
- **AC-7**: In an answer containing many actions, all of them are shown, none missing or cut short, in the order they were performed.
- **AC-8**: A watcher following only the live session, never the completed answer text, can list the actions in the order performed together with their results.
- **AC-9**: The same request yields the same actions and the same results whether or not anything is watching the live session, and the owner's words reach the agent unaltered.
- **AC-10**: Existing engine operations and existing consumers of the session behave as they did before this change.

## Work Packages

### 1. Work becomes visible while the answer is still being produced
- The engine reports every action the agent performs while answering as a session event in the same live output that carries the answer text, so the event arrives before the answer finishes.
- Each action is reported twice: once when it starts and once when it ends, so a watcher can tell that work is in progress and not only that it happened.
- An answer produced without any action produces no action event; the session contains nothing the agent did not do.
- Within one answer, each action the agent performs becomes visible in the live session while the answer is still being produced.
- For each action its start is visible before its ending, and its ending is visible before the answer finishes.
- An answer produced without any action shows no action in the session.

### 2. What was acted on and how it ended
- Each action event conveys the kind of action and the target it acted on, exactly as the action used them and not paraphrased.
- Each finished action conveys whether it succeeded or failed and a readable summary of what it produced; a failed action conveys a description of the failure.
- Every action shown in the session carries its kind and the target it acted on, matching what the action really used.
- Every finished action shows success or failure with a readable summary of its result, and a failed action shows a description of the failure.
- After an action fails the session stays usable: later actions still appear and the final answer still arrives.

### 3. Truthful order, completeness and untouched behaviour
- Within one answer the actions are reported in the order they were really performed, with every action reported once and none dropped, truncated or reordered, including when a long answer contains many actions.
- Reporting leaves the owner's request, the actions the agent performs and the results it obtains unchanged; the same request produces the same work whether or not anything is watching the session.
- Every existing engine operation and every existing consumer of the session behaves as before, and a consumer that ignores session events is unaffected by their presence.
- In an answer containing many actions, all of them are shown, none missing or cut short, in the order they were performed.
- A watcher following only the live session, never the completed answer text, can list the actions in the order performed together with their results.
- The same request yields the same actions and the same results whether or not anything is watching the live session, and the owner's words reach the agent unaltered.
- Existing engine operations and existing consumers of the session behave as they did before this change.

## Scope Boundaries

- Reporting each action the agent performs during an answer as a session event inside the live output that carries the answer text
- Conveying the kind of action and the target it acted on, as actually used
- Reporting that an action started and that it ended, with success or failure and a readable summary of what it produced
- Preserving the real order of actions within one answer and reporting all of them, including many actions inside a long answer
- Reporting a failing action as failed with a description, without ending the session
- Keeping the owner's request, the agent's actions and their results unchanged by the reporting
- Keeping every existing engine operation and every existing consumer of the session behaving as before
- Presenting actions, diffs or markdown on a screen — that is the interactive client's work, not this repository's
- Confirming or rejecting a proposed file change inside the session — that is a separate change that follows this one
- Producing the incremental answer output itself — that is the change this one builds on
- Cost and acceptance accounting per task
- Any new interactive chat surface or any new command surface
- Changes to model access, the sandbox, independent checks, review or release behaviour

## Risks

- An earlier recorded request said the engine stays as published while asking for behaviour that engine could not provide; the owner's later permission to change the engine removes that contradiction, but a release audit reapplying the old constraint would block this task again.
- This change builds on the live session output delivered by the preceding engine change; if that arrives shaped differently than expected, the action reporting has to be reworked onto it.
- The owner named a reference product and described only the part they care about — that the session shows which tools and actions run, in which order and with what result. The rest of that product's capabilities was never described, so the description is recorded as missing here rather than filled in by guesswork. Reporting too coarse to separate individual actions, or one that only appears after the answer ends, would again produce a product the owner rejects as 'a completely different product'.
- Existing consumers of the session may depend on its current shape; adding new material without keeping them working would break the engine's own terminal surface, its messaging surface or scripted use.
- Reporting that carries whole file contents or the complete output of every step would bloat long answers and slow the session down.
- If session events are produced from what the agent planned rather than from what it actually did, order, targets or results can diverge from reality and the session would display fiction.

## Open Questions

- None.

## Assumptions

- The live session output introduced by the preceding engine change exists in the same product; this change extends it rather than opening a second channel for the same purpose.
- An action means any step the agent takes while answering — consulting something, changing something, running something. The exact set of kinds is left to the developer as long as kind and target are conveyed.
- A summary of the result is a short digest a person can read, not a full copy of everything the action produced.
- Existing consumers of the session either ignore the new session events or use them mildly; none of them breaks.
- Where the target is a file, conveying how much content changed is enough for this change; the full before-and-after form belongs to the follow-up change about proposed changes.
- Session events are delivered as the work happens; holding them back until the answer ends would defeat the purpose of the change.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/program/requests/20261130185610451844_forgel-code-interactive-agent-environment-with-claude-code-l.md

## Revision History

- 1.0.0 — initial specification for the engine-side change that reports the agent's actions and their results inside the live session output.
- 1.1.0 — respec: work packages given titles with integer indices, every index covered exactly once, implementation and provider detail removed from requirements, acceptance, constraints, goals, stories, risks and assumptions, and acceptance restated as observable outcomes.
