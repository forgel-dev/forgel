# Task Spec: Restore the engine unit suite to green after this release

## Document Information

| Field | Value |
|-------|-------|
| Feature | Restore the engine unit suite to green after this release |
| Project | — |
| Task | `20261223164610_restore-the-engine-unit-suite-to-green-a` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T17:02:07+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

On the delivered tree of the current engine release — daemon-owned handling of owner messages and commands with step-level preemption, the documented daemon operations, complete command output without hard truncation, and removal of the legacy built-in messaging bot — the engine's own unit gate is no longer green: at least one unit check fails or errors. A red repository gate blocks the release audit and publication and hides whether the release's own behaviour is intact, so the gate must be restored to green without giving up any check.

**Outcome:** The engine's complete unit gate passes on the delivered tree: every check ends as passed, with no failure and no error. Every check that failed is passing again, and no existing check was deleted, skipped, tolerated as a known failure or relaxed to get there. Where a failing check guards behaviour this release deliberately changed, the delivered product implements the behaviour the release requires and the check asserts that behaviour.

## Product Intent

Forgel delivers a release only when the repository's own gate is green. This task restores that guarantee for the current engine release: the release's changes are proven by a passing unit gate rather than by a gate made green through removal, skipping or weakening of checks, and the product behaviour behind each failing check matches what the owner's recorded decisions require.

## User Experience

The owner and the release pipeline see the engine repository gate green: the unit gate finishes with every check passed and none failed, errored, skipped or removed. When a previously failing behaviour is exercised again — an owner message handled at a step boundary inside the daemon, the documented daemon operations, the complete output of a long command with its tail reachable, the absence of the legacy built-in bot — it behaves as the release requires, and the gate would fail if that regressed.

## Roadmap

—

## Goals

- The engine's complete unit gate passes on the delivered tree with no failure and no error.
- Every check that failed is passing again through corrected product behaviour, not through a change to the check's expectation of broken behaviour.
- No existing unit check is removed, skipped, disabled or weakened, and no coverage is lost.
- The corrected behaviour is consistent with the release's requirements and with every recorded owner decision it touches.

## Non-Goals

- Changing the declared end-to-end verification surface or running it for this task
- Removing, skipping or disabling any failing unit check to obtain a green gate
- Making a check pass by editing it to accept broken behaviour instead of correcting the product
- Returning behaviour this release deliberately removed or replaced: the built-in messaging bot, handling of owner messages or commands outside the daemon's main loop, client operations that bypass the documented daemon operations, cutting a command's output to a leading or trailing part
- Introducing or restoring any automated verification of documentation content
- Changing the form, scope or progress reporting of the unit gate
- Work on the interactive client or on any surface outside the engine's own behaviour
- Re-planning the release, changing its task order or adding new functionality

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-120: Owner messages and all command-line commands are processed inside the daemon's single main loop; an owner message preempts background work after one completed step for any agent, and the chat agent decides where to route the request. | User decision log, D-120 (earlier owner message on moving user-message handling and command processing into the daemon) |
| — | D-136: The built-in messaging bot in the engine is legacy and must be removed. | User decision log, D-136 (refactor request, item 1) |
| — | D-138: The daemon's own life cycle (start, stop, status) stays a direct command-line operation; all client operations go through the daemon. | User decision log, D-138 (refactor request, item 2) |
| — | D-141: The engine may be changed where that is required to achieve the goal. | User decision log, D-141 |
| — | D-143: Automated verification of documentation content is forbidden; documentation correctness is established by review of the text. | User decision log, D-143 |
| — | D-144: Any check at any stage reports structured progress as it happens, suitable for the liveness judgement. | User decision log, D-144 |
| — | D-155: Hard character truncation of command output is removed: the complete output reaches every role that reads it, whole or in pages with the tail reachable, the complete output of a failed command is preserved as an artifact, checks verify the tail reaches the audit, QA and error context instead of locking truncation, and documentation does not describe truncation as the norm. | User decision log, D-155 (owner message adding the requirement to the replanned release) |

## Functional Requirements

