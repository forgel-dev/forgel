# Agent Run: Move the watchdog judge and selection agent onto native tool calling

- Task: `20261222184152_move-the-watchdog-judge-and-selection-ag`
- Status: `failed`
- Repository: `main`
- Steps: 1
- Finished: 2026-12-22T18:42:53+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 0
- Estimated input tokens (all calls): 28813
- Provider input/output tokens: 0 / 0
- Provider cache hit/miss tokens: 0 / 0
- Estimated prompt at the end: 28813 tokens
- State: not needed

## Specification (`docs/program/specs/20261222184152_move-the-watchdog-judge-and-selection-ag.md`)

# Task Spec: Move the watchdog judge and selection agent onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the watchdog judge and selection agent onto native tool calling |
| Project | — |
| Task | `20261222184152_move-the-watchdog-judge-and-selection-ag` |
| Plan | `20261222181437_release-auditor-task-reviewer-release-tr` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-22T18:41:52+00:00 |
| Source | Plan `20261222181437_release-auditor-task-reviewer-release-tr` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The next-release selection agent and the liveness judge still obtain their decisions from a free-text answer that must carry a fixed-form description of the choice. With a model that can act through declared actions this degrades into unstructured action text or a guessed fixed-form answer, and the roles keep re-asking. Both roles must declare the actions allowed at their stage and act on the structured actions the model returns, keeping the free-text path for a model that cannot act through declared actions, while the selection ranking stays exactly as the owner recorded it.

**Outcome:** The selection agent and the liveness judge act through the actions they declare when the model can use declared actions, and reach the same decisions from the free-text answer when it cannot. The selection agent still chooses by dependencies, then direct continuation, then importance of the affected functionality, and finally by the existing queue order, using only the information already recorded on the offered candidates. The judge's alive-or-hung meaning, its re-ask on an answer without a usable verdict and its existing stop after consecutive checks with no answer at all are unchanged. No hard limit or repeat counter is introduced, the existing behaviour of the coding agent, the running controller and the chat agent is untouched, and the declared next-release selection behaviour is demonstrated end to end and fails on a regression to unstructured action text or a fixed-form answer.

## Product Intent

Forgel should speak native tool calling to every model-using role so the model acts through declared, stage-bounded actions instead of inventing markup in prose, while a model without tool support still reaches the same result through the free-text path (D-100, D-102, D-104, D-085). The selection ranking is a recorded owner decision: only what releases and roadmap entries already carry is used, a criterion that cannot be judged does not decide, the next criterion applies, and queue order decides when none applies.

## User Experience

When no release is active and several candidates exist, the selection agent decides through the actions declared to it and the runtime records the chosen candidate and the criterion that decided it, exactly as before. When the liveness judge is asked whether a long call can finish by itself, its verdict arrives as a declared action rather than a fixed-form sentence, and the runtime reacts as before: hung stops the call, alive lets it continue, an answer without a usable verdict is asked again. With a model that cannot use declared actions both roles still reach the same outcomes from a plain answer.

## Roadmap

—

## Goals

- Both the liveness judge and the selection agent declare their stage-valid actions and act on structured actions when the model supports them.
- The free-text path remains a working fallback for both roles.
- The selection ranking stays exactly as the owner recorded it, using only what planned releases and roadmap entries already carry.
- The judge's verdict meaning, its re-ask on a verdict that is not usable and its existing stop for consecutive checks with no answer at all remain unchanged.
- No hard limit or repeat counter is introduced, and the existing behaviour of the coding agent, the running controller and the chat agent stays in force.
- The two roles are demonstrated, including failure when either falls back to unstructured action text or a fixed-form answer while declared actions are available.

## Non-Goals

