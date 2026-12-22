# Agent Run: Prove in a real run and an end-to-end check that no converted role falls back to markup or fixed JSON

- Task: `20261222184152_prove-in-a-real-run-and-an-end-to-end-ch`
- Status: `failed`
- Repository: `main`
- Steps: 1
- Finished: 2026-12-22T18:43:28+00:00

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
- Estimated input tokens (all calls): 28458
- Provider input/output tokens: 0 / 0
- Provider cache hit/miss tokens: 0 / 0
- Estimated prompt at the end: 28458 tokens
- State: not needed

## Specification (`docs/program/specs/20261222184152_prove-in-a-real-run-and-an-end-to-end-ch.md`)

# Task Spec: Prove in a real run and an end-to-end check that no converted role falls back to markup or fixed JSON

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove in a real run and an end-to-end check that no converted role falls back to markup or fixed JSON |
| Project | — |
| Task | `20261222184152_prove-in-a-real-run-and-an-end-to-end-ch` |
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

The remaining model-using roles — release auditor, task reviewer, release train, prerelease, adoption, repository-initialisation and dependency roles, watchdog judge, selection agent, quality check and completeness decision — were given native tool calling in earlier work, but nothing proves they actually use it. With native tools offered a role can still answer with tool markup in prose or with a fixed JSON action, and no declared check turns red for that, so the guarantee that holds for the coding agent and the chat agent can silently regress.

**Outcome:** A real run against the live model service and a declared end-to-end scenario both drive every one of those eleven converted roles through the real engine with native tools offered. In each role the stage-valid actions are declared, returned structured calls are executed with their results fed back, and no markup or fixed-JSON answer is accepted as the role's result. The end-to-end scenario is deterministic, resets its state, runs offline, and turns red when a role stops declaring native tools or accepts markup or fixed JSON; the real run's observations are recorded as evidence. The textual fallback still reaches every role's result without native tools, no hard limit or retry counter is introduced, the existing native paths of the coding agent, controlling agent and chat agent stay in force, and the selection agent keeps the ranking the owner recorded.

## Product Intent

The owner requires every remaining model-using role to work the way the coding agent already does: its stage actions are declared to the model through native tool calling and the returned calls are executed, with the textual path kept only as a fallback. Trust in that cannot rest on unit-level assertions alone — the owner asked for a real run and an end-to-end check proving that no role falls back to tool markup or fixed JSON when native tools are available, and failing on a regression.

## User Experience

The owner sees evidence that the whole studio machinery — auditing, reviewing, releasing, onboarding, dependency handling, watchdog judging, next-release selection, quality checking and completeness decisions — speaks to the model the way the coding agent does. When the live model service is available none of these roles degrades into printed tool markup or a fixed JSON sentence the runtime must guess at, and a regression is caught by a real end-to-end check instead of surfacing later as a stalled release.

## Roadmap

—

## Goals

- Prove with a real run against the live model service that every converted role uses native structured calls and never needs markup or fixed JSON.
- Prove with a declared, deterministic, state-reset end-to-end scenario that no converted role falls back to markup or fixed JSON when native tools are offered.
- Make that end-to-end check fail when a role loses its native declaration or accepts markup or fixed JSON.
- Show that the textual fallback still reaches each role's result without native tools, that no hard limit or retry counter was added, and that the existing native paths and the recorded selection ranking stay in force.

## Non-Goals

- Re-converting these roles or redesigning their stage action sets; the native declarations and structured execution already delivered stay as they are.
- Converting any further agent or adding a new model-using role.
- Introducing a hard limit, retry counter or timeout that interrupts the development loop for answers lacking a structured call.
- Removing or weakening the textual fallback for models or services without native tool support.
- Changing the decisions these roles reach or the audit, review, release and selection rules they apply.
- Changing the planner-facing gate scenarios already declared.
- Touching the client or any client-facing behaviour.
- Adding any automated check that reads a documentation file.
- Declaring or running the full program end-to-end set from inside this task.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Native tool calling must cover every remaining model-using role by analogy with the coding agent: release auditor, task reviewer, release train, prerelease, adoption, repository-initialisation, dependency roles, watchdog judge, selection agent, quality check and completeness decision declare the actions allowed at their stage through native tool calling and execute structured calls, with JSON/text fallback kept; a real run and an end-to-end check must prove no role falls back to tool markup or fixed JSON when native tools are available and fail on regression. | User decision log, D-104 |
| — | Every model-using agent uses native tool calling, and no hard limit or counter of repeated attempts that interrupts the development loop may be introduced. | User decision log, D-102 and D-100 |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | User decision log, D-085 |
| — | End-to-end rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal. | User decision log, D-122 |
| — | Any test at any stage runs only through one internal test-progress wrapper that reports structured real-time progress; a single wrapper invokes any tests at any stage. | User decision log, D-129 and D-131 |
| — | Selection-agent ranking uses only what releases and roadmap entries already record: a criterion that cannot be judged from that recorded information does not decide and the next criterion in the order applies; if none applies, the existing queue order decides. | Recorded planner question q-f651bc460810 and the owner's recorded answer 'Only what is already recorded (fall back when unrecorded)' in the plan notes |

