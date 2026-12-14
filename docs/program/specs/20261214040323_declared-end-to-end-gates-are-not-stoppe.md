# Task Spec: Declared end-to-end gates are not stopped by the provider's peak-hours policy

## Document Information

| Field | Value |
|-------|-------|
| Feature | Declared end-to-end gates are not stopped by the provider's peak-hours policy |
| Project | — |
| Task | `20261214040323_declared-end-to-end-gates-are-not-stoppe` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T04:57:26+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A declared end-to-end verification run is meant to execute its scenario and end with a verdict, but a run whose model answers are supplied from outside the product is currently stopped before its steps by the peak-hours pause of the model provider. That pause exists to protect live model spending; applying it to a run that needs no live answer turns a valid verification into an abort, so the run proves nothing and the release cannot tell a pass from a skip.

**Outcome:** Declared end-to-end verification runs whose model answers are supplied from outside the product execute every step of their scenario and finish with a pass or fail verdict even while the peak-hours pause is in effect; the pause keeps applying, unchanged, to work that genuinely needs live answers from the model provider, and such work reports the paused state instead of a verdict.

## Product Intent

End-to-end verification must be a trustworthy signal. A spending policy that governs live model calls must never be able to turn an offline, locally answered verification into a silent no-result, because the release would then ship on verification that never ran.

## User Experience

Whoever runs a declared end-to-end verification gets a verdict: which steps ran and whether they passed. The run no longer stops with a peak-hours message before doing anything, and a run that truly needs live model answers is still paused and shows that paused state, never a pass.

## Roadmap

—

## Goals

- A locally answered end-to-end verification run completes its steps and reports a verdict even during the peak-hours pause.
- The verification of the product's control side stops aborting on the pause and reports pass or fail.
- Every other declared run whose answers are supplied locally behaves the same.
- The peak-hours pause keeps applying to work that needs live model answers and shows that state visibly.

## Non-Goals

- Changing the peak-hours policy itself, its schedule or its purpose for live model work.
- Removing, disabling or renaming any declared end-to-end verification run.
- Turning a skipped, aborted or partially executed run into a pass.
- Changing the release version or tag policy.
- Changing the terminal client's screen, input or terminal behaviour.
- Changing agent question mechanisms, project modes or the command surface.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | End-to-end verification is the real user experience on the full product stack, and a skipped real end-to-end check is never a pass. | FORGEL.md D-112 |
| — | An unreleased release is always driven to completion and is never idle or terminal; process rules are architectural invariants that are not reverted. | FORGEL.md D-113 |
| — | Review is the last stage; a task whose independent review passes is done. | FORGEL.md D-120 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | User decision log D-051 |

## Functional Requirements

- **FR-1**: A declared end-to-end verification run whose model answers are supplied from outside the product executes every step of its scenario and ends with a verdict.
- **FR-2**: The model provider's peak-hours pause never holds, delays or aborts such a run before its steps are executed.
- **FR-3**: The record of such a run names the steps that executed and the resulting verdict, so a step that was skipped or aborted shows as a failure and never as a pass.
- **FR-4**: Work whose answers must come from the model provider itself remains subject to the peak-hours pause exactly as before, and runs that are held report that paused state instead of a verdict.
- **FR-5**: The same behaviour holds for the verification of the product's control side and for every other declared end-to-end verification run whose model answers are supplied locally.

## User Stories

- As the release process I want a declared end-to-end verification run whose answers are supplied locally to execute all its steps and return a verdict, so that the release is not blocked or left unproven by a policy that concerns only live model spending.
- As the owner I want the peak-hours pause still to protect live model work, so that fixing offline runs does not open the spending it guards.
- As the controlling agent I want every declared verification run to behave the same way under the pause, so that I do not investigate the same abort run by run.

## Acceptance Criteria

- **AC-1**: With the peak-hours pause in effect and model answers supplied from outside the product, the end-to-end verification of the product's control side executes its steps and reports pass or fail instead of aborting on the pause.
- **AC-2**: Every other declared end-to-end verification run whose model answers are supplied locally also executes its steps and reports its verdict while the pause is in effect.
- **AC-3**: The record of such a run names the steps that executed and the verdict, and a skipped or aborted step is visible as a failure rather than a pass.
- **AC-4**: A run that needs live model answers while the pause is in effect reports the paused state and no verdict, exactly as before.

## Work Packages

### 1. All requirements
- A declared end-to-end verification run whose model answers are supplied from outside the product executes every step of its scenario and ends with a verdict.
- The model provider's peak-hours pause never holds, delays or aborts such a run before its steps are executed.
- The record of such a run names the steps that executed and the resulting verdict, so a step that was skipped or aborted shows as a failure and never as a pass.
- Work whose answers must come from the model provider itself remains subject to the peak-hours pause exactly as before, and runs that are held report that paused state instead of a verdict.
- The same behaviour holds for the verification of the product's control side and for every other declared end-to-end verification run whose model answers are supplied locally.
- With the peak-hours pause in effect and model answers supplied from outside the product, the end-to-end verification of the product's control side executes its steps and reports pass or fail instead of aborting on the pause.
- Every other declared end-to-end verification run whose model answers are supplied locally also executes its steps and reports its verdict while the pause is in effect.
- The record of such a run names the steps that executed and the verdict, and a skipped or aborted step is visible as a failure rather than a pass.
- A run that needs live model answers while the pause is in effect reports the paused state and no verdict, exactly as before.

## End-to-end Scope

—

## Scope Boundaries

- A declared end-to-end verification run whose model answers are supplied from outside the product executes all of its scenario steps and reports a verdict.
- The peak-hours pause of the model provider does not hold, delay or abort such a run before its steps.
- The verification of the product's control side is the named case and must run its steps and report pass or fail.
- Every other declared end-to-end verification run whose model answers are supplied locally behaves the same way.
- The peak-hours pause continues to apply, unchanged, to work that requires live answers from the model provider, and that work reports the paused state honestly.
- Changing the peak-hours policy itself, its schedule or its purpose for live model work.
- Removing, disabling or renaming any declared end-to-end verification run.
- Turning a skipped, aborted or partially executed run into a pass.
- Changing the release version or tag policy.
- Changing the terminal client's screen, input or terminal behaviour.
- Changing agent question mechanisms, project modes or the command surface.

## Risks

- The pause may be enforced deeper than the entry point of the affected run, so the observed abort disappears while another locally answered run still stops before its steps.
- A fix that relaxes the pause for every run removes the protection of live model spending and contradicts the policy's purpose.
- A run could finish with steps silently skipped, and without executed steps in its record the result looks like a pass.
- The run named by the finding is explicit, but other declared runs may not share the same path and would keep aborting.
- The provider's published peak-hours behaviour was not researched here, so following an assumed schedule instead of the product's own recorded rule would change the wrong thing.

## Open Questions

- None.

## Assumptions

- The pause exists to protect live model spending, so a run that needs no live answer falls outside its purpose.
- The separation can be made from what a run needs, not from which run it is, so the control-side verification and any other locally answered run are covered by the same behaviour.
- A verdict for the run is sufficient evidence for this task, while the steps that executed are visible in the run's record.
- The exact definition of when the pause applies lives in the product's own recorded rules and is followed as written rather than assumed.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification: declared end-to-end verification runs are not stopped by the model provider's peak-hours pause when their answers are supplied locally.
- 1.1.0 — respec: requirements and acceptance regrouped into one cohesive behaviour set with at most four acceptance criteria; implementation detail, commands and automated checks removed; verification runs declared as review- and gate-observed behaviour only.