- Introducing any hard limit, attempt limit or repeat counter that interrupts the development loop.
- Changing the existing declared-action behaviour of the coding agent, the running controller or the chat agent.
- Adding information to planned releases or roadmap entries so a criterion becomes judgeable when the recorded information cannot decide it.
- Changing which candidates the selection stage offers, what happens to a roadmap entry that becomes the active release, or when the planned version is calculated.
- Changing the watchdog's verdict meaning, its re-ask behaviour or the count of consecutive answers with no answer at all beyond moving the judge onto declared actions.
- Converting any other model-using role in this work.
- Requiring any check that reads a documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Native tool calling must cover every remaining model-using role by analogy with the coding agent: each role declares the actions allowed at its stage through the native tool API and executes structured calls, with the free-text fallback kept; the watchdog judge and the selection agent are named among those roles; a real run and an end-to-end check must prove no role falls back to tool markup or fixed text when native tools are available and fail on regression; no hard limit or retry counter that interrupts the development loop may be introduced; the existing native paths of the coding agent, controller and chat agent stay in force. | D-104, docs/program/decisions.md |
| — | Every model-using agent uses native tool calling by analogy with the coding agent: roles declare their tools through the native tool-calling capability and execute structured tool calls instead of text markup, and no hard limit or counter of repeated attempts that interrupts the development loop may be introduced. | D-102 and D-100, docs/program/decisions.md |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085, docs/program/decisions.md |
| — | Next-release selection: when no release is active inspect pending planned releases and never-planned roadmap entries, do nothing when there are none, select a single candidate automatically, and for several candidates let the selection agent choose by dependency-free first, direct continuation second, importance of the affected functionality third, otherwise the existing queue order; the chosen candidate and the criterion that decided it are recorded. | D-089, docs/program/decisions.md |
| — | Owner answer to recorded question q-f651bc460810, option 'Only what is already recorded (fall back when unrecorded)': the selection criteria use only the dependencies, continuation and importance information that releases and roadmap entries already carry; a criterion that cannot be evaluated from that recorded information does not decide and the next criterion in the order decides; if none applies, the existing queue order decides. | Recorded question q-f651bc460810 and the owner's recorded answer, plan notes of this task |
| — | Watchdog: an invalid answer without a valid verdict is re-asked until a correct verdict is obtained; only a total absence of an answer is counted, and after five consecutive calls without an answer the process stops; the behaviour is identical whichever path performs the check. | D-133, D-134, D-135, docs/program/decisions.md |
| — | End-to-end rules are binding: every scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios or related groups, a disproportionate reset cost being a reason to change the approach. | D-122, docs/program/decisions.md |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123, docs/program/decisions.md |

## Functional Requirements

- **FR-1**: When the model can act through actions declared to it, the selection agent declares only the actions valid at its stage — choosing exactly one of the offered candidates and stating the criterion that decided the choice — and acts on the structured choice it receives instead of requiring a choice written in a fixed form in free text.
- **FR-2**: The selection agent never offers itself an action that invents, adds, removes or alters a candidate; an action naming anything other than one of the offered candidates is answered back as a failed action and no choice is recorded from it.
- **FR-3**: When the model cannot act through declared actions, the selection agent reaches the same choice, criterion and reason from its free-text answer, and an answer carrying no usable choice is asked again.
- **FR-4**: The selection choice is decided only from the dependency, continuation and importance information already recorded on the offered candidates; a criterion that cannot be judged from that recorded information does not decide and the next criterion in the order applies; when no criterion applies, the existing queue order decides.
- **FR-5**: A recorded selection names the chosen candidate and the criterion that decided it, and a choice made through a declared action is recorded exactly as a choice made from a free-text answer, including the order in which the candidates were offered.
- **FR-6**: When the model can act through actions declared to it, the liveness judge declares only the actions valid at its stage — reading the evidence it was given and stating its single verdict — and acts on the structured actions it receives instead of requiring the verdict written in a fixed form in free text.
- **FR-7**: The judge's verdict arrives as a declared verdict action carrying the alive-or-hung outcome and one reason; both outcomes keep the meaning they have today and the runtime's reaction to each is unchanged.
- **FR-8**: An action the judge did not declare is answered back as a failed action and never executed, and a reply that carries unstructured action text instead of a declared action is asked again instead of being accepted as a verdict.
- **FR-9**: When the model cannot act through declared actions, the judge reaches the same verdict from its free-text answer; an answer carrying no usable verdict is asked again and never counted as a failure of the judgement, and only consecutive checks with no answer at all end the watch under the existing behaviour.
- **FR-10**: Neither role introduces a hard limit, attempt limit or repeat counter that interrupts the development loop.
- **FR-11**: The existing behaviour of the coding agent, the running controller and the chat agent is unchanged.
- **FR-12**: Each of the two roles is demonstrated for the declared-action path, the free-text path, the rejection of an action or candidate that was not offered, and the stage-bounded declaration of actions.
- **FR-13**: The next-release selection behaviour is demonstrated end to end and chooses the same candidate by the same criterion on the declared-action path, and a run in which either role falls back to unstructured action text or to a choice written in a fixed form in free text while declared actions are available fails the check.