## Functional Requirements

- **FR-1**: With native tool calling available, each converted role — release auditor, task reviewer, release train, prerelease, adoption, repository-initialisation and dependency roles, watchdog judge, selection agent, quality check and completeness decision — declares only the actions valid at its stage and produces its result from structured calls executed in order with their results fed back.
- **FR-2**: A reply that expresses an action as tool markup inside prose or as a fixed JSON action sentence is never accepted as a converted role's result while native calls are available; the role asks again until a structured call arrives.
- **FR-3**: A structured call naming an unknown action or an action outside the role's stage-allowed set is answered with a failed result, and the role still reaches its result instead of stopping.
- **FR-4**: The native paths already in force for the coding agent, the controlling agent and the chat agent remain unchanged and keep their existing behaviour.
- **FR-5**: A real run against the live model service drives each of the eleven converted roles with native tools offered; each role reaches its result from structured calls and no markup or fixed-JSON answer is observed; the observations are recorded as evidence.
- **FR-6**: The recorded evidence states, per role, which structured call was observed and that no markup or fixed-JSON answer appeared, and never reports a run that did not take place.
- **FR-7**: Where the model or model service offers no native tool support, each converted role still reaches its result through the textual path, so no role depends on native tools being present.
- **FR-8**: No hard limit or retry counter that interrupts the development loop is introduced; asking again for a structured answer repeats until one arrives and never by itself ends the work.
- **FR-9**: With several candidates the selection agent ranks only by the information releases and roadmap entries already record — a candidate with no recorded dependency first, then direct continuation of preceding work, then importance of the affected functionality — and a criterion that cannot be judged from that recorded information does not decide, so the next criterion applies; when no criterion applies, the existing queue order decides.
- **FR-10**: A declared end-to-end scenario drives all eleven converted roles through the real engine with native tools offered, using a deterministic stand-in only for the external model service, and fails when any role answers with tool markup or text-encoded JSON instead of structured calls.
- **FR-11**: The end-to-end scenario is deterministic and independent of execution order: state is fully reset between scenarios or related groups with a reset cost proportionate to the goal, and repeating the selection in another order yields the same outcome.
- **FR-12**: The scenario belongs to the declared end-to-end set of the product and reports its progress while the run is in flight rather than only after it completes.
- **FR-13**: A regression that removes a converted role's native declaration or makes it accept markup or fixed JSON as its result turns the end-to-end check red, even when the textual path would still reach the same result.

## User Stories

- As the owner I want a real run and an end-to-end check to prove that no converted role answers with tool markup or fixed JSON when native tools are available, so that I can trust the whole studio machinery the way I trust the coding agent.
- As the entity that owns the product I want a regression that removes a role's native declaration to turn the end-to-end check red, so that the fault surfaces in the check instead of as a stalled release.
- As the entity that owns a project I want a model or service without native tool support to still reach the role's result through the textual path, so that fallback safety is not lost.

## Acceptance Criteria