- **FR-1**: R1: The engine's complete unit gate passes on the delivered tree: every check ends as passed, with no failure and no error.
- **FR-2**: R2: Every unit check that fails on the delivered tree keeps guarding the behaviour it guarded, and the product behaviour is corrected so that the behaviour the check requires holds again.
- **FR-3**: R3: No existing unit check is deleted, skipped, tolerated as a known failure, excluded from the gate or relaxed in order to make the gate pass.
- **FR-4**: R4: Where a failing check's premise was deliberately superseded by this release or by a recorded owner decision, that check is rewritten to guard the behaviour the release requires — at least as strictly as before — instead of being dropped or left asserting the superseded behaviour.
- **FR-5**: R5: Every behaviour corrected by this task is asserted by a passing unit check, so the defect cannot return unnoticed.
- **FR-6**: R6: No automated verification of documentation content is introduced or restored, and no such verification is relied on as evidence of correctness; documentation correctness is established by review of the text.
- **FR-7**: R7: Where a failing check guards behaviour this release deliberately removed or replaced — cutting a command's output to a leading or trailing part, handling an owner message or a command outside the daemon's main loop, the removed built-in messaging bot, or a client operation that bypasses the documented daemon operations — the delivered product implements the behaviour the release requires and the check asserts that behaviour, with the complete output of a command still obtainable, including its tail.
- **FR-8**: R8: The corrected behaviour contradicts no recorded owner decision: the daemon's own start, stop and status remain direct command-line operations while every other operation is served by the daemon, an owner message preempts background work after one completed step for any agent, and no command output or observation is cut by a fixed character limit that hides the tail.
- **FR-9**: R9: The unit gate is deterministic: repeated complete runs of the gate, including a run with the checks executed in a different order, yield the same passing result, with no state leaking between checks.
- **FR-10**: R10: The form of the unit gate is unchanged by this task: it runs the same complete set of unit checks, nothing is moved out of it, no exclusion is added, and check progress is still reported as it happens rather than accumulated until the end.

## User Stories

- As the owner of the project I want the engine's unit gate green on the delivered tree of this release so that the release's changes are trusted and the release audit and publication are not blocked by a red gate.
- As a reviewer I want every failing check either corrected in the product or rewritten to guard the behaviour this release requires, so that a green gate proves the release works instead of proving the checks were removed.

## Acceptance Criteria

- **AC-1**: A1: Judged by the repository's own unit gate — the complete gate finishes with every check reported as passed, with no failure, no error and nothing skipped or excluded in place of a failing check.
- **AC-2**: A2: Judged by review — for each check that failed on the delivered tree, the product behaviour it guards now holds, and no failing check was made to pass by rewriting its expectation to match broken behaviour.
- **AC-3**: A3: Judged by review — the unit gate contains at least as many checks as on the delivered tree, and none was deleted, skipped, tolerated as a known failure, excluded or relaxed.
- **AC-4**: A4: Judged by review — for every rewritten check, the check asserts the behaviour the release requires at least as strictly as the check it replaces, and each corrected behaviour is covered by a passing check.
- **AC-5**: A5: Judged by review — no automated verification of documentation content is part of the change set.
- **AC-6**: A6: Judged by review — each behaviour this release deliberately changed is asserted by a passing check and matches the recorded owner decision it comes from, including the complete, tail-reachable output of a command and owner messages handled at a step boundary inside the daemon.
- **AC-7**: A7: Judged by the repository's own unit gate — two complete runs of the gate, the second with the checks executed in a different order, both report every check passed, with no state carried between checks.
- **AC-8**: A8: Judged by review — the declared unit gate is unchanged in form: the same complete set of unit checks is run, nothing was moved out of it, and no exclusion or filter was added.

## Work Packages

### 1. Gate restored to green on the delivered tree
- R1: The engine's complete unit gate passes on the delivered tree: every check ends as passed, with no failure and no error.
- R2: Every unit check that fails on the delivered tree keeps guarding the behaviour it guarded, and the product behaviour is corrected so that the behaviour the check requires holds again.
- A1: Judged by the repository's own unit gate — the complete gate finishes with every check reported as passed, with no failure, no error and nothing skipped or excluded in place of a failing check.
- A2: Judged by review — for each check that failed on the delivered tree, the product behaviour it guards now holds, and no failing check was made to pass by rewriting its expectation to match broken behaviour.

### 2. Checks preserved and superseded premises rewritten
- R3: No existing unit check is deleted, skipped, tolerated as a known failure, excluded from the gate or relaxed in order to make the gate pass.
- R4: Where a failing check's premise was deliberately superseded by this release or by a recorded owner decision, that check is rewritten to guard the behaviour the release requires — at least as strictly as before — instead of being dropped or left asserting the superseded behaviour.
- R5: Every behaviour corrected by this task is asserted by a passing unit check, so the defect cannot return unnoticed.
- A3: Judged by review — the unit gate contains at least as many checks as on the delivered tree, and none was deleted, skipped, tolerated as a known failure, excluded or relaxed.
- A4: Judged by review — for every rewritten check, the check asserts the behaviour the release requires at least as strictly as the check it replaces, and each corrected behaviour is covered by a passing check.

### 3. Corrected behaviour consistent with the release and the recorded decisions
- R6: No automated verification of documentation content is introduced or restored, and no such verification is relied on as evidence of correctness; documentation correctness is established by review of the text.
- R7: Where a failing check guards behaviour this release deliberately removed or replaced — cutting a command's output to a leading or trailing part, handling an owner message or a command outside the daemon's main loop, the removed built-in messaging bot, or a client operation that bypasses the documented daemon operations — the delivered product implements the behaviour the release requires and the check asserts that behaviour, with the complete output of a command still obtainable, including its tail.
- R8: The corrected behaviour contradicts no recorded owner decision: the daemon's own start, stop and status remain direct command-line operations while every other operation is served by the daemon, an owner message preempts background work after one completed step for any agent, and no command output or observation is cut by a fixed character limit that hides the tail.
- A5: Judged by review — no automated verification of documentation content is part of the change set.
- A6: Judged by review — each behaviour this release deliberately changed is asserted by a passing check and matches the recorded owner decision it comes from, including the complete, tail-reachable output of a command and owner messages handled at a step boundary inside the daemon.

