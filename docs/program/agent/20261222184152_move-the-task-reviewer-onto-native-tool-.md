# Agent Run: Move the task reviewer onto native tool calling

- Task: `20261222184152_move-the-task-reviewer-onto-native-tool-`
- Status: `failed`
- Repository: `main`
- Steps: 1
- Finished: 2026-12-22T18:42:07+00:00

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
- Estimated input tokens (all calls): 27648
- Provider input/output tokens: 0 / 0
- Provider cache hit/miss tokens: 0 / 0
- Estimated prompt at the end: 27648 tokens
- State: not needed

## Specification (`docs/program/specs/20261222184152_move-the-task-reviewer-onto-native-tool-.md`)

# Task Spec: Move the task reviewer onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the task reviewer onto native tool calling |
| Project | — |
| Task | `20261222184152_move-the-task-reviewer-onto-native-tool-` |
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

The independent task reviewer still obtains its verdict as plain text in the answer. A model that supports native tool calling therefore writes action syntax into its text, and the reviewer has to interpret that text: it can record the wrong verdict, misplace the blocking findings, or ask again for reasons that have nothing to do with the review. The reviewer does not declare its review-stage actions the way the coding agent, the controller and the chat agent already do.

**Outcome:** When native tool calling is available, the task reviewer declares only its review-stage actions as native tools, executes the structured call it receives, and records the verdict and blocking findings from it without reading prose; an answer carrying no structured call is never accepted as a verdict and the model is asked again with no new limit or retry counter. When native tool calling is unavailable, the existing text-answer path still produces the same review outcomes. The native paths of the coding agent, the controller and the chat agent stay in force unchanged. Repository tests cover the declaration, the structured execution, the stage-limited action set, the non-structured-answer handling and the fallback, and fail on regression.

## Product Intent

The owner requires that every model-using role stop depending on the model guessing structured text in its answer: each role declares the actions allowed at its own stage through the native tool-calling capability and executes structured calls, keeping the text path as fallback for models and services without that capability, with no hard limits or retry counters that interrupt the development loop, and with the native paths already delivered for the coding agent, the controller and the chat agent left in force.

## User Experience

Reviews of finished tasks arrive as a clean structured decision instead of a reading of prose: passing a task or sending it back with its blocking findings is unambiguous, and a model that answers with action syntax written into its text or with a fixed text answer does not produce a wrong verdict — it is asked again. Users of a model or service without native tool calling still get the same reviews as before. The other stages see no change: the coding agent, the controller and the chat agent keep working as they do today. The owner sees no interruption of the development loop caused by a new counter or limit.

## Roadmap

—

## Goals

- The task reviewer declares only its review-stage actions natively and executes the structured calls it receives, so its verdict and blocking findings come from the call rather than from the prose of the answer.
- A model or service without native tool calling still reviews tasks through the existing text-answer path with the same outcomes.
- When native tool calling is available, an answer without a structured call is never taken as a verdict and the model is asked again, with no new hard limit or retry counter.
- The existing native paths of the coding agent, the controller and the chat agent are left in force and unchanged.
- Repository tests prove the reviewer's native path, its stage-limited action set, its handling of an answer without a structured call and its fallback, and fail on regression.

## Non-Goals

- Converting any other model-using role (release auditor, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check, completeness decision); each has its own task in this release.
- Introducing a hard limit or retry counter that interrupts the development loop for an answer without a structured call.
- Changing the shared native tool-calling mechanism, its transport, or the native behaviour already delivered for the coding agent, the controller and the chat agent.
- Adding new review outcomes or changing what the reviewer judges or what a review result means to the rest of the process.
- Any change in the client repository or in any client surface.
- The release-level real-model run and end-to-end regression proof across all converted roles, which the release plan places last, after every role is converted.
- Automated tests that read documentation files; documentation correctness is judged by review of the text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Native tool calling must cover every remaining model-using role by analogy with the coding agent, including the task reviewer: each role declares the actions allowed at its stage through the native tool API and executes structured calls, with the text fallback kept; each role needs tests; a real run and an end-to-end check must prove no role falls back to tool markup or fixed JSON when native tools are available and fail on regression; no hard limit or retry counter that interrupts the development loop may be introduced; the existing native paths of the coding agent, controller and chat agent stay in force. | D-104, owner message, requirement 2 |
| — | Every model-using agent uses native tool calling by analogy with the coding agent; the role declares its tools through the provider's native tool-calling capability and executes structured tool calls instead of text markup, and no hard limit or counter of repeated attempts that interrupts the development loop may be introduced. | D-102, owner message |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085, owner message |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123, owner messages on the rule prohibiting documentation tests |

## Functional Requirements