- **AC-1**: Each of the eleven converted roles declares only its stage actions through native tool calling and reaches its result from executed structured calls.
- **AC-2**: A prose tool-markup reply or a fixed JSON action reply is not accepted as any converted role's result while native calls are available, and the role asks again.
- **AC-3**: A returned call outside the role's stage-allowed set receives a failed result and the role still reaches its result.
- **AC-4**: The coding agent, the controlling agent and the chat agent keep their existing native behaviour and their existing checks pass unchanged.
- **AC-5**: A recorded real run against the live model service drove each of the eleven roles with native tools offered and each produced structured calls; the record is accepted by review of its text.
- **AC-6**: The recorded evidence names, per role, the structured call observed and that no markup or fixed-JSON answer appeared, and claims no run that did not happen, accepted by review of the record text.
- **AC-7**: With native tools unavailable, every converted role still reaches its result through the textual path.
- **AC-8**: Asking again for a structured answer never ends the work and no counter or limit interrupts it.
- **AC-9**: With several candidates the selection agent's recorded choice is the one its recorded dependency, continuation or importance information decides; a criterion not decidable from recorded information is passed over; when none decides, the existing queue order stands.
- **AC-10**: The declared end-to-end scenario drives all eleven roles and fails when any of them answers with tool markup or text-encoded JSON instead of structured calls.
- **AC-11**: Two runs of the scenario in different orders give the same outcome, each starting from fresh state.
- **AC-12**: The scenario is part of the declared end-to-end set and its progress is observed while the run is in flight.
- **AC-13**: A regression that removes a converted role's native declaration or makes it accept markup or fixed JSON as its result turns the end-to-end check red.

## Work Packages

### 1. Converted roles declare only their stage actions and execute structured calls
- With native tool calling available, each converted role — release auditor, task reviewer, release train, prerelease, adoption, repository-initialisation and dependency roles, watchdog judge, selection agent, quality check and completeness decision — declares only the actions valid at its stage and produces its result from structured calls executed in order with their results fed back.
- A reply that expresses an action as tool markup inside prose or as a fixed JSON action sentence is never accepted as a converted role's result while native calls are available; the role asks again until a structured call arrives.
- A structured call naming an unknown action or an action outside the role's stage-allowed set is answered with a failed result, and the role still reaches its result instead of stopping.
- The native paths already in force for the coding agent, the controlling agent and the chat agent remain unchanged and keep their existing behaviour.
- Each of the eleven converted roles declares only its stage actions through native tool calling and reaches its result from executed structured calls.
- A prose tool-markup reply or a fixed JSON action reply is not accepted as any converted role's result while native calls are available, and the role asks again.
- A returned call outside the role's stage-allowed set receives a failed result and the role still reaches its result.
- The coding agent, the controlling agent and the chat agent keep their existing native behaviour and their existing checks pass unchanged.

### 2. Real run against the live model service recorded as evidence
- A real run against the live model service drives each of the eleven converted roles with native tools offered; each role reaches its result from structured calls and no markup or fixed-JSON answer is observed; the observations are recorded as evidence.
- The recorded evidence states, per role, which structured call was observed and that no markup or fixed-JSON answer appeared, and never reports a run that did not take place.
- A recorded real run against the live model service drove each of the eleven roles with native tools offered and each produced structured calls; the record is accepted by review of its text.
- The recorded evidence names, per role, the structured call observed and that no markup or fixed-JSON answer appeared, and claims no run that did not happen, accepted by review of the record text.

### 3. Textual fallback, uninterrupted re-asking and the recorded selection ranking
- Where the model or model service offers no native tool support, each converted role still reaches its result through the textual path, so no role depends on native tools being present.
- No hard limit or retry counter that interrupts the development loop is introduced; asking again for a structured answer repeats until one arrives and never by itself ends the work.
- With several candidates the selection agent ranks only by the information releases and roadmap entries already record — a candidate with no recorded dependency first, then direct continuation of preceding work, then importance of the affected functionality — and a criterion that cannot be judged from that recorded information does not decide, so the next criterion applies; when no criterion applies, the existing queue order decides.
- With native tools unavailable, every converted role still reaches its result through the textual path.
- Asking again for a structured answer never ends the work and no counter or limit interrupts it.
- With several candidates the selection agent's recorded choice is the one its recorded dependency, continuation or importance information decides; a criterion not decidable from recorded information is passed over; when none decides, the existing queue order stands.

### 4. Declared end-to-end check over the converted roles and its regression guard
- A declared end-to-end scenario drives all eleven converted roles through the real engine with native tools offered, using a deterministic stand-in only for the external model service, and fails when any role answers with tool markup or text-encoded JSON instead of structured calls.
- The end-to-end scenario is deterministic and independent of execution order: state is fully reset between scenarios or related groups with a reset cost proportionate to the goal, and repeating the selection in another order yields the same outcome.
- The scenario belongs to the declared end-to-end set of the product and reports its progress while the run is in flight rather than only after it completes.
- A regression that removes a converted role's native declaration or makes it accept markup or fixed JSON as its result turns the end-to-end check red, even when the textual path would still reach the same result.
- The declared end-to-end scenario drives all eleven roles and fails when any of them answers with tool markup or text-encoded JSON instead of structured calls.
- Two runs of the scenario in different orders give the same outcome, each starting from fresh state.
- The scenario is part of the declared end-to-end set and its progress is observed while the run is in flight.
- A regression that removes a converted role's native declaration or makes it accept markup or fixed JSON as its result turns the end-to-end check red.