## User Stories

- As the owner I want the selection agent to decide through the actions declared to it and still pick by dependencies, continuation, importance and finally queue order from what the candidates already record, so a model cannot silently invent a different ranking.
- As the owner I want the liveness judge to give its alive-or-hung verdict as a declared action while a model without that support still reaches the same verdict in free text, so long calls are stopped or kept for the same reasons as today.
- As the owner I want any regression that returns either role to unstructured action text or a fixed-form answer, while declared actions are available, to fail the checks, so this conversion cannot quietly rot.

## Acceptance Criteria

- **AC-1**: With a model that can act through declared actions, the selection agent's choice arrives as a declared action and the recorded selection names the chosen candidate and the deciding criterion; no fixed-form answer in free text is required or accepted.
- **AC-2**: An action naming a candidate that was never offered is answered back as a failed action, the offered candidates are unchanged, and no selection is recorded from that action.
- **AC-3**: With a model that cannot act through declared actions, the same candidate, criterion and reason are recorded from the free-text answer, and an answer carrying no usable choice is asked again instead of accepted.
- **AC-4**: A recorded selection names the criterion that decided it: dependency, continuation or importance when the recorded information decided it, the next criterion when the earlier one could not be judged from that information, and queue order together with the first candidate in queue order when no criterion applied.
- **AC-5**: The recorded selection is the same whether the choice arrived as a declared action or as a free-text answer, including the chosen candidate, the deciding criterion and the offered order of the candidates.
- **AC-6**: With a model that can act through declared actions the judge states its verdict as a declared verdict action, and the alive-or-hung outcome with its reason reaches the runtime unchanged.
- **AC-7**: Only the actions valid at the judge's stage are offered to it; an action it did not declare is answered back as a failed action and never executed, and unstructured action text instead of a declared action is asked again.
- **AC-8**: With a model that cannot act through declared actions the judge's verdict is read from the free-text answer with the same meaning, and an answer without a usable verdict is asked again and never recorded as a verdict.
- **AC-9**: Neither role adds a hard limit or repeat counter, the existing re-ask on an answer without a usable verdict stays in force, and only consecutive checks with no answer at all still end the watch after the existing number of such checks.
- **AC-10**: The coding agent, the running controller and the chat agent keep their existing behaviour, shown by that behaviour remaining unchanged.
- **AC-11**: Both roles are shown to work on the declared-action path, on the free-text path, against an action or candidate that was not offered, and to offer only the actions valid at their stage.
- **AC-12**: The declared next-release selection behaviour passes and records the same chosen candidate and criterion as before; a run in which either role falls back to unstructured action text or a fixed-form answer while declared actions are available turns the check red.

## Work Packages

