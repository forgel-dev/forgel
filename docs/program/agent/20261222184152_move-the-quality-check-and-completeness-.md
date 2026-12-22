# Agent Run: Move the quality check and completeness decision onto native tool calling

- Task: `20261222184152_move-the-quality-check-and-completeness-`
- Status: `failed`
- Repository: `main`
- Steps: 1
- Finished: 2026-12-22T18:42:32+00:00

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
- Estimated input tokens (all calls): 29361
- Provider input/output tokens: 0 / 0
- Provider cache hit/miss tokens: 0 / 0
- Estimated prompt at the end: 29361 tokens
- State: not needed

## Specification (`docs/program/specs/20261222184152_move-the-quality-check-and-completeness-.md`)

# Task Spec: Move the quality check and completeness decision onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the quality check and completeness decision onto native tool calling |
| Project | — |
| Task | `20261222184152_move-the-quality-check-and-completeness-` |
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

Two judgement gates of the engine — the quality check that decides whether a task's declared checks passed, and the completeness decision that decides whether a release is complete — still take their judgement from the model as plain text. A tool-capable model then answers with tool markup or with a fixed JSON block written as prose, so the runtime has to guess the verdict from text and re-asks. The owner has decided that every remaining model-using role must declare its stage-allowed actions through native tool calling and execute structured calls, keeping the text path as fallback, while the existing native paths of the coding agent, controller and chat agent stay in force and no hard limit or retry counter is introduced.

**Outcome:** Both the quality check and the completeness decision declare to a tool-capable model only the actions valid at their own stage and take their judgement from the structured calls it returns, while a model or service without native tool support still reaches the same judgement through the existing text path. A model that can use native tools but answers without a structured call produces no judgement and is asked again under the existing continuation rules, with no hard limit or retry counter introduced. The outcomes each gate can produce, the existing native behaviour of the coding agent, controller and chat agent, and the runtime's practice of asking again on an unusable answer are unchanged. Both gates are covered by the repository's own checks and by the declared end-to-end scenarios exercised against the deterministic model stand-in; those checks fail if either gate ever falls back to tool markup or fixed JSON while native tools are available. The live real-model run is left to the final proof task of the release.

## Product Intent

The owner recorded that every model-using role — including the quality check and the completeness decision — declares the actions allowed at its stage through native tool calling and executes structured calls instead of relying on markup or fixed JSON in prose, with the text path kept as fallback for models and services without native tool support, with the coding agent, controller and chat agent native paths left in force, with no hard limit or retry counter that interrupts the development cycle, and with a real run plus an end-to-end check that proves the roles do not fall back and fails on regression. For this task the proof is the repository's own deterministic checks and the declared gate end-to-end scenarios against the deterministic model stand-in; the live real-model run across all converted roles belongs to the final proof task of the release.

## User Experience

Tasks and releases end the way they do today: when the quality check judges a task's declared checks, or the completeness decision judges a finished release, the owner sees the same verdict and the same downstream result. What changes is reliability. A tool-capable model expresses its judgement as structured calls; markup or a fixed JSON block written into prose is never accepted as a verdict, and a native-capable model that answers without a structured call yields no judgement and is asked again under the existing continuation rules, with no hard limit or retry counter. With a model that cannot use native tools the gates behave exactly as before.

## Roadmap

—

## Goals

- Both the quality check and the completeness decision declare their stage-allowed actions through native tool calling and execute structured calls.
- The text path remains a working fallback that reaches the same verdict for the same evidence for models and services without native tool support.
- A native-capable model answering without a structured call produces no judgement and is asked again under the existing continuation rules, with no limit or counter introduced.
- Each gate declares only actions valid at its own stage and refuses anything outside it.
- Neither gate accepts tool markup or a fixed JSON block in prose as a verdict while native tools are available.
- The existing native behaviour of the coding agent, the controller and the chat agent stays unchanged.
- No hard limit or retry counter that interrupts the development cycle is introduced.
- Both gates are covered by the repository's own checks and by the declared end-to-end scenarios against the deterministic model stand-in, which fail on regression; the live real-model run belongs to the final proof task of the release.

## Non-Goals