- **FR-1**: When the model or service in use supports native tool calling, the task reviewer declares the actions allowed at the review stage to the model through that native capability, each with the input it needs, so its outcome is chosen as a declared action rather than written into the text of the answer.
- **FR-2**: The reviewer takes the review outcome from the structured call it receives — the chosen action and its arguments — and records the verdict and any findings that block the task from that call, without re-interpreting the prose of the answer.
- **FR-3**: Only actions valid at the review stage are declared; every review outcome the reviewer produces today (a pass, and a return for rework with its blocking findings) remains expressible, and no action belonging to planning, implementation, release, verification gates or any other stage is offered.
- **FR-4**: When the model or service does not support native tool calling, the task reviewer obtains its verdict through the existing text-answer path and produces the same review outcomes it produces today.
- **FR-5**: When native tool calling is available, an answer that carries no structured call — including action syntax written into the text or a fixed text answer — is never accepted as a review verdict; the model is asked again until a structured review action is received.
- **FR-6**: Neither the native review path nor the re-asking for an answer without a structured call introduces a hard limit or retry counter that interrupts the development loop; repeated such answers keep producing further asks instead of stopping the task at a fixed count.
- **FR-7**: The existing native tool-calling paths of the coding agent, the controller and the chat agent remain in force and behave as before.
- **FR-8**: For the same review input, the review outcome — verdict, blocking findings and the recorded review result — is the same whether the reviewer answered through native tool calling or through the text-answer path.
- **FR-9**: The reviewer's native declarations, its stage-limited action set, its structured execution, its handling of an answer without a structured call and its text-answer fallback are covered by repository tests that fail when any of them regresses.

## User Stories

- As the owner I want the independent task reviewer to declare its review actions natively and return a structured decision, so that a passing or rework verdict is not a guess at action syntax or fixed text in the model answer.
- As a maintainer of the engine I want a model or service without native tool calling to keep reviewing tasks through the existing text path, and the coding agent, controller and chat agent to keep their current native paths, so that this change cannot break the rest of the pipeline.

## Acceptance Criteria

- **AC-1**: A review driven by a model or service that supports native tool calling records its verdict from a declared review action, and its findings come from that action's arguments.
- **AC-2**: The actions offered to the task reviewer during a review are limited to review-stage actions, and both a pass and a return for rework with blocking findings are reachable.
- **AC-3**: The recorded review result reflects the structured call and does not depend on parsing the prose of the answer.
- **AC-4**: With native tool calling unavailable, a review still yields pass and return-for-rework outcomes through the text-answer path.
- **AC-5**: With native tool calling available, an answer carrying no structured call produces no review verdict and causes another ask of the model.
- **AC-6**: Repeated answers without a structured call keep producing further asks rather than ending at a fixed count, and no hard limit or retry counter that interrupts the development loop is introduced.
- **AC-7**: The coding agent, the controller and the chat agent keep their existing native tool-calling behaviour, proven by their existing tests passing unchanged.
- **AC-8**: The same review input yields the same verdict, blocking findings and recorded review result through both the native path and the text-answer path.
- **AC-9**: The reviewer's native declarations, stage-only action set, structured execution, handling of an answer without a structured call and text fallback are exercised by repository tests that fail on regression.

## Work Packages

### 1. Reviewer declares and executes review actions natively
- When the model or service in use supports native tool calling, the task reviewer declares the actions allowed at the review stage to the model through that native capability, each with the input it needs, so its outcome is chosen as a declared action rather than written into the text of the answer.
- The reviewer takes the review outcome from the structured call it receives — the chosen action and its arguments — and records the verdict and any findings that block the task from that call, without re-interpreting the prose of the answer.
- Only actions valid at the review stage are declared; every review outcome the reviewer produces today (a pass, and a return for rework with its blocking findings) remains expressible, and no action belonging to planning, implementation, release, verification gates or any other stage is offered.
- A review driven by a model or service that supports native tool calling records its verdict from a declared review action, and its findings come from that action's arguments.
- The actions offered to the task reviewer during a review are limited to review-stage actions, and both a pass and a return for rework with blocking findings are reachable.
- The recorded review result reflects the structured call and does not depend on parsing the prose of the answer.

### 2. Text fallback and native-mode discipline
- When the model or service does not support native tool calling, the task reviewer obtains its verdict through the existing text-answer path and produces the same review outcomes it produces today.
- When native tool calling is available, an answer that carries no structured call — including action syntax written into the text or a fixed text answer — is never accepted as a review verdict; the model is asked again until a structured review action is received.
- Neither the native review path nor the re-asking for an answer without a structured call introduces a hard limit or retry counter that interrupts the development loop; repeated such answers keep producing further asks instead of stopping the task at a fixed count.
- With native tool calling unavailable, a review still yields pass and return-for-rework outcomes through the text-answer path.
- With native tool calling available, an answer carrying no structured call produces no review verdict and causes another ask of the model.
- Repeated answers without a structured call keep producing further asks rather than ending at a fixed count, and no hard limit or retry counter that interrupts the development loop is introduced.

