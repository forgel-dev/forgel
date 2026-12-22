# Agent Run: Move the release train and prerelease roles onto native tool calling

- Task: `20261222184152_move-the-release-train-and-prerelease-ro`
- Status: `failed`
- Repository: `main`
- Steps: 1
- Finished: 2026-12-22T18:42:42+00:00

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
- Estimated input tokens (all calls): 28295
- Provider input/output tokens: 0 / 0
- Provider cache hit/miss tokens: 0 / 0
- Estimated prompt at the end: 28295 tokens
- State: not needed

## Specification (`docs/program/specs/20261222184152_move-the-release-train-and-prerelease-ro.md`)

# Task Spec: Move the release train and prerelease roles onto native tool calling

## Document Information

| Field | Value |
|-------|-------|
| Feature | Move the release train and prerelease roles onto native tool calling |
| Project | — |
| Task | `20261222184152_move-the-release-train-and-prerelease-ro` |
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

The release train and prerelease roles still depend on free-text model responses. When a model supports native structured action declaration, these roles can return action markup or malformed text instead of structured selections, so release preparation and version handling are not reliable on the native path. Both roles must declare their stage-valid actions through that facility and execute structured selections, while keeping the existing text-based path as fallback only for models that lack the facility. A native-capable model that returns no structured action selection must not be served through the text path; it must be asked again under the existing continuation rules.

**Outcome:** The release train and prerelease roles declare every model-backed action valid at their stages through native structured action declaration and execute the returned structured selections. The existing text-based path still reaches the same outcomes when native structured action declaration is unavailable. A native-capable model that returns no structured action selection produces no stage action from that answer and is asked again under the existing continuation rules. Existing stage authority, version and publication behaviour, existing native behaviour, and the prohibition on interrupting counters remain in force. Both roles and both paths are covered by observable verification, including protection against relying on action markup or fixed text-encoded responses when native structured actions are available.

## Product Intent

Every model-using role should use the same native structured action facility as the coding agent, so release-stage roles that prepare and judge releases do not depend on the model guessing a text-encoded structure. The release train and prerelease roles keep their existing responsibilities and fallback behaviour for models without the facility while gaining the same structured execution path.

## User Experience

The owner and release operator see release preparation and version handling continue with the same outcomes as before. With a model that supports native structured action declaration, the release train and prerelease roles act through structured selections instead of action markup or fixed text-encoded responses. With a model that lacks that facility, the same release actions still complete through the existing text-based path. When a native-capable model returns no structured selection, the role asks the model again under the existing continuation rules rather than acting on free text, and no new interruption or counter is introduced. No new user-visible step, authority or interruption is introduced.

## Roadmap

—

## Goals

- Put the release train role on native structured action declaration for every model-backed action valid at its release stage, with the existing text-based path preserved for models without the facility.
- Put the prerelease role on native structured action declaration for every model-backed action valid at its stage, with the existing text-based path preserved for models without the facility.
- Keep each role restricted to its own stage-valid action set and keep release-stage behaviour, outcomes and state equivalent between the native path and the text-based path used only by a model without the native facility.
- Ensure a native-capable model returning no structured selection is asked again under existing continuation rules rather than served through text.
- Prove the conversion for both roles and both paths, including protection against falling back to action markup or fixed text-encoded responses when native structured actions are available.
- Preserve existing native behaviour and introduce no counter or limit that interrupts the development or release cycle.

## Non-Goals

- Converting the release auditor, task reviewer, adoption, repository-initialisation, dependency, watchdog-judge, selection-agent, quality-check or completeness-decision roles.
- Adding, removing or changing release-stage or prerelease-stage authority, action set or decision policy.
- Changing version calculation, release publication policy or release audit policy.
- Introducing a hard limit or retry counter that interrupts the development or release cycle.
- Changing the existing native behaviour of the coding agent, controller or chat agent, or reopening previously converted roles.
- Redesigning the shared native structured action facility beyond what these two roles require.
- Serving a native-capable model through the existing text-based path when it returns no structured action selection.
- Changing the client or any user-facing client behaviour.
- Delivering the program-wide real-model run and end-to-end regression proof over all remaining roles; that proof belongs to the later proof task once every role is converted.
- Adding any check that reads a documentation file.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Native structured action declaration must cover every remaining model-using role by analogy with the coding agent, including release train and prerelease; each role declares only the actions allowed at its stage, executes structured selections, keeps text-based fallback, has tests, and no hard limit or retry counter interrupting the development loop may be introduced; existing native behaviour of the coding agent, controller and chat agent stays in force. | User decision log, D-104 |
| — | Every model-using agent uses the native structured action facility instead of relying on text markup, with structured execution and no hard limit or counter of repeated attempts that interrupts the development loop. | User decision log, D-102 |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | User decision log, D-085 |
| — | Every model-using agent gets native structured action declaration by analogy with the coding agent, declaring its actions through the model's native facility and executing structured selections. | User decision log, D-100 |