- Converting any other model-using role (planner, requirements writer, planner gates, release auditor, task reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent) — those belong to other releases of the same roadmap entry.
- Changing the existing native paths of the coding agent, the controller or the chat agent.
- Changing what either gate decides, the outcomes it can produce, or what happens downstream from a verdict.
- Introducing a hard limit, retry counter or back-off that interrupts the development cycle.
- A live real-model run in this task; the live real-model run and the cross-role native-tool proof belong to the final proof task of the release.
- Changing the ranking criteria the selection agent applies, which are settled separately by the owner's recorded answer.
- Touching the client repository.
- Adding any automated check that reads documentation text.
- Redesigning the model integration, the native tool-calling foundation or prompt composition beyond these two gates.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Every remaining model-using role — including the quality check and the completeness decision — declares the actions allowed at its stage through native tool calling and executes structured calls, keeping the JSON/text fallback; each role needs tests; a real run and an end-to-end check prove no role falls back to tool markup or fixed JSON when native tools are available and fail on regression; no hard limit or retry counter that interrupts the development cycle may be introduced; the existing native paths of the coding agent, controller and chat agent stay in force. | Owner message, requirement 2 (recorded as D-104) |
| — | Every model-using agent declares its actions through native tool calling and executes structured calls instead of text markup, so no role depends on the model guessing JSON in free text. | Owner message recorded as D-102 |
| — | Every model-using agent gets native tool calling by analogy with the coding agent, with no hard limit or counter of repeated attempts that interrupts the development cycle. | Owner message recorded as D-100 |
| — | No hard limits or retry counters that interrupt the development cycle may be introduced. | Owner message recorded as D-085 and D-087 |
| — | End-to-end rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner message recorded as D-122 |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Owner messages recorded as D-023 and D-123 |

## Functional Requirements

- **FR-1**: The gate that judges a task's declared checks declares to a tool-capable model, through native tool calling, the verdict actions valid at its stage, so the model expresses its judgement as structured calls instead of prose.
- **FR-2**: When the model returns structured calls, the judgement of the quality check is taken from those calls, and the same evidence produces the same verdict the gate records today.
- **FR-3**: When the model or service cannot use native tools, the quality check still reaches the same judgement through the text path already in force; a model that can use native tools but answers without a structured call produces no accepted judgement and is asked again under the existing continuation rules, with no hard limit or retry counter introduced.
- **FR-4**: While native tools are available for a model that can use them, tool markup or a fixed JSON block written as prose is not accepted as the quality check's judgement.
- **FR-5**: The gate that decides whether a release is complete declares to a tool-capable model, through native tool calling, the completion outcomes valid at its stage, so the model expresses its decision as structured calls instead of prose.
- **FR-6**: When the model returns structured calls, the completeness decision is taken from those calls, and the same evidence produces the same decision the gate records today.
- **FR-7**: When the model or service cannot use native tools, the completeness decision still reaches the same decision through the text path already in force; a model that can use native tools but answers without a structured call produces no accepted decision and is asked again under the existing continuation rules, with no hard limit or retry counter introduced.
- **FR-8**: While native tools are available for a model that can use them, tool markup or a fixed JSON block written as prose is not accepted as the completeness decision.
- **FR-9**: Each gate declares only the actions valid at its own stage; an action outside that set is refused and never carried out.
- **FR-10**: The outcomes each gate can produce and their meaning stay exactly as today; only the way the model expresses its judgement changes.
- **FR-11**: The coding agent, the controller and the chat agent keep their existing native tool-calling behaviour unchanged.
- **FR-12**: Neither gate introduces a limit or counter of repeated attempts that interrupts the development cycle; an answer that yields no usable judgement is asked again as the runtime already does.
- **FR-13**: The declared end-to-end check exercises the quality check and the completeness decision on the real product stack through the deterministic model stand-in and fails when either gate falls back to tool markup or fixed JSON while native tools are available.
- **FR-14**: Every end-to-end scenario added for these two gates has an outcome that is deterministic and verifiable, and state is fully reset between them or between their group and other scenarios with a reset cost proportionate to the goal.

## User Stories