### 1. Selection agent acts through declared stage-bounded actions
- When the model can act through actions declared to it, the selection agent declares only the actions valid at its stage — choosing exactly one of the offered candidates and stating the criterion that decided the choice — and acts on the structured choice it receives instead of requiring a choice written in a fixed form in free text.
- The selection agent never offers itself an action that invents, adds, removes or alters a candidate; an action naming anything other than one of the offered candidates is answered back as a failed action and no choice is recorded from it.
- With a model that can act through declared actions, the selection agent's choice arrives as a declared action and the recorded selection names the chosen candidate and the deciding criterion; no fixed-form answer in free text is required or accepted.
- An action naming a candidate that was never offered is answered back as a failed action, the offered candidates are unchanged, and no selection is recorded from that action.

### 2. Selection agent fallback, recorded ranking and recorded choice
- When the model cannot act through declared actions, the selection agent reaches the same choice, criterion and reason from its free-text answer, and an answer carrying no usable choice is asked again.
- The selection choice is decided only from the dependency, continuation and importance information already recorded on the offered candidates; a criterion that cannot be judged from that recorded information does not decide and the next criterion in the order applies; when no criterion applies, the existing queue order decides.
- A recorded selection names the chosen candidate and the criterion that decided it, and a choice made through a declared action is recorded exactly as a choice made from a free-text answer, including the order in which the candidates were offered.
- With a model that cannot act through declared actions, the same candidate, criterion and reason are recorded from the free-text answer, and an answer carrying no usable choice is asked again instead of accepted.
- A recorded selection names the criterion that decided it: dependency, continuation or importance when the recorded information decided it, the next criterion when the earlier one could not be judged from that information, and queue order together with the first candidate in queue order when no criterion applied.
- The recorded selection is the same whether the choice arrived as a declared action or as a free-text answer, including the chosen candidate, the deciding criterion and the offered order of the candidates.

### 3. Liveness judge acts through declared stage-bounded actions
- When the model can act through actions declared to it, the liveness judge declares only the actions valid at its stage — reading the evidence it was given and stating its single verdict — and acts on the structured actions it receives instead of requiring the verdict written in a fixed form in free text.
- The judge's verdict arrives as a declared verdict action carrying the alive-or-hung outcome and one reason; both outcomes keep the meaning they have today and the runtime's reaction to each is unchanged.
- An action the judge did not declare is answered back as a failed action and never executed, and a reply that carries unstructured action text instead of a declared action is asked again instead of being accepted as a verdict.
- With a model that can act through declared actions the judge states its verdict as a declared verdict action, and the alive-or-hung outcome with its reason reaches the runtime unchanged.
- Only the actions valid at the judge's stage are offered to it; an action it did not declare is answered back as a failed action and never executed, and unstructured action text instead of a declared action is asked again.
- With a model that cannot act through declared actions the judge's verdict is read from the free-text answer with the same meaning, and an answer without a usable verdict is asked again and never recorded as a verdict.

### 4. Liveness judge fallback, unchanged limits and preserved existing roles
- When the model cannot act through declared actions, the judge reaches the same verdict from its free-text answer; an answer carrying no usable verdict is asked again and never counted as a failure of the judgement, and only consecutive checks with no answer at all end the watch under the existing behaviour.
- Neither role introduces a hard limit, attempt limit or repeat counter that interrupts the development loop.
- The existing behaviour of the coding agent, the running controller and the chat agent is unchanged.
- Neither role adds a hard limit or repeat counter, the existing re-ask on an answer without a usable verdict stays in force, and only consecutive checks with no answer at all still end the watch after the existing number of such checks.
- The coding agent, the running controller and the chat agent keep their existing behaviour, shown by that behaviour remaining unchanged.
- Both roles are shown to work on the declared-action path, on the free-text path, against an action or candidate that was not offered, and to offer only the actions valid at their stage.

