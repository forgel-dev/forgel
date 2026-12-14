# Task Spec: Plan a third task in the real release-session end-to-end scenario

## Document Information

| Field | Value |
|-------|-------|
| Feature | Plan a third task in the real release-session end-to-end scenario |
| Project | — |
| Task | `20261214000716_plan-a-third-task-in-the-real-release-se` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T00:07:16+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The repository's real release-session end-to-end scenario does not currently prove that a release continues past extra planned work: the release it drives holds only the work the scenario already follows, so nothing in the run shows the product working a third planned task after the first two finish. The fixture work that adds a third planned task, a help screen naming what every command does, and follows all three tasks to completion belongs to this scenario alone and is covered by no other task's behaviour.

**Outcome:** The real release-session end-to-end scenario drives the product through a release whose plan holds three tasks, the third being the help screen that shows what every command does, and its recorded outcomes follow each of the three tasks until it reaches completion through the product's own checks and its independent review. The record shows the release still running after the second task and taking up the third, and a run that leaves any of the three tasks unfinished is reported as a failure.

## Product Intent

The owner needs a release that carries more planned work than its first two tasks to keep going and finish that work, proven on the real stack rather than asserted in text. This scenario is the evidence that the product, its runtime work loop and its own verification do exactly that.

## User Experience

The owner reads the outcome record of the release-session run and sees a plan of three tasks named in order, the third being the help screen that shows what every command does, then sees each of the three tasks worked and completed through the product's own checks and its independent review, with the release still running between the second and the third. Nothing is presented as skipped, and a run that stops after the second task is reported as a failure naming what is missing.

## Roadmap

—

## Goals

- Prove on the real stack that a release whose plan holds three tasks continues past the second and finishes the third.
- Make the release-session run record every one of the three planned tasks completing through the product's own checks and its independent review.
- Make a run that leaves one of the three planned tasks unfinished fail, with the missing behaviour named.
- Leave every other end-to-end gate and every named scenario of those gates unchanged in coverage.

## Non-Goals

- Changing product behaviour that the scenario merely exercises
- Adding a fourth planned task or a further release to the scenario
- Adding a new end-to-end gate or a new named scenario
- Changing any other end-to-end scenario, its steps or its recorded outcomes
- Changing release version, tag or publication policy
- Claiming the whole program end-to-end run inside this task

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-112: End-to-end verification is the real user experience on the full product stack; user behaviour is never replaced by a stub, fake screen, recorded transcript or simulated input, and a skipped end-to-end check is never a pass. | FORGEL.md, project product decisions |
| — | D-117: End-to-end tests follow the control layout and live in a dedicated area of the repository, separate from product code. | FORGEL.md, project product decisions |
| — | D-120: Review is the last stage; a task whose independent review passes is done, and there is no separate acceptance state or owner sign-off. | FORGEL.md, project product decisions |
| — | A task is proven by its repository's unit tests plus only the end-to-end commands and named scenarios its specification declares as affected; the release audit runs the full declared end-to-end set once. | FORGEL.md and AGENTS.md, Tests and End-to-End Verification Rules |

## Functional Requirements

- **FR-1**: The release-session end-to-end scenario drives a release whose plan holds three tasks; the third adds a help screen that shows what every command does, and the first two ask for work different both from it and from each other.
- **FR-2**: Each of the three planned tasks is stated to the product with enough detail that its own planning, work, verification and independent review take that task to completion without a person stepping in.
- **FR-3**: The scenario's recorded outcomes follow every one of the three planned tasks to the end of its life and record, for each of them, that the task's own checks passed and that its independent review passed.
- **FR-4**: The scenario's recorded outcomes show the release continuing past the second planned task — still running and taking up the third — instead of the release ending when the second task completes.
- **FR-5**: A run in which one of the three planned tasks does not reach completion is reported as a failure naming the behaviour that is missing; a step of the three is never recorded as skipped and a successful run never leaves one of the three without its result.
- **FR-6**: The change concerns only this scenario's own behaviour; every other declared end-to-end gate and every named scenario of those gates keeps its present coverage, with no step removed, weakened or reordered.
- **FR-7**: The scenario keeps exercising the real product locally — the real interactive session, the real runtime work loop and the real project records — with only the external model service's answers supplied from outside the product.
- **FR-8**: The three planned tasks are taken in the order the release's own queue decides; the scenario never chooses which task runs when.

## User Stories

- As the owner, I want the release-session run to plan three tasks and follow all three to completion so that I can rely on a release continuing past extra planned work.
- As the owner, I want a run that stops after the second task to be reported as a failure so that a half-proven release is never mistaken for a proven one.
- As the owner, I want the other gates to keep their coverage so that adding this proof does not silently change what they cover.

## Acceptance Criteria