- As the owner, I want the quality check and the completeness decision to declare their stage-allowed actions through native tool calling so that a tool-capable model expresses its verdict as structured calls instead of markup or a fixed JSON block in prose.
- As the owner, I want the text path kept as fallback for models and services without native tool support so that they still reach the same verdict, while a native-capable model answering without a structured call is asked again rather than decided from prose.
- As the owner, I want the repository's own checks and the declared end-to-end scenarios against the deterministic model stand-in to fail on regression, so that a later change cannot quietly put either gate back on tool markup; the live real-model run belongs to the final proof task of the release.

## Acceptance Criteria

- **AC-1**: With native tools available through the deterministic model stand-in, the quality check reaches its verdict from the structured calls it declared for its stage, and the same evidence yields the verdict the gate records today.
- **AC-2**: With a model or service that cannot use native tools, the quality check reaches the same verdict through the text path; with a native-capable model that answers without a structured call, no judgement is accepted and the model is asked again under the existing continuation rules, with no hard limit or retry counter introduced.
- **AC-3**: While native tools are available, the quality check's verdict comes only from the structured calls of its declared set: tool markup or a fixed JSON block produced as prose is not accepted as its verdict, and an action outside its stage's declared set is refused and never carried out.
- **AC-4**: For the same evidence the quality check reports one and the same verdict on the native path and on the text path.
- **AC-5**: With native tools available through the deterministic model stand-in, the completeness decision reaches its decision from the structured calls it declared for its stage, and the same evidence yields the decision the gate records today.
- **AC-6**: With a model or service that cannot use native tools, the completeness decision reaches the same decision through the text path; with a native-capable model that answers without a structured call, no decision is accepted and the model is asked again under the existing continuation rules, with no hard limit or retry counter introduced.
- **AC-7**: While native tools are available, the completeness decision comes only from the structured calls of its declared set: tool markup or a fixed JSON block produced as prose is not accepted as its decision, and an action outside its stage's declared set is refused and never carried out.
- **AC-8**: For the same evidence the completeness decision reports one and the same decision on the native path and on the text path.
- **AC-9**: Neither gate introduces a limit or a counter of repeated attempts that interrupts the development cycle, and an answer that yields no usable judgement is asked again exactly as before.
- **AC-10**: The coding agent, the controller and the chat agent keep their existing native tool-calling behaviour, and the repository's checks that describe it still pass without being weakened.
- **AC-11**: The outcomes each gate can produce and their downstream effects are unchanged from today.
- **AC-12**: The repository's own checks for both gates pass against the deterministic model stand-in that offers native tools and against the text-only fallback, and the declared quality-check and completeness-decision end-to-end scenarios pass against that stand-in.
- **AC-13**: The declared end-to-end scenarios for these gates pass on the real product stack through the deterministic model stand-in, and the same scenarios fail when a gate answers with tool markup or a fixed JSON block while native tools are available.
- **AC-14**: The added end-to-end scenarios have deterministic, verifiable outcomes and reset state between scenarios or groups so that execution order cannot change any result, at a cost proportionate to the goal.

## Work Packages

### 1. Quality check judgement through native tool declarations
- The gate that judges a task's declared checks declares to a tool-capable model, through native tool calling, the verdict actions valid at its stage, so the model expresses its judgement as structured calls instead of prose.
- When the model returns structured calls, the judgement of the quality check is taken from those calls, and the same evidence produces the same verdict the gate records today.
- When the model or service cannot use native tools, the quality check still reaches the same judgement through the text path already in force; a model that can use native tools but answers without a structured call produces no accepted judgement and is asked again under the existing continuation rules, with no hard limit or retry counter introduced.
- While native tools are available for a model that can use them, tool markup or a fixed JSON block written as prose is not accepted as the quality check's judgement.
- With native tools available through the deterministic model stand-in, the quality check reaches its verdict from the structured calls it declared for its stage, and the same evidence yields the verdict the gate records today.
- With a model or service that cannot use native tools, the quality check reaches the same verdict through the text path; with a native-capable model that answers without a structured call, no judgement is accepted and the model is asked again under the existing continuation rules, with no hard limit or retry counter introduced.
- While native tools are available, the quality check's verdict comes only from the structured calls of its declared set: tool markup or a fixed JSON block produced as prose is not accepted as its verdict, and an action outside its stage's declared set is refused and never carried out.
- For the same evidence the quality check reports one and the same verdict on the native path and on the text path.