## Functional Requirements

- **FR-1**: When a model supports native structured action declaration, the release train role declares every model-backed action valid at its release stage through that facility and declares only those actions.
- **FR-2**: The release train role executes a structured action selection returned through the native facility directly and produces the same release-stage result and state as the existing text-based path, without relying on action markup or fixed text-encoded responses embedded in text. When a native-capable model returns no structured action selection, the role takes no release-stage action from that answer and asks the model again under the existing continuation rules, with no hard limit or retry counter introduced.
- **FR-3**: When the model lacks the native facility, the existing text-based path completes the same release-stage action and reaches the same result without losing capabilities.
- **FR-4**: For the same inputs, the native path and the text-based path used by a model without the native facility produce equivalent release-stage outcomes and state; the change adds no new stage action, no new authority and no change to version or publication behaviour.
- **FR-5**: When a model supports native structured action declaration, the prerelease role declares every model-backed action valid at its stage through that facility and declares only those actions.
- **FR-6**: The prerelease role executes a structured action selection returned through the native facility directly and produces the same prerelease-stage result and state as the existing text-based path, without relying on action markup or fixed text-encoded responses embedded in text. When a native-capable model returns no structured action selection, the role takes no prerelease-stage action from that answer and asks the model again under the existing continuation rules, with no hard limit or retry counter introduced.
- **FR-7**: When the model lacks the native facility, the existing text-based path completes the same prerelease-stage action and reaches the same result without losing capabilities.
- **FR-8**: For the same inputs, the native path and the text-based path used by a model without the native facility produce equivalent prerelease outcomes and state; the change adds no new stage action, no new authority and no change to release-stage behaviour.
- **FR-9**: Neither role declares an action outside its stage; a stage-invalid or unrecognised action selection performs no stage effect and follows existing failure handling and continuation rules.
- **FR-10**: No hard limit or retry counter is introduced that interrupts the development or release cycle for native responses, missing structured selections or unrecognised action selections.
- **FR-11**: Existing native behaviour of the coding agent, controller, chat agent and previously converted roles remains in force and unchanged.
- **FR-12**: Every declared action of both roles is exercised on the native path and on the text-based path for a model without the native facility; a native-capable model that returns no structured selection is asked again and is never served by action markup or fixed text-encoded responses.

## User Stories

- As the release operator, I want the release train and prerelease roles to use native structured action declaration so release preparation and version handling do not depend on text-encoded responses or action markup.
- As a maintainer, I want the existing text-based path preserved for models without the native facility so release preparation and prerelease actions still complete.
- As a reviewer, I want verification to fail when a native-capable model is served by action markup or fixed text-encoded responses, or when a native-capable model returning no structured selection is served through the text path, so the native path cannot silently regress.

## Acceptance Criteria

