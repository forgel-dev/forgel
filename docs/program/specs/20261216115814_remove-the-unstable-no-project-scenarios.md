# Task Spec: Remove the unstable no_project scenarios from the declared end-to-end set

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the unstable no_project scenarios from the declared end-to-end set |
| Project | — |
| Task | `20261216115814_remove-the-unstable-no-project-scenarios` |
| Plan | `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-16T11:58:14+00:00 |
| Source | Plan `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

In the audit of release 20261214184720470682 three no-project terminal end-to-end scenarios failed: a session stating that no project is set shows every project's own state unfiltered, a change of one project's work appears for that project and leaves the other project's state in place, and the other project's own change appears too. In recent terminal end-to-end runs those same no-project scenarios intermittently pass and fail, so the release gate depends on an unreproducible outcome. The owner cancelled the task that was to repair those scenarios and required instead that the unstable no-project scenarios be removed from the declared end-to-end set with the reason written down, while pre-existing tests of no-project behaviour stay in place.

**Outcome:** The declared end-to-end scenario set of the Forgel Code terminal gate no longer contains the intermittently passing and failing no-project scenarios, every other declared terminal scenario is unchanged, the reason for each removal is written down and reviewable, the no-project product behaviour is unchanged and still covered by the pre-existing tests of that behaviour, and the remaining declared scenarios conform to the binding rule that every tested scenario has a deterministic outcome and that state is reset completely between scenarios or related groups with a cost proportionate to the goal.

## Product Intent

Per the owner's replan instruction: the no-project terminal scenarios are not to be repaired further; instead the unstable no-project scenarios are removed from the declared end-to-end set with the justification written down, so the declared end-to-end gate covers only scenarios whose outcome is deterministic; pre-existing tests of no-project behaviour must not be removed. The owner's two binding end-to-end rules — every tested scenario has a deterministic outcome (change the criterion to a verifiable one, or remove the scenario with justification when that is impossible), and state is fully reset between scenarios or related scenario groups so execution order does not affect the outcome at a cost proportionate to the goal — apply to this task and to every remaining task of the release.

## User Experience

The owner and the release flow stop seeing the terminal end-to-end gate flip between pass and fail on the no-project scenarios: the release audit runs a declared scenario set whose every remaining scenario has a deterministic outcome and whose outcome does not depend on execution order. The owner's experience of the client's no-project mode is untouched — when the project is set neither by the folder nor by a command, the client keeps showing every daemon message unfiltered.

## Roadmap

—

## Goals

- The declared end-to-end scenario set of the Forgel Code terminal gate no longer contains the unstable no-project scenarios.
- The remaining declared terminal scenarios are unchanged and the declaration stays consistent with what the gate can execute.
- The justification for the removal is written down and reviewable.
- Pre-existing tests of no-project behaviour stay intact and passing, and the no-project product behaviour is unchanged.
- The remaining declared scenarios conform to the binding deterministic-outcome and proportionate state-reset rules.

## Non-Goals

- Repairing the no-project terminal scenarios; that work is cancelled by the owner.
- Removing or changing the no-project product behaviour: when the project is set neither by the folder nor by a command the client still shows every daemon message unfiltered.
- Removing or weakening any pre-existing test of no-project behaviour.
- Removing declared terminal scenarios that are not among the unstable no-project ones.
- Changing the two project modes, the removal of project inheritance, or any other Forgel Code behaviour.
- Changing the canonical end-to-end rules block or the instruction documents; that is a different task of this release.
- Running the full declared end-to-end set from this task; the release audit owns that run.
- Adding any automated check that reads documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-075: the three named no-project terminal end-to-end scenarios that failed in the audit of release 20261214184720470682 must be fixed — superseded by the owner's later replan instruction below. | User decision log, D-075 (owner message 'Новые замечания в работу', item 3) |
| — | Cancel the task 'Restore the no-project real-terminal scenarios in the client': the no-project terminal scenarios are not to be repaired further; instead the unstable no_project scenarios are removed from the declared end-to-end set with the justification written down, and pre-existing tests of no-project behaviour must not be removed. This supersedes D-075. | Owner's replan message transcribed in the plan notes for release 'Fix immediate Forgel Code and release-audit defects and remove the legacy client', item 1 |
| — | Binding end-to-end rule 1: every tested end-to-end scenario must have a deterministic outcome — when the outcome cannot be verified reliably the criterion must be changed to a verifiable one, and when that is impossible the scenario must be removed with a justification. | Owner's replan message transcribed in the plan notes, item 2 (binding on every plan, specification, acceptance criterion, implementation, QA, review and release audit) |
| — | Binding end-to-end rule 2: state must be fully reset between scenarios or related groups of scenarios so that execution order does not affect the outcome, while the cost of the reset is proportionate to the goal. | Owner's replan message transcribed in the plan notes, item 2 |
| — | D-047 and D-052: exactly two project modes — an explicitly set project where only its messages show, or no project where every daemon message is shown unfiltered; project inheritance from the engine is removed. The product behaviour stays; only the unstable declared scenarios are removed. | User decision log, D-047 and D-052 |
| — | D-019, D-020 and D-071: real-terminal end-to-end verification remains mandatory, stub or simulated input is never accepted as evidence, and a skipped end-to-end check is never a pass. | User decision log, D-019, D-020, D-071 |
| — | D-023: automated checks that read documentation text are forbidden; correctness of documentation is judged by reading it. | User decision log, D-023 |