### 2. Completeness decision through native tool declarations
- The gate that decides whether a release is complete declares to a tool-capable model, through native tool calling, the completion outcomes valid at its stage, so the model expresses its decision as structured calls instead of prose.
- When the model returns structured calls, the completeness decision is taken from those calls, and the same evidence produces the same decision the gate records today.
- When the model or service cannot use native tools, the completeness decision still reaches the same decision through the text path already in force; a model that can use native tools but answers without a structured call produces no accepted decision and is asked again under the existing continuation rules, with no hard limit or retry counter introduced.
- While native tools are available for a model that can use them, tool markup or a fixed JSON block written as prose is not accepted as the completeness decision.
- With native tools available through the deterministic model stand-in, the completeness decision reaches its decision from the structured calls it declared for its stage, and the same evidence yields the decision the gate records today.
- With a model or service that cannot use native tools, the completeness decision reaches the same decision through the text path; with a native-capable model that answers without a structured call, no decision is accepted and the model is asked again under the existing continuation rules, with no hard limit or retry counter introduced.
- While native tools are available, the completeness decision comes only from the structured calls of its declared set: tool markup or a fixed JSON block produced as prose is not accepted as its decision, and an action outside its stage's declared set is refused and never carried out.
- For the same evidence the completeness decision reports one and the same decision on the native path and on the text path.

### 3. Stage-bounded declarations and preserved behaviour
- Each gate declares only the actions valid at its own stage; an action outside that set is refused and never carried out.
- The outcomes each gate can produce and their meaning stay exactly as today; only the way the model expresses its judgement changes.
- The coding agent, the controller and the chat agent keep their existing native tool-calling behaviour unchanged.
- Neither gate introduces a limit or counter of repeated attempts that interrupts the development cycle; an answer that yields no usable judgement is asked again as the runtime already does.
- Neither gate introduces a limit or a counter of repeated attempts that interrupts the development cycle, and an answer that yields no usable judgement is asked again exactly as before.
- The coding agent, the controller and the chat agent keep their existing native tool-calling behaviour, and the repository's checks that describe it still pass without being weakened.
- The outcomes each gate can produce and their downstream effects are unchanged from today.

### 4. Deterministic proof and end-to-end regression check
- The declared end-to-end check exercises the quality check and the completeness decision on the real product stack through the deterministic model stand-in and fails when either gate falls back to tool markup or fixed JSON while native tools are available.
- Every end-to-end scenario added for these two gates has an outcome that is deterministic and verifiable, and state is fully reset between them or between their group and other scenarios with a reset cost proportionate to the goal.
- The repository's own checks for both gates pass against the deterministic model stand-in that offers native tools and against the text-only fallback, and the declared quality-check and completeness-decision end-to-end scenarios pass against that stand-in.
- The declared end-to-end scenarios for these gates pass on the real product stack through the deterministic model stand-in, and the same scenarios fail when a gate answers with tool markup or a fixed JSON block while native tools are available.
- The added end-to-end scenarios have deterministic, verifiable outcomes and reset state between scenarios or groups so that execution order cannot change any result, at a cost proportionate to the goal.

## End-to-end Scope

—

## Scope Boundaries

- The quality check gate: declare its stage-allowed verdict actions through native tool calling and take its judgement from the structured calls returned.
- The completeness decision gate: same native declaration and structured execution.
- Keep the existing text path as fallback so a model or service without native tool support reaches the same judgement.
- A native-capable model that answers without a structured call produces no judgement and is asked again under the existing continuation rules, with no hard limit or retry counter introduced.
- Neither gate accepts tool markup or a fixed JSON block produced as prose as a valid judgement while native tools are available.
- Stage-bounded declarations: each gate declares only actions valid at its own stage and refuses anything outside that set.
- The existing native behaviour of the coding agent, the controller and the chat agent stays unchanged.
- The repository's own checks cover both gates and the declared end-to-end scenarios against the deterministic model stand-in fail on regression; the live real-model run belongs to the final proof task.
- Converting any other model-using role (planner, requirements writer, planner gates, release auditor, task reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent) — those belong to other releases of the same roadmap entry.
- Changing the existing native paths of the coding agent, the controller or the chat agent.
- Changing what either gate decides, the outcomes it can produce, or what happens downstream from a verdict.
- Introducing a hard limit, retry counter or back-off that interrupts the development cycle.
- A live real-model run in this task; the live real-model run and the cross-role native-tool proof belong to the final proof task of the release.
- Changing the ranking criteria the selection agent applies, which are settled separately by the owner's recorded answer.
- Touching the client repository.
- Adding any automated check that reads documentation text.
- Redesigning the model integration, the native tool-calling foundation or prompt composition beyond these two gates.