- **AC-1**: With a model that supports native structured action declaration, a release-train action is performed from the structured action selection without relying on action markup or fixed text-encoded responses; when that model returns no structured action selection, no release-train action is performed from that answer and the model is asked again under the existing continuation rules.
- **AC-2**: The release train declares only actions valid at its release stage, and a stage-invalid action is not executed.
- **AC-3**: With a model that lacks the native facility, the same release-train action completes through the existing text-based path with the same result.
- **AC-4**: For identical inputs, the native path and the text-based path used by a model without the native facility produce equivalent release-train outcomes and state without new steps or authority.
- **AC-5**: With a model that supports native structured action declaration, a prerelease action is performed from the structured action selection without relying on action markup or fixed text-encoded responses; when that model returns no structured action selection, no prerelease action is performed from that answer and the model is asked again under the existing continuation rules.
- **AC-6**: The prerelease role declares only actions valid at its stage, and a stage-invalid action is not executed.
- **AC-7**: With a model that lacks the native facility, the same prerelease action completes through the existing text-based path with the same result.
- **AC-8**: For identical inputs, the native path and the text-based path used by a model without the native facility produce equivalent prerelease outcomes and state without new steps or authority.
- **AC-9**: For both roles, a stage-invalid or unrecognised action selection performs no stage effect and follows existing failure handling and continuation rules.
- **AC-10**: No hard limit or retry counter interrupts the development or release cycle; a missing structured selection is asked again and an unrecognised action selection follows existing failure handling and continuation rules.
- **AC-11**: Existing native behaviour of the coding agent, controller, chat agent and previously converted roles is unchanged.
- **AC-12**: Every declared action of both roles is exercised on the native path and on the text-based path for a model without the native facility; a native-capable model is never served by relying on action markup or fixed text-encoded responses, and a native-capable model returning no structured selection is asked again.

## Work Packages

### 1. Release train role
- When a model supports native structured action declaration, the release train role declares every model-backed action valid at its release stage through that facility and declares only those actions.
- The release train role executes a structured action selection returned through the native facility directly and produces the same release-stage result and state as the existing text-based path, without relying on action markup or fixed text-encoded responses embedded in text. When a native-capable model returns no structured action selection, the role takes no release-stage action from that answer and asks the model again under the existing continuation rules, with no hard limit or retry counter introduced.
- When the model lacks the native facility, the existing text-based path completes the same release-stage action and reaches the same result without losing capabilities.
- For the same inputs, the native path and the text-based path used by a model without the native facility produce equivalent release-stage outcomes and state; the change adds no new stage action, no new authority and no change to version or publication behaviour.
- With a model that supports native structured action declaration, a release-train action is performed from the structured action selection without relying on action markup or fixed text-encoded responses; when that model returns no structured action selection, no release-train action is performed from that answer and the model is asked again under the existing continuation rules.
- The release train declares only actions valid at its release stage, and a stage-invalid action is not executed.
- With a model that lacks the native facility, the same release-train action completes through the existing text-based path with the same result.
- For identical inputs, the native path and the text-based path used by a model without the native facility produce equivalent release-train outcomes and state without new steps or authority.

### 2. Prerelease role
- When a model supports native structured action declaration, the prerelease role declares every model-backed action valid at its stage through that facility and declares only those actions.
- The prerelease role executes a structured action selection returned through the native facility directly and produces the same prerelease-stage result and state as the existing text-based path, without relying on action markup or fixed text-encoded responses embedded in text. When a native-capable model returns no structured action selection, the role takes no prerelease-stage action from that answer and asks the model again under the existing continuation rules, with no hard limit or retry counter introduced.
- When the model lacks the native facility, the existing text-based path completes the same prerelease-stage action and reaches the same result without losing capabilities.
- For the same inputs, the native path and the text-based path used by a model without the native facility produce equivalent prerelease outcomes and state; the change adds no new stage action, no new authority and no change to release-stage behaviour.
- With a model that supports native structured action declaration, a prerelease action is performed from the structured action selection without relying on action markup or fixed text-encoded responses; when that model returns no structured action selection, no prerelease action is performed from that answer and the model is asked again under the existing continuation rules.
- The prerelease role declares only actions valid at its stage, and a stage-invalid action is not executed.
- With a model that lacks the native facility, the same prerelease action completes through the existing text-based path with the same result.
- For identical inputs, the native path and the text-based path used by a model without the native facility produce equivalent prerelease outcomes and state without new steps or authority.

