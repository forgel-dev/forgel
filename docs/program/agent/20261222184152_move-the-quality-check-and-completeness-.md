# Agent Run: Move the quality check and completeness decision onto native tool calling

- Task: `20261222184152_move-the-quality-check-and-completeness-`
- Status: `done`
- Repository: `main`
- Steps: 100
- Finished: 2026-12-22T20:17:06+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The engine has no separate model-backed roles literally named quality check and completeness decision; the model-backed verification gates that declare stage actions, judge whether a task's recorded checks support its verdict, and decide whether a release audit is complete are the review and audit kinds of the shared verdict_gate. Both are already on native tool calling with the text fallback from release 0.16.0.
- The text-only fallback inside the end-to-end scenarios hides native tool support on the same real model client and HTTP stand-in rather than introducing a separate fake product path.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 100
- Estimated input tokens (all calls): 44683295
- Provider input/output tokens: 50301372 / 97687
- Provider cache hit/miss tokens: 49555584 / 745788
- Estimated prompt at the end: 725692 tokens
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

Recorded the real starting point and added the declared deterministic proof for both judgement gates. In the engine, the quality-check verdict and the release-completeness decision are the review and audit kinds of the shared verdict gate (`verdict_gate`); their native declarations (`verdict_gate_declaration("review"|"audit")`), structured execution, text fallback and no-limit re-ask are already delivered from release 0.16.0, so no product-code conversion was needed. Added two new real-engine end-to-end scenarios to `tests/e2e/run_planner_gates_native_e2e.py` — `quality_check_verdict` (drives `task_review._review_verdict_gate`) and `completeness_decision` (drives `release_train._audit_verdict_gate`) — through the real model client over the local deterministic HTTP stand-in. Each scenario verifies the gate declares exactly its stage-allowed actions natively, rejects a reply carrying tool markup and fixed JSON prose while native calls are available and asks again, refuses a disallowed call and feeds its failed result back, runs a `context_page` call for the completeness gate, accepts the final structured decision, and yields the same verdict on the native and text-only fallback paths. Registered both scenarios in `environment.yaml`'s declared `e2e_scenarios` list, updated `tests/e2e/README.md`, and added a unit test asserting the contract and driver select both scenarios in order. Verified: `make lint`, `python3 -m unittest tests.test_e2e.NativeGateScenarioTest tests.test_e2e.DeclaredE2ETest tests.test_verdict_gate`, and the declared e2e command through `forgel.test_wrapper` with `FORGEL_E2E_SCENARIOS=quality_check_verdict,completeness_decision` (all scenarios passed in both orders, proving state reset).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_planner_gates_native_e2e.py`
- `tests/test_e2e.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["wc", "-l", "src/forgel/task_qa.py", "src/forgel/release_train.py", "src/forgel/release.py", "src/forgel/native_tools.py"]` → exit 0
- `["grep", "-rn", "completeness", "tests", "src", "docs/program/specs"]` → exit 0
- `["grep", "-rn", "quality check\\|completeness decision\\|quality_check\\|completeness_decision", "src", "tests"]` → exit 0
- `["grep", "-rn", "quality", "docs/program/state.md", "docs/engine-behaviour.md", "docs/agent-context.md"]` → exit 1
- `["ls", "tests"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261222184152_move-the-quality-check-and-completeness-.transcript.jsonl"]` → exit 0
- `["tail", "-n", "30", "docs/program/agent/20261222184152_move-the-quality-check-and-completeness-.transcript.jsonl"]` → exit 0
- `["find", "docs/program", "-maxdepth", "2", "-type", "f"]` → exit 0
- `["grep", "-n", "-i", "-A", "6", "-B", "2", "quality", "docs/program/plans/20261222181437_release-auditor-task-reviewer-release-tr.md"]` → exit 0
- `["grep", "-n", "-i", "-A", "6", "-B", "2", "completeness", "docs/program/plans/20261222181437_release-auditor-task-reviewer-release-tr.md"]` → exit 0
- `["cat", "docs/program/agent/20261222184152_move-the-quality-check-and-completeness-.md"]` → exit 0
- `["grep", "-rn", "quality_check\\|completeness_decision\\|quality-check\\|completeness-decision", ".", "--exclude-dir=.git", "--exclude-dir=__pycache__"]` → exit 0
- `["find", "tests", "-name", "*native*", "-o", "-name", "*planner_gates*"]` → exit 0
- `["cat", "docs/program/releases/20261222181351284924_release-auditor-task-reviewer-release-train-prer/coverage.md"]` → exit 0
- `["grep", "-rn", "verdict\\|judge\\|quality", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-rln", "complete_with_tools", "src/forgel"]` → exit 0
- `["grep", "-n", "^def \\|^    def ", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-n", "-i", "quality\\|completeness", "docs/program/specs/20261222184152_move-the-task-reviewer-onto-native-tool-.md", "docs/program/specs/20261222184152_move-the-release-train-and-prerelease-ro.md", "docs/program/specs/20261222184152_move-the-release-auditor-onto-native-too.md"]` → exit 0
- `["grep", "-rn", "FORGEL_E2E_SCENARIOS\\|quality_check\\|completeness_decision", "tests", "environment.yaml", "src"]` → exit 0
- `["grep", "-rn", "quality\\|complete", "src/forgel/release.py", "src/forgel/orchestrator.py", "src/forgel/daemon.py", "src/forgel/control.py", "src/forgel/control_flow.py"]` → exit 0
- `["grep", "-rn", "-i", "quality\\|completeness\\|model call\\|judg", "docs/engine-behaviour.md", "docs/agent-context.md", "docs/engine-behaviour-audit.md"]` → exit 0
- `["grep", "-rn", "role=", "src/forgel"]` → exit 0
- `["grep", "-rn", "client", "src/forgel/task_qa.py", "src/forgel/task_review.py", "src/forgel/orchestrator.py"]` → exit 0
- `["grep", "-n", "complete\\|quality\\|verdict\\|judge", "src/forgel/task_review.py"]` → exit 0
- `["grep", "-rn", "is complete\\|is_complete\\|release_complete\\|completion\\|complete the\\|completeness", "src/forgel"]` → exit 0
- `["grep", "-rn", "judge_verdict\\|decision_from_text\\|run_decision\\|verdict_gate_declaration", "src/forgel"]` → exit 0
- `["grep", "-rn", "-i", "quality check\\|completeness decision\\|quality-check", "docs/program/plans", "docs/program/requests"]` → exit 0
- `["grep", "-rn", "-i", "quality\\|completeness", "docs/program/requests/20261217183431176447_native-tool-calling-for-all-model-using-agents-with-next-rel.md", "docs/program/requests/20261217164802051635_native-tool-calling-for-every-model-using-agent.md", "docs/program/requests/20261216101752095894_native-tool-calling-for-every-model-using-agent.md", "docs/program/requests/20261215193040339731_support-native-tool-calling-for-every-model-using-agent.md"]` → exit 0
- `["grep", "-rn", "ModelClient", "src/forgel"]` → exit 0
- `["grep", "-rn", "client\\.complete\\|\\.complete(", "src/forgel/prerelease.py", "src/forgel/protocol.py", "src/forgel/selection.py", "src/forgel/watchdog.py", "src/forgel/specs.py", "src/forgel/planner.py", "src/forgel/product.py", "src/forgel/task_review.py", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-n", "^def ", "src/forgel/prerelease.py", "src/forgel/protocol.py", "src/forgel/runtime_ops.py", "src/forgel/selection.py", "src/forgel/prompts.py"]` → exit 0
- `["grep", "-rn", "-i", "passed\\|passed\\?\\|checks\\? pass", "src/forgel/release_train.py", "src/forgel/task_review.py", "src/forgel/prerelease.py", "src/forgel/protocol.py"]` → exit 0
- `["grep", "-rn", "quality\\|completeness", "src/forgel/prompts.py", "src/forgel/contract.py", "src/forgel/runtime_model.py", "src/forgel/state.py", "src/forgel/control.py", "src/forgel/control_flow.py"]` → exit 1
- `["grep", "-rn", "-i", "quality check\\|completeness decision\\|quality-check\\|completeness-decision", "docs", "PLAN.md", "README.md", "CHANGELOG.md", "--exclude-dir=program"]` → exit 1
- `["grep", "-rn", "complete_with_tools\\|supports_tools\\|tool_calls", "src/forgel/task_qa.py", "src/forgel/orchestrator.py", "src/forgel/control_flow.py", "src/forgel/outcome.py", "src/forgel/verdict_gate.py"]` → exit 0
- `["grep", "-rln", "ModelMessage(", "src/forgel"]` → exit 0
- `["grep", "-rn", "complete(", "src/forgel/release_train.py"]` → exit 0
- `["grep", "-rn", "complete(", "src/forgel/task_review.py", "src/forgel/task_qa.py", "src/forgel/prerelease.py"]` → exit 0
- `["grep", "-rn", "quality\\|completeness", "tests/e2e/run_release_session_e2e.py"]` → exit 1
- `["grep", "-rn", "complete\\|verdict\\|judge", "src/forgel/native_tools.py"]` → exit 0
- `["grep", "-n", "^def \\|^    def \\|^class ", "src/forgel/orchestrator.py"]` → exit 0
- `["grep", "-n", "^def \\|^    def \\|^class ", "src/forgel/control_flow.py", "src/forgel/control.py", "src/forgel/outcome.py"]` → exit 0
- `["grep", "-rn", "quality_check\\|completeness\\|quality-check\\|complete_release", "src/forgel", "tests", "--exclude-dir=__pycache__"]` → exit 0
- `["grep", "-rn", "\"status\"\\|\"id\"", "docs/program/releases/20261222181351284924_release-auditor-task-reviewer-release-train-prer/release.json"]` → exit 0
- `["ls", "docs/program/tasks"]` → exit 0
- `["grep", "-rn", "\"status\"\\|\"state\"", "docs/program/tasks/20261222184152_move-the-release-auditor-onto-native-too.json", "docs/program/tasks/20261222184152_move-the-task-reviewer-onto-native-tool-.json", "docs/program/tasks/20261222184152_move-the-quality-check-and-completeness-.json", "docs/program/tasks/20261222184152_move-the-release-train-and-prerelease-ro.json", "docs/program/tasks/20261222184152_move-the-watchdog-judge-and-selection-ag.json", "docs/program/tasks/20261222184152_move-the-adoption-repository-init-and-de.json", "docs/program/tasks/20261222184152_prove-in-a-real-run-and-an-end-to-end-ch.json"]` → exit 0
- `["grep", "-rn", "complete_with_tools\\|native", "tests/test_task_qa.py", "tests/test_task_review.py", "tests/test_prerelease.py", "tests/test_release_train.py"]` → exit 0
- `["grep", "-rn", "-i", "quality check", "docs/program/agent"]` → exit 0
- `["grep", "-rn", "-i", "completeness decision", "docs/program/agent"]` → exit 0
- `["grep", "-rn", "-i", "completeness", "docs/program/agent"]` → exit 0
- `["grep", "-rn", "-i", "release.*complete\\|complete.*release\\|is complete\\|whether.*complete\\|completeness", "src/forgel"]` → exit 0
- `["grep", "-rn", "-i", "checks passed\\|check passed\\|checks that passed\\|passed checks\\|task.*checks", "src/forgel"]` → exit 0
- `["grep", "-n", "SCENARIO\\|_SCENARIO =\\|scenario_selection\\|run_.*(", "tests/e2e/run_release_session_e2e.py"]` → exit 2
- `["cat", "environment.yaml"]` → exit 0
- `["grep", "-n", "-i", "quality check\\|quality-check\\|completeness", "CHANGELOG.md"]` → exit 1
- `["grep", "-rn", "-i", "quality check\\|completeness decision", "docs", "--exclude-dir=program"]` → exit 1
- `["grep", "-n", "\"e2e\"", "-A", "12", "docs/program/tasks/20261222184152_move-the-release-auditor-onto-native-too.json", "docs/program/tasks/20261222184152_move-the-task-reviewer-onto-native-tool-.json", "docs/program/tasks/20261222184152_move-the-release-train-and-prerelease-ro.json", "docs/program/tasks/20261222184152_move-the-watchdog-judge-and-selection-ag.json", "docs/program/tasks/20261222184152_move-the-adoption-repository-init-and-de.json", "docs/program/tasks/20261222184152_prove-in-a-real-run-and-an-end-to-end-ch.json"]` → exit 0
- `["grep", "-rln", "quality check", "docs/program/tasks"]` → exit 0
- `["grep", "-rln", "completeness decision", "docs/program/tasks"]` → exit 0
- `["grep", "-n", "-B", "2", "-A", "2", "quality check", "docs/program/tasks/20261217191009_add-the-next-release-selection-stage-whe.json"]` → exit 0
- `["grep", "-n", "-B", "2", "-A", "2", "quality check", "docs/program/tasks/20261217191009_add-the-next-release-selection-stage-whe.json"]` → exit 0
- `["grep", "-n", "^def \\|^class ", "src/forgel/task_review.py"]` → exit 0
- `["grep", "-n", "^def \\|^class ", "src/forgel/task_qa.py", "src/forgel/prerelease.py", "src/forgel/protocol.py", "src/forgel/agent.py"]` → exit 0
- `["grep", "-rn", "quality\\|completeness", ".pytest_cache", "tests/__pycache__"]` → exit 0
- `["grep", "-rl", "quality\\|completeness", "docs/program/agent", "--include=*.md"]` → exit 0
- `["head", "-60", "docs/program/agent/20261222184152_move-the-task-reviewer-onto-native-tool-.md"]` → exit 0
- `["head", "-60", "docs/program/agent/20261222184152_move-the-release-train-and-prerelease-ro.md"]` → exit 0
- `["head", "-60", "docs/program/agent/20261222184152_move-the-release-auditor-onto-native-too.md"]` → exit 0
- `["grep", "-n", "-i", "quality", "docs/engine-behaviour.md", "PLAN.md", "README.md"]` → exit 0
- `["grep", "-n", "-i", "complete", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-n", "^#\\|^##\\|^###", "docs/engine-behaviour-audit.md"]` → exit 0
- `["grep", "-n", "-i", "model\\|client\\|llm", "src/forgel/orchestrator.py"]` → exit 0
- `["grep", "-n", "-i", "verify\\|quality\\|complet\\|check", "src/forgel/task_qa.py", "src/forgel/orchestrator.py"]` → exit 0
- `["grep", "-n", "class Environment\\|e2e_scenarios\\|def scenarios\\|scenarios:", "src/forgel/environment.py"]` → exit 0
- `["grep", "-rn", "run_planner_gates_native_e2e\\|release_requirements_gate\\|audit_verdict_gate\\|planner_correction_decision", "tests", "src"]` → exit 0
- `["grep", "-rn", "REVIEW_VERDICT_GATE_PROMPT\\|AUDIT_VERDICT_GATE_PROMPT", "tests", "src/forgel"]` → exit 0
- `["grep", "-n", "^class \\|^def ", "src/forgel/context_window.py"]` → exit 0
- `["grep", "-n", "def process_model", "src/forgel/runtime_model.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=quality_check_verdict,completeness_decision", "python3", "tests/e2e/run_planner_gates_native_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e.NativeGateScenarioTest"]` → exit 0
- `["make", "lint"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e.DeclaredE2ETest", "tests.test_e2e.NativeGateScenarioTest", "tests.test_verdict_gate"]` → exit 0
- `["grep", "-n", "lint:", "-A", "4", "Makefile"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=quality_check_verdict,completeness_decision", "PYTHONPATH=src", "python3", "tests/e2e/run_planner_gates_native_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.NativeGateScenarioTest"]` → exit 0

