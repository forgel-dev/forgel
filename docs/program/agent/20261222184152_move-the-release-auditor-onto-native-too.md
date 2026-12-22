# Agent Run: Move the release auditor onto native tool calling

- Task: `20261222184152_move-the-release-auditor-onto-native-too`
- Status: `failed`
- Repository: `main`
- Steps: 1
- Finished: 2026-12-22T18:41:56+00:00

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
- Estimated input tokens (all calls): 27574
- Provider input/output tokens: 0 / 0
- Provider cache hit/miss tokens: 0 / 0
- Estimated prompt at the end: 27574 tokens
- State: not needed

## Specification (`docs/program/specs/20261222184152_move-the-release-auditor-onto-native-too.md`)

# Task Spec: Move the release auditor onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the release auditor onto native tool calling |
| Project | — |
| Task | `20261222184152_move-the-release-auditor-onto-native-too` |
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

The engine's release auditor reaches the model through the plain text answer path and expects its verdict, findings and coverage as a fixed structured answer written in free text. When the model tries to use its action capability it emits action markup or malformed text instead of a usable result, so a release audit depends on the model guessing a text shape rather than on declared actions — the same defect the coding agent, the controller and the chat agent no longer have because their actions are declared through the model provider's native structured-call capability and executed as structured calls. This task moves the release auditor onto that path while keeping the plain text answer path as fallback.

**Outcome:** A release audit no longer depends on the model producing a fixed structured answer in free text: the release auditor declares the actions valid at its stage through the model provider's native structured-call capability, executes the structured calls that come back, returns their results into the audit conversation and produces its verdict, findings and coverage from those structured calls. Models and services without structured-call support, and answers supplied from outside the product, still reach the same audit outcome through the plain text path. The existing native behaviour of the coding agent, the controller and the chat agent is untouched, and no hard limit or retry counter that interrupts the development cycle is introduced.

## Product Intent

Every model-using role declares the actions valid at its own stage through the provider's native structured-call capability and executes the structured calls it returns instead of relying on an answer shaped in free text, while keeping the plain text path as a fallback and never interrupting the development loop with retry counters (D-104, D-102, D-085). The release auditor is the remaining audit-side role on that list; its conversion must leave the audit rules and the audit result format intact (D-078) and keep the already converted roles' native behaviour in force.

## User Experience

The owner sees a release audit whose verdict comes from declared, executed actions rather than from guessing a text shape: the auditor declares only the actions its stage allows, runs the returned calls in order with their results returned, and reaches the same pass or fail verdict with the same findings and coverage as before. When the model service cannot call declared actions, or when audit answers come from an external source, the audit still completes with the same result through the plain text path, and a regression in the native behaviour turns the declared release-audit run red.

## Roadmap

—

## Goals

- The release auditor declares its stage-valid actions through the model provider's native structured-call capability.
- The release auditor executes the structured calls it receives and produces its verdict, findings and coverage from them.
- The plain text answer path remains a working fallback for models and services without structured-call support and for answers supplied from outside the product.
- The existing native behaviour of the coding agent, the controller and the chat agent is unchanged and no retry counter is introduced.
- Checks and the declared real release-audit runs prove the behaviour and fail on regression.

## Non-Goals

- Converting the other remaining model-using roles (task reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check, completeness decision)
- Changing the native behaviour of the coding agent, the controller or the chat agent
- Changing the release audit result format, verdict semantics, finding structure or coverage reporting
- Changing the audit rules or the auditor's own diff-splitting and finding-verification behaviour
- Introducing a hard limit or retry counter that interrupts the development cycle
- Changing the release audit verdict gate
- Any change in the client repository

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Native structured-call usage covers every remaining model-using role by analogy with the coding agent, including the release auditor; each role declares only actions valid at its stage, the plain text fallback is kept, each role needs tests, a real run and a check prove no role falls back to action markup or a fixed structured answer in free text when native calls are available and fail on regression, no hard limit or retry counter that interrupts the development loop may be introduced, and the existing native paths of the coding agent, controller and chat agent stay in force. | D-104 (owner message, requirement 2) |
| — | Every model-using agent declares its actions through the provider's native structured-call capability and executes structured calls instead of action markup in free text; no hard limit or counter of repeated attempts that interrupts the development loop may be introduced. | D-102 |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085 |
| — | The audit rules and the audit result format are preserved; the auditor may split an oversized change among separately reviewed parts and re-verifies each concrete finding against the whole change before returning the audit result. | D-078 |
| — | After the auditor gives its verdict, if any unit or end-to-end check exited with a non-zero code while the verdict was a pass, the auditor is called again with that failure named. | D-074 |
| — | Every exercised end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122 |
| — | Automated checks that read documentation text are forbidden; documentation correctness is established by reading the text. | D-123 |