### 3. Preserved behaviour and existing native paths
- The existing native tool-calling paths of the coding agent, the controller and the chat agent remain in force and behave as before.
- For the same review input, the review outcome — verdict, blocking findings and the recorded review result — is the same whether the reviewer answered through native tool calling or through the text-answer path.
- The coding agent, the controller and the chat agent keep their existing native tool-calling behaviour, proven by their existing tests passing unchanged.
- The same review input yields the same verdict, blocking findings and recorded review result through both the native path and the text-answer path.

### 4. Proof of the reviewer path
- The reviewer's native declarations, its stage-limited action set, its structured execution, its handling of an answer without a structured call and its text-answer fallback are covered by repository tests that fail when any of them regresses.
- The reviewer's native declarations, stage-only action set, structured execution, handling of an answer without a structured call and text fallback are exercised by repository tests that fail on regression.

## End-to-end Scope

—

## Scope Boundaries

- The independent task reviewer's interaction with the model: declaring only review-stage actions through native tool calling, executing the returned structured call, and recording the verdict and blocking findings from it.
- The existing text-answer path for the reviewer when native tool calling is unavailable, kept working and producing the same outcomes.
- Handling of an answer that carries no structured call while native tool calling is available: never accepted as a verdict, and the model is asked again without a new limit or counter.
- Repository tests covering the reviewer's native declarations, structured execution, stage-limited action set, non-structured-answer handling and text fallback, failing on regression.
- Preserving the existing native tool-calling behaviour of the coding agent, the controller and the chat agent.
- Converting any other model-using role (release auditor, release train, prerelease, adoption, repository-init and dependency roles, watchdog judge, selection agent, quality check, completeness decision); each has its own task in this release.
- Introducing a hard limit or retry counter that interrupts the development loop for an answer without a structured call.
- Changing the shared native tool-calling mechanism, its transport, or the native behaviour already delivered for the coding agent, the controller and the chat agent.
- Adding new review outcomes or changing what the reviewer judges or what a review result means to the rest of the process.
- Any change in the client repository or in any client surface.
- The release-level real-model run and end-to-end regression proof across all converted roles, which the release plan places last, after every role is converted.
- Automated tests that read documentation files; documentation correctness is judged by review of the text.

## Risks

- If the reviewer still accepts an answer with action syntax in text or a fixed text answer as a verdict when native tool calling was offered, the owner's binding requirement that no role falls back to such answers is violated even though tests may pass; acceptance must cover this case.
- Translating today's review outcomes into declared actions can drop or blur a finding category (for example blocking versus non-blocking findings), which would change what a rework order to the coder contains.
- Changing a model-call path shared with other roles can silently regress the existing native paths of the coding agent, the controller or the chat agent.
- Re-asking without a counter can loop when a model persistently answers without a structured call; the owner's decisions exclude a counter for this case, so only existing model-unavailability handling can end it.
- This work proves the reviewer path with repository tests only; the real-model run and the end-to-end regression proof sit in the final task of the release, so the owner's requirement for that evidence is incomplete until that task lands.
- In-flight work on other engine changes and on other role conversions touches the same runtime and may conflict with this change.

## Open Questions

- None.

## Assumptions

- The shared native tool-calling mechanism and the producer-side roles (controller, chat agent, planner, requirements writer and planner gates) were delivered in earlier releases, so the reviewer declares its actions through the same capability the coding agent already uses instead of a new mechanism.
- The review-stage actions are the review outcomes the reviewer already produces today plus the inspection actions it already uses; this work adds no new review outcome and changes no review rule.
- Whether a model or service supports native tool calling is determined by the same capability signal the coding agent already relies on; when that signal is negative the reviewer uses the existing text-answer path.
- The existing text-answer path means whatever the reviewer uses today to obtain its verdict and findings; its behaviour is preserved, not simplified.
- The reviewer stays independent and its placement in the process is unchanged: this work changes how its decision travels, not who reviews or what is reviewed.
- Following the release plan ordering, the real-model run and the end-to-end check that proves no converted role falls back to action syntax in text or to a fixed text answer are the final task of this release; this work proves the reviewer path with repository tests and does not claim that release-level proof.
- An answer without a structured call while native tool calling is available follows the existing rule that an answer carrying action syntax is asked again; only model unavailability is handled by the existing attempt handling, not by a new counter.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/prompts.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — 2026-12-20 — Initial specification for moving the task reviewer onto native tool calling.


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
