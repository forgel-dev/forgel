# Task Spec: Make the engine unit suite green for this release

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the engine unit suite green for this release |
| Project | — |
| Task | `20261223000055_make-the-engine-unit-suite-green-for-thi` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T00:01:41+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

With this release's change set the engine project's unit suite is not green: failing unit checks block the release's unit gate. The release cannot move on until the suite passes as a whole, and the green result must be genuine — diagnosing and fixing the cause rather than making failures disappear.

**Outcome:** The engine project's complete unit suite passes with no failure and no error against this release's change set, every failure having been diagnosed to its cause and that cause fixed, with no existing unit check removed, skipped, disabled or weakened; the release's unit gate is green on trustworthy evidence.

## Product Intent

Per the recorded request: the engine project's unit tests must all pass with this release's change set — a failing unit test is diagnosed and its cause fixed so the release's unit gate is green, and no existing test may be deleted, skipped or weakened to obtain that result. Project rules add that unit tests belong to each project's own gate and that an unreleased release is always driven to completion.

## User Experience

The owner sees the release clear its unit gate because the engine's suite now passes as a whole: every previously failing check either has its cause fixed or, where the release deliberately changed behaviour, asserts the new intended behaviour at least as strongly, and no failure is hidden behind a removed, skipped or loosened check. Any genuine behaviour repair is backed by evidence that would catch the defect if it returned.

## Roadmap

—

## Goals

- The engine project's complete unit suite is green against this release's change set.
- Every failing unit check is diagnosed to its cause and that cause is fixed rather than the check being removed, skipped or weakened.
- The strength and coverage of every existing unit check are preserved.
- The release's intended behaviour and binding owner decisions remain intact after the repair.

## Non-Goals

- Adding new product functionality beyond fixing the failing unit checks
- Reworking the release's plan, scope or task list
- Changing, adding or removing broader user-facing verification coverage
- Introducing repeat counters or hard limits that interrupt the development loop
- Making the unit gate lenient, partial or skippable
- Reverting the release's intended changes to satisfy checks
- Rewriting written guidance as a goal of this task

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | An unreleased release is never idle or terminal: a failed task is taken again automatically once no pending, running or review task remains, and the process is driven to completion. | FORGEL.md D-113; AGENTS.md D-113 |
| — | Unit checks belong to each project's own gate; broader end-to-end gates are separate, and the release audit runs each project's unit suite once. | FORGEL.md D-125 |
| — | Every model-using role uses native tool calling by analogy with the coding agent, and no hard limit or repeat counter that interrupts the development loop may be introduced; this release's intended behaviour must not be reverted to reach a green unit gate. | User decisions D-100 and D-102 |
| — | Automated checks that read written guidance are forbidden; correctness of written guidance is established by review of its text. | User decisions D-023 and D-123 |

## Functional Requirements

- **FR-1**: The complete unit suite of the engine project passes with this release's change set: every existing unit check runs to completion and finishes with no failure and no error.
- **FR-2**: Each failing unit check is diagnosed to its cause and that cause is fixed so the failure no longer occurs; where the release deliberately changed the behaviour a check asserts, that check is updated to assert the new intended behaviour with at least the same strength rather than dropped or loosened.
- **FR-3**: No existing unit check is deleted, skipped, disabled or weakened to obtain a green run: no assertion is removed or relaxed, no check is bypassed, and no check is reduced to passing without exercising the behaviour it protected.
- **FR-4**: The green result is reached without undoing or contradicting the release's intended behaviour or the binding owner decisions, and without unrelated product changes; any genuine behaviour repair is backed by evidence that would fail if the defect returned.

## User Stories

- As the owner I want the engine project's unit suite to pass with this release's change set so that the release can clear its unit gate on real evidence and keep moving.
- As the release auditor I want the repair to be reached by fixing causes and not by deleting, skipping or weakening checks so that the green unit gate can be trusted.

## Acceptance Criteria

- **AC-1**: The engine project's complete unit suite passes with no failure and no error after this release's changes, every existing check having run — judged by the project's unit gate.
- **AC-2**: Reviewing the change set shows that no existing unit check was removed, skipped, disabled or weakened: assertions and exercised behaviour are at least as strong as before, and no check was made to pass by bypassing what it protects — judged by review of the change set.
- **AC-3**: Reviewing the change set shows every repaired failure was traced to a fixed cause, or, where the release deliberately changed the behaviour, that the check asserts the new intended behaviour at least as strongly; the release's intended behaviour is not reverted and unrelated behaviour is untouched — judged by review of the change set.
- **AC-4**: Any behaviour repaired so the suite passes is backed by evidence that would fail if the defect returned — judged by review of the change set.