## Functional Requirements

- **FR-1**: The declared end-to-end scenario set of the Forgel Code terminal gate no longer lists the no-project scenarios whose outcome has been intermittently passing and failing in recent terminal end-to-end runs, so the release gate no longer depends on an unreproducible outcome.
- **FR-2**: Every scenario that was declared for the terminal gate before this change and is not one of the removed no-project scenarios remains declared exactly as before.
- **FR-3**: For every removed scenario the change carries a written justification that names the scenario and gives the reason, grounded in the deterministic-outcome rule: its outcome could not be verified reliably, so it was removed rather than redefined.
- **FR-4**: Pre-existing tests of no-project behaviour remain present, unweakened and passing; no test is altered or dropped to accommodate the removal.
- **FR-5**: After the removal the declared terminal scenario set names only scenarios the terminal gate can execute, and the gate is no longer asked to run a scenario that is not declared.
- **FR-6**: The remaining declared terminal scenarios are executable so that execution order does not affect the outcome: state shared between scenarios or between groups of scenarios is reset completely, and the cost of the reset is proportionate to the goal.
- **FR-7**: The change alters only which scenarios are declared: the no-project product behaviour is unchanged, the client still shows every daemon message unfiltered when no project is set by folder or by command, and that behaviour stays covered by the pre-existing tests.

## User Stories

- As the owner of the release, I want the intermittently passing and failing no-project terminal scenarios removed from the declared end-to-end set so that the release gate stops depending on an unreproducible outcome and the release audit reaches a stable verdict.
- As the owner, I want the justification for that removal written down and the pre-existing tests of no-project behaviour kept, so that the no-project product behaviour stays covered even though its unstable terminal scenarios are gone.

## Acceptance Criteria

- **AC-1**: The declared end-to-end scenario set of the Forgel Code terminal gate contains none of the unstable no-project scenarios, and the checks that validate the declared set report it as well-formed. Judged by the repository test gate and by review.
- **AC-2**: Every previously declared terminal scenario that is not one of the removed no-project scenarios is still declared unchanged. Judged by review.
- **AC-3**: The written justification for the removal names each removed scenario and states the reason grounded in the deterministic-outcome rule. Judged by review.
- **AC-4**: The pre-existing tests pass, and no pre-existing test of no-project behaviour was removed, skipped or weakened. Judged by the repository test gate and by review.
- **AC-5**: The declared terminal scenario set names only scenarios the gate can execute, and the gate is no longer asked to run a scenario that is not declared. Judged by the repository test gate and by review.
- **AC-6**: The remaining declared terminal scenarios do not rely on state established by the removed scenarios, and any shared state between scenarios or scenario groups is reset completely with a cost proportionate to the goal. Judged by review.
- **AC-7**: The no-project product behaviour is unchanged and is still covered by the pre-existing tests of that behaviour. Judged by the repository test gate and by review.

## Work Packages

### 1. The unstable no-project scenarios leave the declared end-to-end set
- The declared end-to-end scenario set of the Forgel Code terminal gate no longer lists the no-project scenarios whose outcome has been intermittently passing and failing in recent terminal end-to-end runs, so the release gate no longer depends on an unreproducible outcome.
- Every scenario that was declared for the terminal gate before this change and is not one of the removed no-project scenarios remains declared exactly as before.
- The declared end-to-end scenario set of the Forgel Code terminal gate contains none of the unstable no-project scenarios, and the checks that validate the declared set report it as well-formed. Judged by the repository test gate and by review.
- Every previously declared terminal scenario that is not one of the removed no-project scenarios is still declared unchanged. Judged by review.

### 2. The removal is justified and no-project coverage is preserved
- For every removed scenario the change carries a written justification that names the scenario and gives the reason, grounded in the deterministic-outcome rule: its outcome could not be verified reliably, so it was removed rather than redefined.
- Pre-existing tests of no-project behaviour remain present, unweakened and passing; no test is altered or dropped to accommodate the removal.
- The written justification for the removal names each removed scenario and states the reason grounded in the deterministic-outcome rule. Judged by review.
- The pre-existing tests pass, and no pre-existing test of no-project behaviour was removed, skipped or weakened. Judged by the repository test gate and by review.