### 5. Demonstration of both roles and of the selection choice
- Each of the two roles is demonstrated for the declared-action path, the free-text path, the rejection of an action or candidate that was not offered, and the stage-bounded declaration of actions.
- The next-release selection behaviour is demonstrated end to end and chooses the same candidate by the same criterion on the declared-action path, and a run in which either role falls back to unstructured action text or to a choice written in a fixed form in free text while declared actions are available fails the check.
- The declared next-release selection behaviour passes and records the same chosen candidate and criterion as before; a run in which either role falls back to unstructured action text or a fixed-form answer while declared actions are available turns the check red.

## End-to-end Scope

—

## Scope Boundaries

- Moving the liveness judge onto declared actions and structured verdicts, keeping the free-text path as fallback.
- Moving the next-release selection agent onto declared actions and structured choices, keeping the free-text path as fallback.
- Keeping the selection ranking (dependency, continuation, importance, then existing queue order) decided only from what planned releases and roadmap entries already record.
- Keeping the judge's verdict meaning, its re-ask on an answer without a usable verdict and the existing stop after consecutive checks with no answer at all.
- Demonstrating both roles, including failure on a regression to unstructured action text or a fixed-form answer when declared actions are available.
- Introducing any hard limit, attempt limit or repeat counter that interrupts the development loop.
- Changing the existing declared-action behaviour of the coding agent, the running controller or the chat agent.
- Adding information to planned releases or roadmap entries so a criterion becomes judgeable when the recorded information cannot decide it.
- Changing which candidates the selection stage offers, what happens to a roadmap entry that becomes the active release, or when the planned version is calculated.
- Changing the watchdog's verdict meaning, its re-ask behaviour or the count of consecutive answers with no answer at all beyond moving the judge onto declared actions.
- Converting any other model-using role in this work.
- Requiring any check that reads a documentation text.

## Risks

- The liveness judge has no end-to-end scenario of its own in the declared program set; its declared-action path is shown by its own checks and by the recorded real-model run, while the selection agent is shown end to end. The gap is recorded honestly rather than claimed as covered.
- A declared-action path could let the model weigh information the candidates do not carry, which would break the owner's recorded ranking; the declaration and the accepted arguments must keep the choice grounded in what the candidates already record.
- Another task of the same release reworks the watchdog's verdict and counter behaviour; changing how the judge reads its verdict in parallel risks conflicting edits or re-opening a settled decision.
- The selection end-to-end run drives the model through the offline setup; if that setup does not present a model supporting declared actions, the run would pass on the free-text path and would not prove the declared-action path.
- A model that keeps answering without a usable verdict could loop; the owner's decision excludes a counter for that case, so only the existing stop for consecutive checks with no answer at all ends it.
- Declaring more than the stage allows would invite actions the role must refuse; each such action must be answered back as failed without recording a decision.

## Open Questions

- None.

## Assumptions

- The foundation for declared actions and structured calls delivered by earlier releases is reused; no new foundation is built.
- A model that cannot act through declared actions is one that reports no support for them; the free-text path serves it.
- The information a selection criterion may use is what planned releases and roadmap entries already record — dependencies, continuation information and importance of the affected functionality; no new information is added to candidates.
- The role names in the request map to the existing liveness judge and the existing next-release selection agent of the engine.
- The proof that no role falls back to unstructured action text includes a run against the configured real model, recorded as evidence in the task report.
- The next-release selection end-to-end run drives the model through the engine's offline model setup, so its proof of the declared-action path depends on that setup presenting a model that supports declared actions.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification.
- 1.1.0 — split into work packages of at most four acceptance criteria and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — corrected the work package acceptance indices so every criterion is covered once and no index falls outside the acceptance list.
- 1.3.0 — reworded a user story to state the outcome without implementation wording.


## Summary

model call failed: model request failed after 1 attempt(s): HTTP 402

## Files Changed

This task's own work only; work another task recorded is not part of it.

No change of this task's own work: this task has no change of its own.

## Commands

- none

## Final Test Output

```
not run
```

## Actions

- none