## End-to-end Scope

—

## Scope Boundaries

- Proving, in a real run against the live model service, that each of the eleven converted roles produces structured calls when native tools are offered and that no markup or fixed-JSON answer is used.
- Adding a declared, deterministic, state-reset end-to-end scenario that drives all eleven converted roles through the real engine with the external model service as the only stand-in, and fails when any role answers with tool markup or text-encoded JSON instead of structured calls.
- Showing that a structured call naming an action outside a role's stage-allowed set gets a failed result while the role still reaches its result.
- Showing that the textual path still reaches each role's result when native tools are unavailable.
- Showing that asking again for a structured answer never stops the work and that no hard limit or retry counter exists.
- Showing that, with several candidates, the selection agent decides by the recorded criteria using only what releases and roadmap entries already record, and otherwise by the existing queue order.
- Recording the real-run observations as evidence, and keeping the existing native paths of the coding agent, controlling agent and chat agent untouched.
- Re-converting these roles or redesigning their stage action sets; the native declarations and structured execution already delivered stay as they are.
- Converting any further agent or adding a new model-using role.
- Introducing a hard limit, retry counter or timeout that interrupts the development loop for answers lacking a structured call.
- Removing or weakening the textual fallback for models or services without native tool support.
- Changing the decisions these roles reach or the audit, review, release and selection rules they apply.
- Changing the planner-facing gate scenarios already declared.
- Touching the client or any client-facing behaviour.
- Adding any automated check that reads a documentation file.
- Declaring or running the full program end-to-end set from inside this task.

## Risks

- The live model service may be unreachable or refused in the sandbox; the real-run evidence then cannot be produced and the task is blocked rather than able to pass on a stand-in.
- A live run spends tokens and its duration is not bounded by the offline check, so it may be slow or cost-limited.
- A deterministic stand-in may end up proving only the harness unless it speaks the real structured-call protocol and the scenario asserts declaration and execution, not just the final text.
- Exercising eleven roles across planning, execution, verification, release and onboarding stages requires substantial fixtures, and a heavy state reset would violate the proportionate-reset rule.
- A check that inspects only final judgments would let a markup or fixed-JSON fallback pass silently, so the acceptance must observe the structured-call path.
- Adding a scenario to the declared native-tools check changes the declared end-to-end set; if the scenario is not carried into that set, it could be skipped at release level and the regression guard would be absent.
- Shared fixtures of existing end-to-end scenarios could break while the new one is added and turn previously green checks red.
- The prohibition on limits that interrupt the development loop must be respected while the scenario still terminates, since re-asking on a missing structured call has no counter by design.

## Open Questions

- None.

## Assumptions

- The eleven converted roles, their native declarations and their structured execution were delivered by earlier work; this task verifies them and adds the proving scenario and the recorded real run.
- The product already declares an end-to-end check for native tool calling that covers the planner-facing gates; this task adds one new scenario for the converted roles to that same declared check, and the new scenario joins the declared end-to-end set as part of this change.
- The end-to-end scenario uses a deterministic stand-in for the external model service that speaks the same structured-call protocol as the live service, and asserts the structured-call path rather than only the final judgment text.
- The real run is performed against the configured live model service; if it cannot be reached, that is a blocker for the task and not a reason to substitute the stand-in.
- The ranking answer recorded for the selection agent — only already recorded information decides, an undecidable criterion does not decide, the existing queue order last — is followed as recorded.
- The selection agent is treated as one of the converted roles and its ordering behaviour is asserted in the same end-to-end run.
- Tests already report structured progress through the single progress mechanism, so the scenario's progress is visible while it runs without additional work.

## Related Documents

- docs/program/decisions.md
- docs/prompts.md
- docs/daemon-api.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification
- 1.0.1 — end-to-end declaration narrowed to the new converted_roles_native_tools scenario; the three planner-gate scenarios this task does not affect removed
- 1.0.2 — requirements and acceptance grouped into work packages of at most four acceptance criteria; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions
- 1.0.3 — work packages given explicit titles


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