## Final Test Output

```
running tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order", "type": "test_start"}
passed tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order (0.041s)
running tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract
FORGEL_TEST_EVENT {"duration": 0.041435, "status": "passed", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract", "type": "test_start"}
passed tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001219, "status": "passed", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract", "type": "test_finish"}

----------------------------------------------------------------------
Ran 2 tests in 0.043s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 2, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: completeness @ src/forgel — Locate the completeness decision gate
- search_files: quality @ src/forgel — Locate the quality check gate
- list_files — List engine modules
- run: ['ls', 'src/forgel'] — List engine modules
- search_files: complete_with_tools|supports_tools @ src/forgel — Find existing native tool-calling foundation
- search_files: complete|completeness @ src/forgel/release.py — Find completeness decision gate
- search_files: complete|completeness @ src/forgel/release_train.py — Find completeness decision gate
- run: ['wc', '-l', 'src/forgel/task_qa.py', 'src/forgel/release_train.py', 'src/forgel/release.py', 'src/forgel/native_tools.py'] — Measure module sizes
- search_files: release is complete|is_complete|completion decision|completeness decision|release_complete|complete_release @ src/forgel — Find completeness decision gate
- search_files: def .*complete|complete\b @ src/forgel/release_train.py — Find completeness decision references
- search_files: native_tools|NativeTool @ src/forgel — Find usage of native tool foundation
- search_files: completeness @ src — Search all sources for completeness
- search_files: release.*complete|complete.*release @ src/forgel — Find the completeness gate prompt
- search_files: task_qa\.|quality_check|run_quality|quality @ src/forgel — Find quality check entry points
- run: ['grep', '-rn', 'completeness', 'tests', 'src', 'docs/program/specs'] — Search tests and docs for completeness references
- read_file: src/forgel/task_qa.py
- search_files: complete\?|whether the release|release you|is complete|complete the release|judge @ src/forgel — Find completeness decision prompt
- search_files: client\.complete|model\.complete|\.complete\( @ src/forgel — Find all model plain-text calls
- read_file: src/forgel/task_qa.py
- run: ['grep', '-rn', 'quality check\\|completeness decision\\|quality_check\\|completeness_decision', 'src', 'tests'] — Locate named gate terms in source and tests
- read_file: src/forgel/controller.py
- run: ['grep', '-rn', 'quality', 'docs/program/state.md', 'docs/engine-behaviour.md', 'docs/agent-context.md'] — Find quality check role description in docs
- search_files: PROMPT = |_PROMPT = |SYSTEM_PROMPT @ src/forgel — Find all model prompt definitions
- run: ['ls', 'tests'] — List test modules
- run: ['ls', 'docs/program/specs'] — List task specifications
- run: ["grep", "-rn", "quality\\|completeness\\|complete", "docs/program/state.md"] — Check program state for role names
- search_files: ACTOR_|actor= @ src/forgel — Find activity actor role names
- search_files: declared checks|checks passed|whether the task|quality @ src/forgel — Search prompts describing the quality gate
- search_files: __tests__|quality|completeness|gate @ tests/test_qa_env_command.py — Check QA tests for model gate
- read_file: docs/program/specs/20261222184152_move-the-watchdog-judge-and-selection-ag.md
- run: ['ls', 'docs/program/agent'] — Look for task artifacts from this attempt
- run: ["grep", "-rln", "quality check\\|completeness", "docs/program/agent"] — Find prior task reports mentioning the gates
- run: ['wc', '-l', 'docs/program/agent/20261222184152_move-the-quality-check-and-completeness-.transcript.jsonl'] — Size of this task's transcript
- run: ['tail', '-n', '30', 'docs/program/agent/20261222184152_move-the-quality-check-and-completeness-.transcript.jsonl'] — View last transcript entries of previous attempt
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/release_train.py
- run: ['find', 'docs/program', '-maxdepth', '2', '-type', 'f'] — List program control artifacts
- run: ["grep", "-rn", "completeness", "docs/program", "--include=*.md", "--exclude-dir=specs", "--exclude-dir=agent"] — Find completeness decision in plan notes
- bash: grep -n -i -A 6 -B 2 "quality\|completeness" docs/program/plans/20261222181437_release-auditor-task-reviewer-release-tr.md — Read planner notes for the two gates
- bash: cat docs/program/agent/20261222184152_move-the-quality-check-and-completeness-.md 2>/dev/null | head -100 — Check existing task report
- run: ['grep', '-n', '-i', '-A', '6', '-B', '2', 'quality', 'docs/program/plans/20261222181437_release-auditor-task-reviewer-release-tr.md'] — Read planner notes about the quality check task
- run: ['grep', '-n', '-i', '-A', '6', '-B', '2', 'completeness', 'docs/program/plans/20261222181437_release-auditor-task-reviewer-release-tr.md'] — Read planner notes about the completeness decision
- run: ['cat', 'docs/program/agent/20261222184152_move-the-quality-check-and-completeness-.md'] — Check this task's current report if any
- run: ['grep', '-rn', 'quality_check\\|completeness_decision\\|quality-check\\|completeness-decision', '.', '--exclude-dir=.git', '--exclude-dir=__pycache__'] — Search entire repo for gate scenario names
- run: ["ls", "tests/scenarios"] — List declared e2e scenarios
- run: ["ls", "tests/e2e"] — List e2e test files
- read_file: docs/program/tasks/20261222184152_move-the-quality-check-and-completeness-.json
- run: ['find', 'tests', '-name', '*native*', '-o', '-name', '*planner_gates*'] — Find declared e2e run for planner gates
- run: ['cat', 'docs/program/releases/20261222181351284924_release-auditor-task-reviewer-release-train-prer/coverage.md'] — Read coverage mapping for this task
- read_file: tests/e2e/run_planner_gates_native_e2e.py
- read_file: src/forgel/task_qa.py
- run: ['grep', '-rn', 'verdict\\|judge\\|quality', 'src/forgel/release_train.py'] — Find model-judgement gates inside release train
- run: ['grep', '-rln', 'complete_with_tools', 'src/forgel'] — List modules already on native tools
- run: ['grep', '-n', '^def \\|^    def ', 'src/forgel/release_train.py'] — List release train functions
- run: ["grep", "-n", "^def \\|^    def ", "src/forgel/coding_agent.py"] — List coding agent functions
- run: ["cat", "docs/program/tasks/20261222184152_prove-in-a-real-run-and-an-end-to-end-ch.json"] — Read proof task configuration
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- search_files: def .*(check|decision|verdict|complete|quality) @ src/forgel — List candidate gate functions
- search_files: quality_check|completeness|completion_decision|declared checks @ tests — Search tests for gate names
- read_file: src/forgel/verdict_gate.py
- read_file: src/forgel/verdict_gate.py
- read_file: src/forgel/verdict_gate.py
- run: ['grep', '-n', '-i', 'quality\\|completeness', 'docs/program/specs/20261222184152_move-the-task-reviewer-onto-native-tool-.md', 'docs/program/specs/20261222184152_move-the-release-train-and-prerelease-ro.md', 'docs/program/specs/20261222184152_move-the-release-auditor-onto-native-too.md'] — Check sibling role specs for the two named gates
- run: ['grep', '-rn', 'FORGEL_E2E_SCENARIOS\\|quality_check\\|completeness_decision', 'tests', 'environment.yaml', 'src'] — Find declared e2e set and gate scenario references
- run: ['grep', '-rn', 'quality\\|complete', 'src/forgel/release.py', 'src/forgel/orchestrator.py', 'src/forgel/daemon.py', 'src/forgel/control.py', 'src/forgel/control_flow.py'] — Search orchestration modules for the gates
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- run: ['grep', '-rn', '-i', 'quality\\|completeness\\|model call\\|judg', 'docs/engine-behaviour.md', 'docs/agent-context.md', 'docs/engine-behaviour-audit.md'] — Search behaviour docs for role descriptions
- run: ['grep', '-rn', 'role=', 'src/forgel'] — Find runtime role labels
- run: ['grep', '-rn', 'client', 'src/forgel/task_qa.py', 'src/forgel/task_review.py', 'src/forgel/orchestrator.py'] — Find model client wiring into verification paths
- run: ['grep', '-n', 'complete\\|quality\\|verdict\\|judge', 'src/forgel/task_review.py'] — Search task reviewer for quality or completeness decisions
- run: ['grep', '-rn', 'is complete\\|is_complete\\|release_complete\\|completion\\|complete the\\|completeness', 'src/forgel'] — Search engine for completeness judgement wording
- run: ['grep', '-rn', 'judge_verdict\\|decision_from_text\\|run_decision\\|verdict_gate_declaration', 'src/forgel'] — Find gate helper usages
- run: ['grep', '-rn', '-i', 'quality check\\|completeness decision\\|quality-check', 'docs/program/plans', 'docs/program/requests'] — Find planner explanation of the two named gates
- run: ['grep', '-rn', '-i', 'quality\\|completeness', 'docs/program/requests/20261217183431176447_native-tool-calling-for-all-model-using-agents-with-next-rel.md', 'docs/program/requests/20261217164802051635_native-tool-calling-for-every-model-using-agent.md', 'docs/program/requests/20261216101752095894_native-tool-calling-for-every-model-using-agent.md', 'docs/program/requests/20261215193040339731_support-native-tool-calling-for-every-model-using-agent.md'] — Check owner requests for the named roles
- run: ['grep', '-rn', 'ModelClient', 'src/forgel'] — Find every module that uses a model client
- run: ['grep', '-rn', 'client\\.complete\\|\\.complete(', 'src/forgel/prerelease.py', 'src/forgel/protocol.py', 'src/forgel/selection.py', 'src/forgel/watchdog.py', 'src/forgel/specs.py', 'src/forgel/planner.py', 'src/forgel/product.py', 'src/forgel/task_review.py', 'src/forgel/release_train.py'] — Locate remaining text-path model calls per module
- run: ['grep', '-n', '^def ', 'src/forgel/prerelease.py', 'src/forgel/protocol.py', 'src/forgel/runtime_ops.py', 'src/forgel/selection.py', 'src/forgel/prompts.py'] — List candidate gate functions in remaining modules
- run: ['grep', '-rn', '-i', 'passed\\|passed\\?\\|checks\\? pass', 'src/forgel/release_train.py', 'src/forgel/task_review.py', 'src/forgel/prerelease.py', 'src/forgel/protocol.py'] — Search prompts deciding whether checks passed
- read_file: docs/program/specs/20261222184152_prove-in-a-real-run-and-an-end-to-end-ch.md
- run: ['grep', '-rn', 'quality\\|completeness', 'src/forgel/prompts.py', 'src/forgel/contract.py', 'src/forgel/runtime_model.py', 'src/forgel/state.py', 'src/forgel/control.py', 'src/forgel/control_flow.py'] — Search shared prompt and runtime modules
- run: ['grep', '-rn', '-i', 'quality check\\|completeness decision\\|quality-check\\|completeness-decision', 'docs', 'PLAN.md', 'README.md', 'CHANGELOG.md', '--exclude-dir=program'] — Search product docs for the two named roles
- run: ['grep', '-rn', 'complete_with_tools\\|supports_tools\\|tool_calls', 'src/forgel/task_qa.py', 'src/forgel/orchestrator.py', 'src/forgel/control_flow.py', 'src/forgel/outcome.py', 'src/forgel/verdict_gate.py'] — Check quality and orchestration modules for native tool paths
- run: ['grep', '-rln', 'ModelMessage(', 'src/forgel'] — List every module that constructs model messages
- run: ['grep', '-rn', 'complete(', 'src/forgel/release_train.py'] — List release train model calls
- run: ['grep', '-rn', 'complete(', 'src/forgel/task_review.py', 'src/forgel/task_qa.py', 'src/forgel/prerelease.py'] — List remaining verification model calls
- run: ["grep", "-n", "-i", "role\\|gate\\|verdict\\|quality\\|complete", "docs/program/state.md"] — Inspect program state for role catalogue
- run: ['grep', '-rn', 'quality\\|completeness', 'tests/e2e/run_release_session_e2e.py'] — Check release session e2e for these gate names
- run: ['grep', '-rn', 'complete\\|verdict\\|judge', 'src/forgel/native_tools.py'] — Inspect native tool decision helpers
- search_files: role|gate|verdict|quality|complete @ docs/program/state.md — Inspect program state for role catalogue
- search_files: quality|completeness|complete|check @ src/forgel/release_train.py — Look for quality check or completeness model gates
- read_file: docs/program/specs/20261222184152_move-the-release-train-and-prerelease-ro.md
- search_files: quality|completeness|native tool|tool calling @ CHANGELOG.md — Check changelog for role names
- search_files: quality|completeness|judge|verdict @ PLAN.md — Check product plan for engine roles
- read_file: src/forgel/release_train.py
- search_files: coding_agent|completion_files|Finalizer|finalizer @ src/forgel/release_train.py — Find release train model roles used from coding agent
- search_files: def |class |client @ src/forgel/selection.py — Inspect selection agent role
- search_files: quality|complete|check|verdict|decision @ tests/test_task_qa.py — Check whether QA has a model judgement tested
- run: ['grep', '-n', '^def \\|^    def \\|^class ', 'src/forgel/orchestrator.py'] — List orchestrator functions
- run: ['grep', '-n', '^def \\|^    def \\|^class ', 'src/forgel/control_flow.py', 'src/forgel/control.py', 'src/forgel/outcome.py'] — List control flow functions
- read_file: src/forgel/controller.py
- read_file: src/forgel/controller.py
- run: ['grep', '-rn', 'quality_check\\|completeness\\|quality-check\\|complete_release', 'src/forgel', 'tests', '--exclude-dir=__pycache__'] — Confirm no named gate exists in code or tests
- run: ['grep', '-rn', '"status"\\|"id"', 'docs/program/releases/20261222181351284924_release-auditor-task-reviewer-release-train-prer/release.json'] — Check status of sibling tasks in the release
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/task_review.py
- read_file: docs/program/releases/20261222181351284924_release-auditor-task-reviewer-release-train-prer/release.json
- run: ['ls', 'docs/program/tasks'] — List task records for this release
- run: ['grep', '-rn', '"status"\\|"state"', 'docs/program/tasks/20261222184152_move-the-release-auditor-onto-native-too.json', 'docs/program/tasks/20261222184152_move-the-task-reviewer-onto-native-tool-.json', 'docs/program/tasks/20261222184152_move-the-quality-check-and-completeness-.json', 'docs/program/tasks/20261222184152_move-the-release-train-and-prerelease-ro.json', 'docs/program/tasks/20261222184152_move-the-watchdog-judge-and-selection-ag.json', 'docs/program/tasks/20261222184152_move-the-adoption-repository-init-and-de.json', 'docs/program/tasks/20261222184152_prove-in-a-real-run-and-an-end-to-end-ch.json'] — Check status of sibling tasks in the release
- run: ['grep', '-rn', 'complete_with_tools\\|native', 'tests/test_task_qa.py', 'tests/test_task_review.py', 'tests/test_prerelease.py', 'tests/test_release_train.py'] — See existing native tests for current roles
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/daemon.py
- search_files: complete|quality|check|verdict @ src/forgel/escalation_routing.py — Check escalation routing for model gate
- read_file: docs/program/agent/20261222184152_move-the-adoption-repository-init-and-de.md
- read_file: docs/program/agent/20261222184152_move-the-adoption-repository-init-and-de.review.md
- search_files: native @ CHANGELOG.md — Check release changelog entries for native roles and engine mapping
- search_files: class .*Client|def complete|def complete_with_tools|AUDIT_DECLARATION|def audit_release @ src/forgel/release_train.py — Inspect release train native role status
- read_file: docs/program/agent/20261221232049_move-the-audit-and-review-verdict-gate-o.md
- search_files: quality|completeness|complete|verdict @ docs/program/agent/20261221232049_extend-the-shared-native-tool-calling-la.md — Check prior native foundation task scope
- read_file: docs/program/specs/20261221232049_move-the-audit-and-review-verdict-gate-o.md
- run: ['grep', '-rn', '-i', 'quality check', 'docs/program/agent'] — Find older reports naming the quality check role
- run: ['grep', '-rn', '-i', 'completeness decision', 'docs/program/agent'] — Find older reports naming the completeness decision role
- run: ['grep', '-rn', '-i', 'completeness', 'docs/program/agent'] — Search all older reports for completeness
- search_files: auditor|reviewer|release train|prerelease|quality @ CHANGELOG.md — See which roles the shipped releases already converted
- search_files: def _native_audit_turn|AUDIT_DECLARATION|def _completion|_completion_files @ src/forgel/release_train.py — Confirm existing native pieces in release train
- read_file: docs/program/plans/20261222181437_release-auditor-task-reviewer-release-tr.md
- run: ['grep', '-rn', '-i', 'release.*complete\\|complete.*release\\|is complete\\|whether.*complete\\|completeness', 'src/forgel'] — Find any prompt deciding a release is complete
- run: ['grep', '-rn', '-i', 'checks passed\\|check passed\\|checks that passed\\|passed checks\\|task.*checks', 'src/forgel'] — Find any prompt deciding a task's checks passed
- read_file: src/forgel/verdict_gate.py
- read_file: docs/program/requests/20261217183431176447_native-tool-calling-for-all-model-using-agents-with-next-rel.md
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/prerelease.py
- run: ['grep', '-n', 'SCENARIO\\|_SCENARIO =\\|scenario_selection\\|run_.*(', 'tests/e2e/run_release_session_e2e.py'] — List declared scenarios in release session e2e
- run: ['cat', 'environment.yaml'] — Read the declared end-to-end set
- run: ['grep', '-n', '-i', 'quality check\\|quality-check\\|completeness', 'CHANGELOG.md'] — Check changelog for the two gate names
- run: ['grep', '-rn', '-i', 'quality check\\|completeness decision', 'docs', '--exclude-dir=program'] — Check user docs for gate names
- run: ['grep', '-n', '"e2e"', '-A', '12', 'docs/program/tasks/20261222184152_move-the-release-auditor-onto-native-too.json', 'docs/program/tasks/20261222184152_move-the-task-reviewer-onto-native-tool-.json', 'docs/program/tasks/20261222184152_move-the-release-train-and-prerelease-ro.json', 'docs/program/tasks/20261222184152_move-the-watchdog-judge-and-selection-ag.json', 'docs/program/tasks/20261222184152_move-the-adoption-repository-init-and-de.json', 'docs/program/tasks/20261222184152_prove-in-a-real-run-and-an-end-to-end-ch.json'] — Compare e2e lists across sibling tasks
- run: ['grep', '-rln', 'quality check', 'docs/program/tasks'] — Find earlier tasks mentioning the quality check role
- run: ['grep', '-rln', 'completeness decision', 'docs/program/tasks'] — Find earlier tasks mentioning the completeness decision role
- run: ['grep', '-n', '-B', '2', '-A', '2', 'quality check', 'docs/program/tasks/20261217191009_add-the-next-release-selection-stage-whe.json'] — Inspect earlier task context for quality check role
- run: ['grep', '-n', '-B', '2', '-A', '2', 'quality check', 'docs/program/tasks/20261217191009_add-the-next-release-selection-stage-whe.json'] — Inspect earlier task context for role descriptions
- run: ['grep', '-n', '^def \\|^class ', 'src/forgel/task_review.py'] — List task review functions
- run: ['grep', '-n', '^def \\|^class ', 'src/forgel/task_qa.py', 'src/forgel/prerelease.py', 'src/forgel/protocol.py', 'src/forgel/agent.py'] — List functions in candidate gate modules
- read_file: docs/program/specs/20261222184152_move-the-release-auditor-onto-native-too.md
- read_file: docs/program/specs/20261222184152_move-the-task-reviewer-onto-native-tool-.md
- read_file: src/forgel/protocol.py
- read_file: src/forgel/release_train.py
- run: ['grep', '-rn', 'quality\\|completeness', '.pytest_cache', 'tests/__pycache__'] — Check cached test names for these gates
- run: ['grep', '-rl', 'quality\\|completeness', 'docs/program/agent', '--include=*.md'] — Find earlier agent reports mentioning these gates
- run: ['head', '-60', 'docs/program/agent/20261222184152_move-the-task-reviewer-onto-native-tool-.md'] — Inspect task reviewer attempt report
- run: ['head', '-60', 'docs/program/agent/20261222184152_move-the-release-train-and-prerelease-ro.md'] — Inspect release train attempt report
- run: ['head', '-60', 'docs/program/agent/20261222184152_move-the-release-auditor-onto-native-too.md'] — Inspect release auditor attempt report
- run: ['grep', '-n', '-i', 'quality', 'docs/engine-behaviour.md', 'PLAN.md', 'README.md'] — Find quality check terminology in product docs
- run: ['grep', '-n', '-i', 'complete', 'docs/engine-behaviour.md'] — Find completeness decision terminology in behaviour docs
- read_file: docs/engine-behaviour.md
- run: ["grep", "-n", "^#\\|^##\\|^###", "docs/engine-behaviour.md"] — List behaviour doc sections
- run: ['grep', '-n', '^#\\|^##\\|^###', 'docs/engine-behaviour-audit.md'] — List behaviour audit sections
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: CHANGELOG.md
- read_file: docs/program/specs/20261222184152_prove-in-a-real-run-and-an-end-to-end-ch.md
- read_file: docs/program/specs/20261222184152_move-the-release-train-and-prerelease-ro.md
- run: ['grep', '-n', '-i', 'model\\|client\\|llm', 'src/forgel/orchestrator.py'] — Confirm orchestrator has no model calls
- run: ['grep', '-n', '-i', 'verify\\|quality\\|complet\\|check', 'src/forgel/task_qa.py', 'src/forgel/orchestrator.py'] — Look for verification gates descriptions
- read_file: src/forgel/task_review.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/release_train.py
- read_file: tests/test_e2e.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- read_file: tests/e2e/README.md
- search_files: supports_tools|FORGEL_MODEL_ @ src/forgel/model.py — See how to create a text-only client for the fallback scenario
- read_file: src/forgel/model.py
- read_file: src/forgel/model.py
- read_file: src/forgel/model.py
- run: ['grep', '-n', 'class Environment\\|e2e_scenarios\\|def scenarios\\|scenarios:', 'src/forgel/environment.py'] — Inspect Environment contract fields for scenario declarations
- read_file: src/forgel/environment.py
- run: ['grep', '-rn', 'run_planner_gates_native_e2e\\|release_requirements_gate\\|audit_verdict_gate\\|planner_correction_decision', 'tests', 'src'] — Find tests or code coupled to the planner gates scenario list
- run: ['grep', '-rn', 'REVIEW_VERDICT_GATE_PROMPT\\|AUDIT_VERDICT_GATE_PROMPT', 'tests', 'src/forgel'] — Find existing tests using the gate prompts
- read_file: src/forgel/test_wrapper.py
- read_file: tests/test_release_train.py
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- run: ['grep', '-n', '^class \\|^def ', 'src/forgel/context_window.py'] — Check ContextWindow API for the audit gate fixture
- read_file: src/forgel/context_window.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/task_review.py
- run: ["grep", "-n", "def test_.*verdict_gate\\|def test_.*native_review\\|def test_.*gate" , "tests/test_task_review.py", "tests/test_release_train.py", "tests/test_verdict_gate.py"] — Confirm existing unit coverage of both verdict gate kinds
- read_file: tests/test_verdict_gate.py
- read_file: docs/engine-behaviour-audit.md
- read_file: docs/engine-behaviour.md
- read_file: src/forgel/verdict_gate.py
- run: ['grep', '-n', 'def process_model', 'src/forgel/runtime_model.py'] — Locate process_model for fixture requirements
- read_file: src/forgel/runtime_model.py
- edit_file: tests/e2e/run_planner_gates_native_e2e.py — Import the real gate modules and context window used by the new scenarios
- edit_file: tests/e2e/run_planner_gates_native_e2e.py — Declare the quality check and completeness scenarios
- edit_file: tests/e2e/run_planner_gates_native_e2e.py — Recognize the review verdict gate prompt as its own role
- read_file: tests/e2e/run_planner_gates_native_e2e.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/context_window.py
- edit_file: tests/e2e/run_planner_gates_native_e2e.py — Add the quality check verdict and completeness decision real-engine scenarios
- edit_file: environment.yaml — Register the two new scenarios in the declared end-to-end set
- edit_file: tests/e2e/README.md — Keep the e2e driver list accurate
- edit_file: tests/e2e/README.md — Document the two new named scenarios in the e2e README
- edit_file: tests/test_e2e.py — Add unit coverage for the declared gate scenarios
- read_file: environment.yaml
- edit_file: environment.yaml — Register the two new scenarios in the declared end-to-end set
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=quality_check_verdict,completeness_decision', 'python3', 'tests/e2e/run_planner_gates_native_e2e.py'] — Run the two new declared end-to-end scenarios
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_e2e.NativeGateScenarioTest'] — Run the added unit test for scenario declarations
- run: ['make', 'lint'] — Compile and lint the changed e2e driver and tests
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_e2e.DeclaredE2ETest', 'tests.test_e2e.NativeGateScenarioTest', 'tests.test_verdict_gate'] — Verify the environment contract, new unit test and gate checks
- read_file: tests/e2e/README.md
- read_file: tests/e2e/README.md
- edit_file: environment.yaml — Keep the environment contract comment accurate for the new scenarios
- run: ['grep', '-n', 'lint:', '-A', '4', 'Makefile'] — Check lint target requirements
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=quality_check_verdict,completeness_decision', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_planner_gates_native_e2e.py'] — Run the declared e2e command through the test wrapper as QA will