## Functional Requirements

- **FR-1**: When a release audit starts, the release auditor offers the model provider exactly the actions that are valid at the release audit stage — producing the audit verdict with its summary, findings and coverage — and no action belonging to another role's stage, through the provider's native structured-call capability.
- **FR-2**: The release auditor executes the structured calls the model returns, returns each call's result into the audit conversation, and continues until a final audit verdict is produced.
- **FR-3**: A call naming an action that is unknown, disallowed or malformed receives a failed result returned to the model, and the audit continues to its final judgment; no hard limit, retry counter or other interruption of the development cycle is introduced.
- **FR-4**: While native structured calls are available, an answer that carries action syntax in prose or a fixed structured answer written in free text is not accepted as the auditor's verdict: the verdict is taken from the declared structured call, and the auditor asks the model again otherwise.
- **FR-5**: When the model or service does not support structured calls, or when model answers are supplied from outside the product, the release auditor reaches the same audit outcome through the plain text answer path, with the same verdict, summary, findings and coverage as on the native path.
- **FR-6**: The existing native behaviour of the coding agent, the controller and the chat agent is left in force and unaltered.
- **FR-7**: The release auditor's declaration of stage-valid actions, execution of structured calls with their results returned, handling of a failed call, refusal of a free-text imitation while native calls are available, and plain text fallback are covered by checks that fail when any of them regresses.
- **FR-8**: The release audit is exercised through the real engine against a model interface that supports native structured calls, proving that the release auditor declares its stage actions natively and returns its verdict from structured calls rather than from action markup or a fixed structured answer in free text, and the exercise turns red if that behaviour regresses.

## User Stories

- As the owner, I want the release auditor to declare and execute its actions through the model provider's native structured-call capability, so that a release audit no longer fails or loops because the model wrote its verdict as text or markup.
- As the owner, I want the audit outcome to stay the same when the model service cannot call declared actions, so that the engine remains usable with any provider.

## Acceptance Criteria

- **AC-1**: A release audit against a model interface that supports native structured calls offers exactly the actions valid at the release audit stage, and an audit in which a returned call's result is returned to the model reaches its final verdict through structured calls.
- **AC-2**: An unknown, disallowed or malformed auditor call produces a failed result returned to the model while the audit still reaches a final verdict, with nothing in the run showing a repeat counter or hard limit cutting the development cycle.
- **AC-3**: With native structured calls available, an auditor reply carrying action syntax in prose or a fixed structured answer in free text is not taken as the verdict; the auditor asks again, and the verdict comes from a declared structured call.
- **AC-4**: With a model or service that cannot call declared actions, or with answers supplied from outside the product, the same release audit reaches the same verdict, findings and coverage as the native path reaches.
- **AC-5**: The audit result a release audit records keeps its existing meaning — pass or fail verdict, summary, findings with their kinds, severities, suggested actions and any resulting work, and coverage — on both the native and the plain text path.
- **AC-6**: The coding agent, the controller and the chat agent still declare and execute their actions natively exactly as before, with no behaviour change observed in those roles.
- **AC-7**: Checks exist and pass that cover the auditor's declared action set, execution of structured calls with results returned, failure of an unknown or disallowed call, refusal of a free-text imitation while native calls are available, and the plain text fallback, and any of them fails when the corresponding behaviour is broken.
- **AC-8**: The declared real release-audit runs are green with the converted auditor and turn red when the auditor stops declaring its native actions or stops executing structured calls.

## Work Packages

### 1. The auditor declares its stage actions and reaches the verdict from structured execution
- When a release audit starts, the release auditor offers the model provider exactly the actions that are valid at the release audit stage — producing the audit verdict with its summary, findings and coverage — and no action belonging to another role's stage, through the provider's native structured-call capability.
- The release auditor executes the structured calls the model returns, returns each call's result into the audit conversation, and continues until a final audit verdict is produced.
- A call naming an action that is unknown, disallowed or malformed receives a failed result returned to the model, and the audit continues to its final judgment; no hard limit, retry counter or other interruption of the development cycle is introduced.
- A release audit against a model interface that supports native structured calls offers exactly the actions valid at the release audit stage, and an audit in which a returned call's result is returned to the model reaches its final verdict through structured calls.
- An unknown, disallowed or malformed auditor call produces a failed result returned to the model while the audit still reaches a final verdict, with nothing in the run showing a repeat counter or hard limit cutting the development cycle.