## Risks

- The two gates may carry more information in their verdicts than a single call (per-check results plus an overall outcome); a declaration that loses detail would silently change downstream routing.
- The native path and the text path can drift and give different verdicts for the same evidence; only checks that exercise both against the same evidence catch this.
- If the text fallback is triggered for a native-capable model that answered in prose, the contradiction the owner rejected returns; checks must fail when a native-capable model's prose answer decides a gate outcome.
- The deterministic model stand-in proves each gate's native and fallback paths and guards against regression, but not the live provider's behaviour; the final proof task owns the live real-model run.
- The end-to-end scenarios must fail when a gate regresses to markup; a scenario that only asserts the happy path lets a regression through.
- An implementer may be tempted to add a counter or limit for answers without a usable judgement, which the owner has explicitly forbidden.
- If the completeness decision gate does not exist in the assumed form, the task must record the real starting point rather than invent one.
- The proposed end-to-end scenario names must match the declared set, otherwise the declared scenarios cannot run and verification is inconclusive.
- State reset between the new scenarios and the existing native-gate scenarios must stay cheap, otherwise the end-to-end run becomes disproportionately slow.

## Open Questions

- None.

## Assumptions

- Both gates already exist in the engine and today take their judgement from a model answer written as prose or JSON; this task converts how the judgement is expressed and read, not what the gate decides.
- The shared native tool-calling foundation and the roles converted in earlier releases are available to these gates, so no new foundation work is needed here.
- The quality check returns a judgement on a task's declared checks together with an overall gate outcome, and the completeness decision returns whether a release is complete together with its reasons; these action sets are what each gate declares at its stage.
- The two new end-to-end scenarios are added to the declared end-to-end set under the names used in this specification, alongside the scenarios that already cover native gates.
- The gate conversions are proven in this task by the repository's own checks and the declared gate end-to-end scenarios exercised against the deterministic model stand-in that offers native tools; the live real-model run across all converted roles belongs to the final proof task of the release.
- A native-capable model that answers without a structured call is re-asked by the runtime's existing continuation rules without any new limit or counter.
- The ranking criteria the selection agent applies, settled by the owner's recorded answer, are outside this task and are not changed here.
- The behaviour to match is the native tool calling already implemented for the coding agent, the controller and the chat agent.
- The current behaviour of the completeness decision gate is confirmed before the change; if it differs from the assumed form, the task records the real starting point instead of inventing one.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- PLAN.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — 2026-12-20 — Initial specification: quality check and completeness decision moved onto native tool calling with a text fallback, stage-bounded declarations, unchanged outcomes, a recorded real run and an end-to-end regression check.
- 1.1.0 — 2026-12-20 — Grouped requirements and acceptance into four titled work packages of at most four acceptance criteria, and restated requirements, acceptance, constraints, goals, stories, assumptions and risks as observable behaviour only.
- 1.2.0 — 2026-12-20 — Removed the live real-model run requirement, acceptance line and assumption from this conversion task; its proof is restated over the repository's own deterministic checks and the declared quality-check and completeness-decision end-to-end scenarios against the deterministic model stand-in, leaving the live real-model run to the final proof task of the release.
- 1.3.0 — 2026-12-20 — Removed the contradiction in the fallback clauses: the text path now serves only a model or service that cannot use native tools, while a native-capable model answering without a structured call produces no judgement and is asked again under the existing continuation rules with no hard limit or retry counter introduced; acceptance restated so that while native tools are available the verdict comes only from the declared structured calls.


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