## Work Packages

### 1. Green unit gate reached by fixing causes
- The complete unit suite of the engine project passes with this release's change set: every existing unit check runs to completion and finishes with no failure and no error.
- Each failing unit check is diagnosed to its cause and that cause is fixed so the failure no longer occurs; where the release deliberately changed the behaviour a check asserts, that check is updated to assert the new intended behaviour with at least the same strength rather than dropped or loosened.
- The engine project's complete unit suite passes with no failure and no error after this release's changes, every existing check having run — judged by the project's unit gate.
- Reviewing the change set shows every repaired failure was traced to a fixed cause, or, where the release deliberately changed the behaviour, that the check asserts the new intended behaviour at least as strongly; the release's intended behaviour is not reverted and unrelated behaviour is untouched — judged by review of the change set.

### 2. Existing unit checks and intended behaviour left intact
- No existing unit check is deleted, skipped, disabled or weakened to obtain a green run: no assertion is removed or relaxed, no check is bypassed, and no check is reduced to passing without exercising the behaviour it protected.
- The green result is reached without undoing or contradicting the release's intended behaviour or the binding owner decisions, and without unrelated product changes; any genuine behaviour repair is backed by evidence that would fail if the defect returned.
- Reviewing the change set shows that no existing unit check was removed, skipped, disabled or weakened: assertions and exercised behaviour are at least as strong as before, and no check was made to pass by bypassing what it protects — judged by review of the change set.
- Any behaviour repaired so the suite passes is backed by evidence that would fail if the defect returned — judged by review of the change set.

## End-to-end Scope

—

## Scope Boundaries

- Diagnosing and fixing the cause of every failing unit check of the engine project with this release's change set
- Updating a check to assert the release's new intended behaviour only where the release deliberately changed that behaviour, preserving or increasing its strength
- Backing a repaired product behaviour with evidence that fails if the defect returns
- Preserving the strength and coverage of every existing unit check
- Keeping the release's intended behaviour and binding owner decisions intact while reaching green
- Adding new product functionality beyond fixing the failing unit checks
- Reworking the release's plan, scope or task list
- Changing, adding or removing broader user-facing verification coverage
- Introducing repeat counters or hard limits that interrupt the development loop
- Making the unit gate lenient, partial or skippable
- Reverting the release's intended changes to satisfy checks
- Rewriting written guidance as a goal of this task

## Risks

- The easiest route to a green run is loosening or skipping checks; review must catch any such relief, otherwise the gate reports a false pass.
- A failure may be caused by an intended change of this release rather than a defect; restating the check must preserve or raise its strength, otherwise release guarantees would be silently dropped.
- Part of the suite may not be discovered or executed in the setting used, hiding failures behind an apparently green result.
- Repairing the failures can tempt fixes to unrelated behaviour and pull this task beyond its scope.
- A repair might reintroduce repeat counters or hard limits, violating the binding owner decision that such limits interrupting the development loop are not introduced.
- The release is already in flight with a large change set; a unit repair delivered alongside it could be confused with the release's own feature work when the release is audited.

## Open Questions

- None.

## Assumptions

- The engine project's unit suite means the complete set of unit checks its unit gate runs, executed in full with every check discovered and executed.
- "Weakened" means removing or relaxing an assertion, skipping the behaviour a check protected, or otherwise reducing coverage; restating an expectation to match the release's deliberately changed behaviour while preserving strength is not weakening.
- The release's change set is the in-flight release of native tool calling for the remaining model-using roles together with the work kept in its plan; this task repairs the unit failures that change set produces.
- Where a failure comes from product behaviour, the repair belongs in the behaviour; where a check encodes an expectation the release deliberately changed, the correct repair is restating that check to the new intended behaviour without losing strength.
- Backing a repaired product behaviour with a check that would catch its return is part of the repair rather than new feature scope.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the task making the engine project's unit suite green with this release's change set.
- 1.1.0 — removed implementation detail from constraints, added grouped work packages.
- 1.2.0 — gave every work package an explicit title.