### 4. Gate stays deterministic and unchanged in form
- R9: The unit gate is deterministic: repeated complete runs of the gate, including a run with the checks executed in a different order, yield the same passing result, with no state leaking between checks.
- R10: The form of the unit gate is unchanged by this task: it runs the same complete set of unit checks, nothing is moved out of it, no exclusion is added, and check progress is still reported as it happens rather than accumulated until the end.
- A7: Judged by the repository's own unit gate — two complete runs of the gate, the second with the checks executed in a different order, both report every check passed, with no state carried between checks.
- A8: Judged by review — the declared unit gate is unchanged in form: the same complete set of unit checks is run, nothing was moved out of it, and no exclusion or filter was added.

## End-to-end Scope

—

## Scope Boundaries

- Restoring the engine repository's complete unit gate to a passing state on the delivered tree of the current release
- Correcting product behaviour in the engine where a failing unit check guards behaviour the release changed and the product no longer satisfies it
- Rewriting a failing check whose premise was deliberately superseded by this release or by a recorded owner decision, so that it guards the behaviour the release requires at least as strictly
- Keeping every existing unit check: nothing deleted, skipped, tolerated as a known failure or relaxed
- Changing the declared end-to-end verification surface or running it for this task
- Removing, skipping or disabling any failing unit check to obtain a green gate
- Making a check pass by editing it to accept broken behaviour instead of correcting the product
- Returning behaviour this release deliberately removed or replaced: the built-in messaging bot, handling of owner messages or commands outside the daemon's main loop, client operations that bypass the documented daemon operations, cutting a command's output to a leading or trailing part
- Introducing or restoring any automated verification of documentation content
- Changing the form, scope or progress reporting of the unit gate
- Work on the interactive client or on any surface outside the engine's own behaviour
- Re-planning the release, changing its task order or adding new functionality

## Risks

- A green gate could be obtained by skipping, deleting, disabling or relaxing the failing checks; the reviewer must see explicitly that the gate contains at least the previous checks and that none was weakened.
- A failing check may guard behaviour this release deliberately removed — cutting a command's output to a leading or trailing part, handling owner messages or commands outside the daemon's main loop, the removed built-in messaging bot; returning the product to that behaviour would contradict the release's requirements and the recorded owner decisions.
- Conversely, treating an intentional, recorded behaviour change as a broken check and rewriting the check could hide a real regression; the intent of each failing check must be judged against the release's requirements and the recorded owner decisions.
- A check that verifies documentation content might be among the failures; restoring it would contradict the binding rule forbidding automated verification of documentation, so it must not be restored as evidence.
- A flaky or order-dependent check would produce an unstable gate; a passing run must be reproducible across repeats and across a different execution order of the checks.
- Fixing only the first reported failure can leave the gate red on the next check; the whole complete gate must be brought to a green result, not a single part of it.
- The unit gate exercises shared state and records of the daemon; corrections there can affect behaviour proven by the declared end-to-end surface, which this task does not run, so the correction must stay within behaviour the release already requires.

## Open Questions

- None.

## Assumptions

- The unit gate is the repository's own gate; the declared end-to-end surface is separate and this task does not touch it or add it to its own verification.
- The failing checks are discovered by running the complete unit gate on the delivered tree; the specification states the required outcome, not the identity of those checks.
- The failing checks originate in behaviour this release changed — daemon-owned handling of owner messages and commands with step-level preemption, the documented daemon operations, complete command output without hard truncation, and removal of the legacy built-in messaging bot — so the correction is expected in the product rather than in the checks.
- Where a check on the delivered tree asserts behaviour the release deliberately removed or replaced, the release requirement and the recorded owner decision win, and the check is rewritten to guard the new behaviour rather than the product being returned to the removed behaviour.
- The release's recorded requirements and owner decisions are the reference for which behaviour is intended; where they are silent, the product behaviour the check currently guards is the intended one.
- A passing run of the gate is reproducible; a check that passes only sometimes, or only in a fixed order, is itself a defect to fix rather than an acceptable green.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- AGENTS.md
- FORGEL.md

## Revision History

- 1.0.0 — Initial specification: engine unit gate restored to green after the current release, with no check removed, skipped or weakened.
- 1.1.0 — Grouped requirements and acceptance into four cohesive work packages of at most four acceptance criteria each; removed implementation-level wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — Gave every work package a title; restated the documentation rule as a prohibition on automated verification of documentation content.
- 1.3.0 — Removed repository-level wording from constraints and non-goals so they state behaviour only.