- **AC-1**: In a successful run of the declared release-session end-to-end gate, the recorded outcomes of its steps show a release plan holding three tasks, the third being the help screen that shows what every command does, with the first two asking for work different from it and from each other.
- **AC-2**: In that run the recorded outcomes show each of the three planned tasks reaching completion through the product's own checks and its independent review, the third completing after the second, and show the release still running after the second task rather than ending with it.
- **AC-3**: A run in which one of the three planned tasks does not reach completion is reported as a failure naming the missing behaviour, no step of the three appears as skipped, and a run whose record shows the release ending at the second task counts as that failure.
- **AC-4**: Reading the change confirms that no other declared end-to-end gate and no named scenario of another gate lost a step, weakened a step or had its order changed.

## Work Packages

### 1. All requirements
- The release-session end-to-end scenario drives a release whose plan holds three tasks; the third adds a help screen that shows what every command does, and the first two ask for work different both from it and from each other.
- Each of the three planned tasks is stated to the product with enough detail that its own planning, work, verification and independent review take that task to completion without a person stepping in.
- The scenario's recorded outcomes follow every one of the three planned tasks to the end of its life and record, for each of them, that the task's own checks passed and that its independent review passed.
- The scenario's recorded outcomes show the release continuing past the second planned task — still running and taking up the third — instead of the release ending when the second task completes.
- A run in which one of the three planned tasks does not reach completion is reported as a failure naming the behaviour that is missing; a step of the three is never recorded as skipped and a successful run never leaves one of the three without its result.
- The change concerns only this scenario's own behaviour; every other declared end-to-end gate and every named scenario of those gates keeps its present coverage, with no step removed, weakened or reordered.
- The scenario keeps exercising the real product locally — the real interactive session, the real runtime work loop and the real project records — with only the external model service's answers supplied from outside the product.
- The three planned tasks are taken in the order the release's own queue decides; the scenario never chooses which task runs when.
- In a successful run of the declared release-session end-to-end gate, the recorded outcomes of its steps show a release plan holding three tasks, the third being the help screen that shows what every command does, with the first two asking for work different from it and from each other.
- In that run the recorded outcomes show each of the three planned tasks reaching completion through the product's own checks and its independent review, the third completing after the second, and show the release still running after the second task rather than ending with it.
- A run in which one of the three planned tasks does not reach completion is reported as a failure naming the missing behaviour, no step of the three appears as skipped, and a run whose record shows the release ending at the second task counts as that failure.
- Reading the change confirms that no other declared end-to-end gate and no named scenario of another gate lost a step, weakened a step or had its order changed.

## End-to-end Scope

—

## Scope Boundaries

- A release plan of three tasks in the release-session end-to-end scenario, the third of which adds a help screen telling the owner what every command does
- Task descriptions detailed enough that the product plans, works, verifies and reviews each of the three tasks to completion without a person stepping in
- Recorded outcomes that follow each of the three planned tasks to the end of its life and record its verification and review result
- Recorded outcomes that show the release continuing past the second task and taking up the third
- A failing report whenever one of the three planned tasks is left unfinished, naming the missing behaviour
- Leaving every other declared end-to-end gate and every named scenario of those gates as it is
- Changing product behaviour that the scenario merely exercises
- Adding a fourth planned task or a further release to the scenario
- Adding a new end-to-end gate or a new named scenario
- Changing any other end-to-end scenario, its steps or its recorded outcomes
- Changing release version, tag or publication policy
- Claiming the whole program end-to-end run inside this task

## Risks

- The scenario can look successful while its recorded outcomes stop at the second task, leaving the third planned but never worked — exactly the gap this task must close.
- The third task's recorded answers could be satisfied by repeating the second task's answers, producing a duplicate that passes without new work and leaving the continuation unproven.
- A longer run with one more task and one more independent review can exceed the time allowed for the gate, and a timeout could then be misread as a product defect.
- If the three tasks stopped being the product's own planning output, for instance by being placed into the plan directly, the continuation would prove nothing about the product.
- Editing the shared scenario can weaken or reorder the existing steps that the other gates rely on, so a regression could pass unnoticed elsewhere.

## Open Questions

- None.

## Assumptions

- The scenario already supplies the external model service's answers from outside the product, so a third planned task extends the answers already recorded rather than introducing a new mechanism.
- The release works its planned tasks through its own queue without declared dependencies between them, so the continuation past the second task follows from the release holding a third.
- The record of each step already names what was expected and what was observed; the third task's steps take the same form as the existing ones.
- The scenario's existing steps for sizing, roadmap, live answers, cancellation, requirement change, roadmap move, replan and stop stay as they are, and the three-task plan belongs to the release those steps already work.

## Related Documents

- tests/e2e/README.md
- environment.yaml
- docs/engine-behaviour.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification: a three-task release plan with the help screen as the third task, all three tasks followed to completion, declared against the release-session end-to-end gate.
- 1.1.0 — rewritten after a respec issue: every requirement, acceptance criterion, constraint, goal, story and risk now states behaviour only, with no command, file path, tool name, variable, schema or runtime step, and the requirements and acceptance criteria are grouped into cohesive work packages whose acceptance totals fall within the package limit.