### 3. Cross-role safeguards
- Neither role declares an action outside its stage; a stage-invalid or unrecognised action selection performs no stage effect and follows existing failure handling and continuation rules.
- No hard limit or retry counter is introduced that interrupts the development or release cycle for native responses, missing structured selections or unrecognised action selections.
- Existing native behaviour of the coding agent, controller, chat agent and previously converted roles remains in force and unchanged.
- Every declared action of both roles is exercised on the native path and on the text-based path for a model without the native facility; a native-capable model that returns no structured selection is asked again and is never served by action markup or fixed text-encoded responses.
- For both roles, a stage-invalid or unrecognised action selection performs no stage effect and follows existing failure handling and continuation rules.
- No hard limit or retry counter interrupts the development or release cycle; a missing structured selection is asked again and an unrecognised action selection follows existing failure handling and continuation rules.
- Existing native behaviour of the coding agent, controller, chat agent and previously converted roles is unchanged.
- Every declared action of both roles is exercised on the native path and on the text-based path for a model without the native facility; a native-capable model is never served by relying on action markup or fixed text-encoded responses, and a native-capable model returning no structured selection is asked again.

## End-to-end Scope

—

## Scope Boundaries

- Model-backed actions of the release train role at its release stage.
- Model-backed actions of the prerelease role at its prerelease stage.
- Native declaration of each role's own stage-valid action set and execution of structured action selections.
- Preservation of the existing text-based path for models that lack native structured action declaration.
- Asking a native-capable model again under existing continuation rules when it returns no structured action selection.
- Preservation of existing release-stage authority, version handling and publication behaviour.
- Coverage of every declared action of both roles on the native path and on the text-based path used by a model without the native facility.
- Protection against relying on action markup or fixed text-encoded responses when native structured actions are available.
- Converting the release auditor, task reviewer, adoption, repository-initialisation, dependency, watchdog-judge, selection-agent, quality-check or completeness-decision roles.
- Adding, removing or changing release-stage or prerelease-stage authority, action set or decision policy.
- Changing version calculation, release publication policy or release audit policy.
- Introducing a hard limit or retry counter that interrupts the development or release cycle.
- Changing the existing native behaviour of the coding agent, controller or chat agent, or reopening previously converted roles.
- Redesigning the shared native structured action facility beyond what these two roles require.
- Serving a native-capable model through the existing text-based path when it returns no structured action selection.
- Changing the client or any user-facing client behaviour.
- Delivering the program-wide real-model run and end-to-end regression proof over all remaining roles; that proof belongs to the later proof task once every role is converted.
- Adding any check that reads a documentation file.

## Risks

- The declared action set of a role may drift from the actions actually valid at its stage, either exposing an invalid action or omitting a required one.
- Verification may exercise only the text-based path or only a scripted structured response, leaving the native path effectively unproven.
- A regression could silently route a native-capable model back to relying on action markup or fixed text-encoded responses while verification still passes.
- A native-capable model returning no structured selection could be mistakenly served through the text-based path, reintroducing the contradiction this correction removes.
- Converting these roles could unintentionally change release version selection, prerelease decisions or publication behaviour.
- A missing structured selection could be handled by a new repeated-attempt limit, violating the prohibition on interrupting counters.
- Changes to the shared facility made for these roles could disturb the existing native behaviour of the coding agent, controller, chat agent or previously converted roles.
- The program-wide real-model run and end-to-end regression proof is deferred to the final proof task, so this task alone cannot establish that every remaining role avoids fallback.

## Open Questions

- None.

## Assumptions

- The shared native structured action facility and the previously converted roles are already delivered and stable; this task converts only the release train and prerelease roles.
- The release train role's model-backed actions are the release-train interactions that currently consult the model; deterministic release-train steps are unchanged.
- The prerelease role's valid actions are those already available at its stage; this task adds no new prerelease authority.
- The planner's statement that the real-model run and end-to-end proof comes last, after every role is converted, is followed; this task is verified through its repository verification gate only.
- Verification can deterministically represent a model with the native facility, a model without it, and a native-capable model returning no structured selection without depending on a live external model.
- A missing structured selection from a native-capable model is handled by asking again under the role's existing continuation rules; an invalid or unrecognised selection follows existing failure handling; this task does not decide a new model-retry policy.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- docs/prompts.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — Initial specification for moving the release train and prerelease roles onto native structured action declaration.
- 1.0.1 — Removed the text-based fallback for a native-capable model that returns no structured action selection; such a model is now asked again under existing continuation rules, and the text-based path is limited to models without the native facility.
- 1.0.2 — Grouped requirements and acceptance criteria into cohesive work packages, each with at most four acceptance criteria.
- 1.0.3 — Titled every work package.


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
