# Task Spec: Restore the green self-hosting and control end-to-end runs

## Document Information

| Field | Value |
|-------|-------|
| Feature | Restore the green self-hosting and control end-to-end runs |
| Project | — |
| Task | `20261212203809_restore-the-green-self-hosting-and-contr` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T00:02:59+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Taking in a project and planning its first change, and the product's own proof runs that exercise the whole pipeline, cannot succeed: a project whose environment description declares only how it is built, how it is prepared and how it is exercised end to end is not accepted, so the proof runs stop on a project's own description instead of proving the pipeline. The release that depends on them stays red and nothing downstream can be shown to work.

**Outcome:** A project described only by how it is built, prepared and exercised end to end is taken in and its first change is planned into a recorded task, while a declared step that genuinely fails is still reported as a failure. With that, the proof run of the product on itself drives one release through every stage of its cycle once and in order, waits at the human approval point until a decision is recorded, finishes the remaining stages and ends in success, and the proof run of a project with its own control drives from taking in the project through planning to a recorded task and completes every step. Both runs report success only when every step succeeded, so a regression turns them red again.

## Product Intent

Forgel is an autonomous software studio whose daemon turns the owner's product requests into reviewed, audited and published releases; the product's own proof runs are the standing evidence that this pipeline works, so they must be green against the project environments the product actually accepts.

## User Experience

The owner asks for a project to be taken in and for a first change to be planned, and it is planned into a recorded task instead of failing on the project's own environment description. The evidence that the pipeline works completes every step and stops only where the owner's approval is required.

## Roadmap

—

## Goals

- A project described only by how it is built, prepared and exercised end to end is taken in and its first change planned into a recorded task.
- The proof run of the product on itself completes every stage of its cycle and ends in success.
- The proof run of a project with its own control plans the project through to a recorded task and completes successfully.
- Both proof runs turn red again when any of their steps regresses.

## Non-Goals

- Redesigning the environment contract or accepting step kinds beyond the ones the product already accepts.
- Changing the release audit or publication policy.
- Changing the interactive client or its own verification.
- Weakening, skipping or deleting an existing test to obtain a green result.
- Making a failing step look acceptable in order to obtain a green run.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The accepted environment contract declares building, preparing and end-to-end exercises only; unit tests belong to each repository's own verification and the release audit runs each repository's suite once. | FORGEL.md, AGENTS.md and the project decision list: D-125 |
| — | End-to-end verification is the real user experience on the full product stack; user behaviour is never replaced by a stub, fake screen, recorded transcript, simulated input or any bypass of the product's own interface, and a skipped end-to-end check is never a pass. | FORGEL.md and AGENTS.md end-to-end verification rules: D-112 |
| — | Review is the last stage: a task whose independent review passes is done, with no separate acceptance state or owner sign-off. | FORGEL.md and AGENTS.md: D-120 |
| — | Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | FORGEL.md documentation rules and the project decision list: D-023 |

## Functional Requirements

- **FR-1**: A project whose environment description declares only how it is built, how it is prepared and how it is exercised end to end is accepted both when the project is taken in and when its first change is planned, and is never reported as incomplete or invalid for lacking a unit-test step.
- **FR-2**: Planning the first change of such a project reaches a recorded task with no failure attributed to the project's environment description.
- **FR-3**: A declared step that genuinely fails is still reported as a failure in that project's results; accepting the description never suppresses, downgrades or hides a step result.
- **FR-4**: The proof run of the product on itself drives every stage of one release cycle once and in order, waits at the human approval point while no decision is recorded, completes the remaining stages once a decision is recorded, and ends in success.
- **FR-5**: The proof run of a project with its own control takes in the project, plans its first change into a recorded task, and completes every step it drives successfully through to the end of the run.
- **FR-6**: Each of the two proof runs reports success only when every step of that run succeeded, and reports failure when any step fails.

## User Stories

- As the owner, I want a project described only by how it is built, prepared and exercised end to end to be accepted, so that taking in a project and planning its first change do not fail on its own description.
- As the owner, I want the product's own proof to complete every stage and stop only where my approval is required, so that I can trust the pipeline.
- As the owner, I want a project with its own control planned through to a recorded task, so that this arrangement is shown to work.
- As the owner, I want a genuinely failing step to stay a failure, so that a green result means the product works rather than that validation was relaxed.

## Acceptance Criteria