### 2. Free-text imitations are refused and the fallback path still reaches the same audit
- While native structured calls are available, an answer that carries action syntax in prose or a fixed structured answer written in free text is not accepted as the auditor's verdict: the verdict is taken from the declared structured call, and the auditor asks the model again otherwise.
- When the model or service does not support structured calls, or when model answers are supplied from outside the product, the release auditor reaches the same audit outcome through the plain text answer path, with the same verdict, summary, findings and coverage as on the native path.
- With native structured calls available, an auditor reply carrying action syntax in prose or a fixed structured answer in free text is not taken as the verdict; the auditor asks again, and the verdict comes from a declared structured call.
- With a model or service that cannot call declared actions, or with answers supplied from outside the product, the same release audit reaches the same verdict, findings and coverage as the native path reaches.

### 3. The audit result and the already converted roles stay as they are
- The existing native behaviour of the coding agent, the controller and the chat agent is left in force and unaltered.
- The audit result a release audit records keeps its existing meaning — pass or fail verdict, summary, findings with their kinds, severities, suggested actions and any resulting work, and coverage — on both the native and the plain text path.
- The coding agent, the controller and the chat agent still declare and execute their actions natively exactly as before, with no behaviour change observed in those roles.

### 4. Regression-failing checks and the real release-audit run prove the conversion
- The release auditor's declaration of stage-valid actions, execution of structured calls with their results returned, handling of a failed call, refusal of a free-text imitation while native calls are available, and plain text fallback are covered by checks that fail when any of them regresses.
- The release audit is exercised through the real engine against a model interface that supports native structured calls, proving that the release auditor declares its stage actions natively and returns its verdict from structured calls rather than from action markup or a fixed structured answer in free text, and the exercise turns red if that behaviour regresses.
- Checks exist and pass that cover the auditor's declared action set, execution of structured calls with results returned, failure of an unknown or disallowed call, refusal of a free-text imitation while native calls are available, and the plain text fallback, and any of them fails when the corresponding behaviour is broken.
- The declared real release-audit runs are green with the converted auditor and turn red when the auditor stops declaring its native actions or stops executing structured calls.

## End-to-end Scope

—

## Scope Boundaries

- Declaring the release auditor's stage-valid actions through the model provider's native structured-call capability
- Executing the structured calls the release auditor receives, returning their results and reaching the final audit verdict from them
- Refusing an action syntax in prose or a fixed structured answer in free text as the auditor's verdict while native calls are available
- Keeping the plain text answer path as fallback for models and services without structured-call support and for answers supplied from outside the product
- Covering the converted release auditor with checks that fail on regression and with the declared real release-audit run
- Leaving the existing native behaviour of the coding agent, the controller and the chat agent in force and unchanged
- Converting the other remaining model-using roles (task reviewer, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check, completeness decision)
- Changing the native behaviour of the coding agent, the controller or the chat agent
- Changing the release audit result format, verdict semantics, finding structure or coverage reporting
- Changing the audit rules or the auditor's own diff-splitting and finding-verification behaviour
- Introducing a hard limit or retry counter that interrupts the development cycle
- Changing the release audit verdict gate
- Any change in the client repository

## Risks

- If the release auditor's stage action set omits an action it uses today during the audit, the audit may lose a capability instead of gaining one.
- Model services differ in how faithfully they issue structured calls; a provider that never issues one can leave the auditor asking again repeatedly, and the owner's decision forbids a counter for that case.
- The auditor shares conversations and expectations with the release audit verdict gate and the real release-audit runs; a change in what the auditor sends or expects can turn those green checks red even when the audit judgment itself is correct.
- Converting only the native path and breaking answers supplied from outside the product would make the offline release-audit runs fail, so the fallback must reach the same verdict.
- The audit's handling of an oversized change, its rules and its result contract are easy to disturb while rewriting the auditor's model conversation; any drift is a defect at review.
- A regression check for this behaviour must not take the form of a check that reads documentation text, which the process forbids.

## Open Questions

- None.

## Assumptions

- The shared foundation for declaring and executing actions, and the roles already converted in the engine, are reused as they stand; the release auditor joins them rather than introducing a separate mechanism.
- The actions valid for the release auditor are the audit action that produces the verdict, summary, findings and coverage plus the context-reading actions the audit stage uses today, including its own re-reading of findings.
- The audit result contract — verdict, summary, findings and coverage — is unchanged; only how the auditor obtains it from the model changes.
- Answers supplied from outside the product are treated like a model without structured-call support and take the plain text path.
- The release auditor is both the first audit and any renewal of the audit after a failed test under a pass verdict, so both uses run over the converted path.
- The auditor's splitting of an oversized change into parts reviewed separately, and its re-verification of concrete findings, stay as they are and are not the release auditor's own declaration.
- The real release audit is exercised through the already declared release-audit surface; this task adds no new user-facing surface.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/prompts.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — initial specification: release auditor moved onto the model provider's native structured-call capability with plain text fallback, existing native behaviour preserved and no retry counter.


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