### 3. The declaration stays consistent with the gate and the remaining scenarios stay order-independent
- After the removal the declared terminal scenario set names only scenarios the terminal gate can execute, and the gate is no longer asked to run a scenario that is not declared.
- The remaining declared terminal scenarios are executable so that execution order does not affect the outcome: state shared between scenarios or between groups of scenarios is reset completely, and the cost of the reset is proportionate to the goal.
- The change alters only which scenarios are declared: the no-project product behaviour is unchanged, the client still shows every daemon message unfiltered when no project is set by folder or by command, and that behaviour stays covered by the pre-existing tests.
- The declared terminal scenario set names only scenarios the gate can execute, and the gate is no longer asked to run a scenario that is not declared. Judged by the repository test gate and by review.
- The remaining declared terminal scenarios do not rely on state established by the removed scenarios, and any shared state between scenarios or scenario groups is reset completely with a cost proportionate to the goal. Judged by review.
- The no-project product behaviour is unchanged and is still covered by the pre-existing tests of that behaviour. Judged by the repository test gate and by review.

## End-to-end Scope

—

## Scope Boundaries

- Removing the intermittently passing and failing no-project scenarios from the declared end-to-end scenario set of the Forgel Code terminal gate.
- Writing the justification for the removal — which scenarios and why, grounded in the deterministic-outcome rule — so that a reviewer reads it together with the change.
- Keeping every other previously declared terminal scenario exactly as it was.
- Keeping every pre-existing test of no-project behaviour present, unweakened and passing.
- Keeping the declared terminal scenario set consistent with the scenarios the terminal gate can actually execute after the removal.
- Ensuring the remaining declared scenarios do not depend on state left by the removed scenarios and that shared state is reset completely with a proportionate cost.
- Repairing the no-project terminal scenarios; that work is cancelled by the owner.
- Removing or changing the no-project product behaviour: when the project is set neither by the folder nor by a command the client still shows every daemon message unfiltered.
- Removing or weakening any pre-existing test of no-project behaviour.
- Removing declared terminal scenarios that are not among the unstable no-project ones.
- Changing the two project modes, the removal of project inheritance, or any other Forgel Code behaviour.
- Changing the canonical end-to-end rules block or the instruction documents; that is a different task of this release.
- Running the full declared end-to-end set from this task; the release audit owns that run.
- Adding any automated check that reads documentation text.

## Risks

- An earlier recorded owner decision still asks for the three no-project terminal scenarios to be fixed, while the owner's later replan instruction cancels that repair and replaces it with the removal; the later instruction supersedes it, and if that supersession is not treated as recorded the task would contradict a recorded decision at review.
- If the declared set and the terminal gate drift — a removed scenario still referenced, or a declared scenario the gate cannot execute — the verification of the declared set fails.
- Removing the no-project terminal scenarios lowers end-to-end coverage of the no-project mode; the pre-existing tests of that behaviour are the remaining guard and must not be weakened.
- The remaining declared terminal scenarios may have other non-deterministic outcomes; this task removes only the no-project ones and leaves the rest under the release audit's full run.
- Reorganising scenario groups to satisfy the state-reset rule could make the reset cost disproportionate to the goal; the reset must stay proportionate.

## Open Questions

- None.

## Assumptions

- The declared end-to-end scenario set is part of the repository's declared end-to-end contract for the terminal gate, and the repository already has verification that the declared set is well-formed and points at scenarios that exist; that verification is the evidence that the declaration stays consistent after the removal.
- The scenarios to remove are exactly the no-project scenarios of the terminal gate that intermittently pass and fail in recent terminal end-to-end runs, including the three that failed in the audit of release 20261214184720470682; declared terminal scenarios whose outcome is not reported as intermittent stay declared.
- The removal concerns the declaration of the scenario set; the developer may adjust the terminal gate so the declaration and the executable scenarios stay consistent, without touching any test of no-project behaviour.
- The justification is written so that the reviewer reads it as part of reviewing the change.
- No external service is involved: the repository's own verification and the reviewer are the only evidence.
- Because the task removes declared scenarios rather than changing or adding scenario behaviour, it declares no end-to-end run of its own; the release audit executes the full declared set once.

## Related Documents

- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — initial specification for the task 'Remove the unstable no_project scenarios from the declared end-to-end set' in the engine repository, replacing the cancelled repair task and carrying the owner's two binding end-to-end rules.
- 1.1.0 — grouped requirements and acceptance criteria into three cohesive work packages of at most four acceptance criteria each, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks, assumptions and open questions.
- 1.2.0 — gave each work package its title, and removed the remaining repository and process wording that read as an implementation step from the constraints and assumptions.