- **AC-1**: A project whose environment description declares only how it is built, prepared and exercised end to end is taken in and planned without error, and its plan records at least one task.
- **AC-2**: The first change of a project that declares no unit-test step is planned through to a recorded task with no failure attributed to its environment description.
- **AC-3**: A declared build, preparation or end-to-end step that actually fails is still shown as a failure in that project's results.
- **AC-4**: The proof run of the product on itself reports that every stage of its cycle ran once and in order, that it waited at the human approval point while no decision was recorded, that it completed after the recorded decision, and that it ended in success.
- **AC-5**: The proof run of a project with its own control reports the planned first change as a recorded task and reports every step it drove as completed successfully.
- **AC-6**: Each of the two proof runs reports failure when one of its steps fails, so a re-introduced regression turns that run red again.

## Work Packages

### 1. Accepting a project environment description without a unit-test step
- A project whose environment description declares only how it is built, how it is prepared and how it is exercised end to end is accepted both when the project is taken in and when its first change is planned, and is never reported as incomplete or invalid for lacking a unit-test step.
- Planning the first change of such a project reaches a recorded task with no failure attributed to the project's environment description.
- A declared step that genuinely fails is still reported as a failure in that project's results; accepting the description never suppresses, downgrades or hides a step result.
- A project whose environment description declares only how it is built, prepared and exercised end to end is taken in and planned without error, and its plan records at least one task.
- The first change of a project that declares no unit-test step is planned through to a recorded task with no failure attributed to its environment description.
- A declared build, preparation or end-to-end step that actually fails is still shown as a failure in that project's results.

### 2. The self-hosting cycle completes through its stages and the human approval point
- The proof run of the product on itself drives every stage of one release cycle once and in order, waits at the human approval point while no decision is recorded, completes the remaining stages once a decision is recorded, and ends in success.
- The proof run of the product on itself reports that every stage of its cycle ran once and in order, that it waited at the human approval point while no decision was recorded, that it completed after the recorded decision, and that it ended in success.

### 3. The control run reaches a recorded task and completes every step
- The proof run of a project with its own control takes in the project, plans its first change into a recorded task, and completes every step it drives successfully through to the end of the run.
- The proof run of a project with its own control reports the planned first change as a recorded task and reports every step it drove as completed successfully.

### 4. Both proof runs report failure when a step fails
- Each of the two proof runs reports success only when every step of that run succeeded, and reports failure when any step fails.
- Each of the two proof runs reports failure when one of its steps fails, so a re-introduced regression turns that run red again.

## End-to-end Scope

—

## Scope Boundaries

- Accepting a project environment description that declares only how the project is built, prepared and exercised end to end, and never reporting it as incomplete for lacking a unit-test step.
- Planning the first change of such a project into a recorded task.
- Continuing to report a declared step that genuinely fails as a failure.
- Completing the proof run of the product on itself: every stage of one release cycle once and in order, waiting at the human approval point and finishing after the decision.
- Completing the proof run of a project whose control lives in its own repository, from taking the project in through planning to a recorded task and every further step it drives.
- Making both proof runs report success only when every step succeeded.
- Redesigning the environment contract or accepting step kinds beyond the ones the product already accepts.
- Changing the release audit or publication policy.
- Changing the interactive client or its own verification.
- Weakening, skipping or deleting an existing test to obtain a green result.
- Making a failing step look acceptable in order to obtain a green run.

## Risks

- Accepting the description could be achieved by loosening validation in general, which would let genuinely incomplete environments through; the requirement that a failing step stays a failure guards this only if it is honoured.
- A proof run may still fail for an unrelated reason after its description is accepted, leaving the release red on a different cause.
- Long proof runs may be slow or flaky, and flakiness could be mistaken for a passing fix.
- Other end-to-end verification may use the same kind of project description and could regress if the accepted form changes without covering it.
- If the behaviour is demonstrated only for manufactured example projects and not for a real project description, it can look fixed while remaining wrong in use.

## Open Questions

- None.

## Assumptions

- The accepted contract is already fixed by decision D-125, so what must change is how a project's own environment description is accepted, not the contract itself.
- The stage order of the proof run of the product on itself and its pause at the human approval point are designed behaviour that stays as it is.
- The later steps the proof run of a project with its own control drives, including version assignment, audit, finalization and publication records, are specified elsewhere and must keep succeeding; this task only requires the run to reach and complete them.
- Where a project's own environment description declares a step kind outside the accepted contract, the description is brought to the accepted form rather than the contract being widened.
- Both proof runs stay self-contained and need no external service to exercise the behaviour under test.

## Related Documents

- FORGEL.md
- AGENTS.md
- environment.yaml
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification.
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — gave every work package a title and restated the proof runs as observable behaviour instead of named artifacts.
