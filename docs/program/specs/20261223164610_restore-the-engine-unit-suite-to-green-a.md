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
| Created | 2026-12-23T20:37:04+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The tree this release delivers leaves the engine's own unit checks red: unit checks that guard behaviour this release deliberately changed — complete command output with a reachable end, owner messages and client commands handled inside the daemon's single main loop, the absence of the legacy built-in bot, and the daemon's direct lifecycle operations with every other client operation served by the daemon — fail or no longer state what the release requires. The release must reach its audit with the complete unit check set green and every existing check intact, so this task restores the delivered tree without removing, skipping or weakening any check.

**Outcome:** On the delivered tree the complete set of the engine's unit checks passes: no unit check fails or errors. Every unit check present before this task is still present and asserts at least as much as before; none is deleted, disabled, skipped, excluded, marked as an expected failure or relaxed, and the declared form of the complete unit check set is unchanged. Each behaviour this release deliberately changed is asserted by a unit check on the delivered tree: where a check fails, the behaviour it guards is corrected in the product and covered by a passing check, or, where the release deliberately superseded that check's premise, the check now asserts the behaviour the release requires at least as strictly as before and would fail again on a regression. Where every unit check already passes on the delivered tree, the task's delivered change is empty — no product change, no rewritten check, no added check. The complete unit check set is the repository's own gate and is run once by the release audit on the delivered tree; this task neither runs it as its own check nor delivers any recorded run result, run log, note or report, and no requirement or acceptance criterion of this task depends on one.

## Product Intent

The engine's unit checks are the repository's record of its behaviour: when the release changes behaviour on purpose, the checks that guard that behaviour must state the new behaviour so the gate stays meaningful. The owner's recorded intent for this release — no hard character truncation of command output with the end reachable to every reading role, daemon-owned handling of user messages and client commands with uptake after one completed step for any agent, the documented daemon interface with a direct-only daemon lifecycle, removal of the legacy built-in bot, one uniform way of reporting test progress in real time, and a liveness check that re-asks a missing verdict and stops the process only after repeated missing answers, identically on both paths — must be the behaviour the unit checks assert, without loosening or deleting any check. Unit checks belong to the repository's own gate and are run once by the release audit (recorded project rules).

## User Experience

Reviewing the task's change set, the owner and the reviewer see either an empty change — when the delivered tree already has every unit check passing — or a change in which the behaviour a failing check guards now matches what the release requires and the check passes without being weakened. On the delivered tree the release audit's single complete unit check run finds no failing or erroring check, so the release can continue to publication with its unit gate meaningful. No check has disappeared, been skipped or been relaxed to get there, and nothing in the change asks anyone to accept a recorded run result as proof.

## Roadmap

—

## Goals

- Make the tree this release delivers pass the engine's complete unit check set without deleting, skipping, excluding or relaxing any check.
- Keep the declared form of the complete unit check set unchanged over every unit check.
- Ensure every behaviour this release deliberately changed is asserted by a unit check on the delivered tree.
- Correct the guarded behaviour in the product where a check fails, or rewrite a check whose premise the release superseded, at least as strictly as before.
- Deliver an empty change when every unit check already passes.
- Keep any changed or added unit check deterministic and independent of check order and of state left by other checks.
- Deliver no recorded unit check run and add no automated verification of documentation content.

## Non-Goals

- Adding new unit checks beyond what asserting the corrected behaviour requires; where every unit check already passes, no check is added.
- Changing the declared form, selection, ordering or scope of the complete unit check set, including any exclusion, filter, skip or expected-failure marking.
- Running the engine's complete unit check set as this task's own check, or delivering a recorded run result, run log, note or report.
- Running, changing, adding or removing any end-to-end scenario or any part of the declared end-to-end set.
- Changing documentation text, or adding an automated check, guard or assertion that reads documentation text.
- Changing behaviour this release did not change, reworking unrelated code, or extending the release beyond its recorded scope.
- Changing the interactive client, or any later release on the roadmap — the SDK, the client on the SDK, the replacement bot, the migration of the daemon interface to a remote network form, and parallel work on several projects inside one daemon.
- Introducing hard limits or retry counters that interrupt the development loop.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | All existing requirements and tasks of the current release stay unchanged; only one requirement is added — remove the hard character truncation of command output. | User decision log D-154 (owner's message replanning the current release with the no-truncation requirement) |
| — | Hard character truncation of command output is removed: full output reaches every reading role — release audit, quality check, coding agent, failure context, reviewer — whole or in accessible parts with access to any part including the end; a failed command keeps its full output as an artifact; the checks assert that the end reaches audit, quality check and context rather than fixing truncation; documentation does not describe truncation as normal; other places cutting the end are checked and fixed. | User decision log D-155 |
| — | All user messages and all client commands are processed inside the daemon's single main loop and the command surface only forwards the call; a user message interrupts background work after one completed step of any agent, and the chat agent decides where to route the request. | User decision log D-140, D-107, D-108, D-109 |
| — | The built-in bot in the engine is legacy and must be removed; it is replaced by a new bot in a separate future repository not created in this release. | User decision log D-136, D-110, D-116 |
| — | A separate documented daemon interface layer is created from the current client–daemon interaction: operations, results, errors, a live event stream, user questions and answers, request interruption and protocol versioning; the daemon's own start, stop and status stay direct operations and every other client operation goes through the daemon. | User decision log D-137, D-138, D-139, D-124, D-127 |
| — | Any test at any stage reports progress in real time through one uniform structured channel; the rule is that the adapter for a test environment is created first, output streams without accumulated buffering, no presets are offered, and the project's own test environment is brought onto that channel. | User decision log D-129, D-130, D-131, D-144, D-145, D-146 |
| — | A model answer without a valid verdict is re-asked until a valid verdict is obtained, while a total absence of a model answer stops the process after five calls without an answer; the behaviour is identical on the command-handling path and the model path. | User decision log D-133, D-134, D-135, D-148, D-149, D-150 |
| — | Automated tests that read documentation files are forbidden; correctness of documentation is established by review of the text. | User decision log D-123, D-143 |
| — | No hard limits or retry counters that interrupt the development loop may be introduced; the engine may be changed where the work requires it. | User decision log D-085, D-100, D-104, D-141 |
| — | Unit checks belong to the repository's own gate, and the release audit runs each repository's unit check set once on the delivered tree. | Recorded project rule on unit tests belonging to the repository gate |

## Functional Requirements

- **FR-1**: The complete set of the repository's unit checks keeps its declared form and still covers the entire set of unit checks; this task adds no exclusion, filter, skip, expected-failure marking or other narrowing of that set.
- **FR-2**: Every unit check present before this task is present on the delivered tree and asserts at least what it asserted before: no check is deleted, disabled, skipped, excluded, marked as an expected failure or relaxed.
- **FR-3**: On the delivered tree no unit check fails or errors.
- **FR-4**: Each behaviour this release deliberately changed is asserted by a unit check on the delivered tree: complete command output delivered whole or in accessible parts with its end reachable to every role that reads it; owner messages and all other client commands handled inside the daemon's single main loop, with a user message taken up after one completed step of any agent and routed by the chat agent; the absence of the legacy built-in bot together with its related configuration, health reporting and deployment wiring; and the daemon's own start, stop and status staying direct operations while every other client operation is served by the daemon.
- **FR-5**: Where a unit check fails on the delivered tree because the behaviour it guards was left out of step with a change this release deliberately made, the behaviour is corrected in the product so the check passes with its assertion unchanged.
- **FR-6**: Where a unit check fails on the delivered tree only because this release deliberately superseded the premise the check was built on, the check is rewritten to assert the behaviour the release requires, at least as strictly as the assertion it replaced, and would fail again if that behaviour regressed.
- **FR-7**: Where every unit check already passes on the delivered tree, the delivered change is empty: no product change, no rewritten check and no added check.
- **FR-8**: Any unit check the task changes or adds is deterministic and independent of the order in which checks run: it establishes the state it needs, does not rely on state left by another check, and leaves no state that changes another check's outcome.
- **FR-9**: No automated check, guard or assertion that reads documentation text is added, kept as part of this work or relied on; correctness of documentation is established by review of the text alone.
- **FR-10**: No part of the delivered change records a unit check run, run log, note or report as the basis of the delivered behaviour; what the delivered tree does is asserted by product behaviour and unit checks alone.

## User Stories

- As the owner, I want the tree this release delivers to pass the engine's complete unit check set with no check removed, skipped or loosened, so that the release audit's single unit run does not fail and no behaviour the release changed is left unasserted.
- As the release auditor, I want to see from the delivered repository state and the change set that every behaviour this release changed is asserted by a unit check and that no check was weakened, so that a green unit gate means the required behaviour holds.
- As a reviewer, I want a task whose delivered tree already has every unit check passing to change nothing, so a green tree is not churned or padded with unnecessary checks.

## Acceptance Criteria

- **AC-1**: Review of the delivered repository state and the task's change set finds the declared complete unit check set unchanged in form and still covering every unit check, with no exclusion, filter, skip or expected-failure marking added.
- **AC-2**: Review finds no existing unit check deleted, disabled, skipped, excluded, marked as an expected failure or relaxed: every check present before this task is present on the delivered tree and asserts at least as much as before.
- **AC-3**: Review finds each behaviour this release deliberately changed asserted by a unit check on the delivered tree: complete command output with its end reachable, owner messages and client commands handled inside the daemon's main loop with uptake after one completed step for any agent, the absence of the legacy built-in bot with its configuration, health reporting and deployment wiring, and the daemon's start, stop and status staying direct while every other client operation is served by the daemon.
- **AC-4**: Review finds that where a unit check failed on the delivered tree, the behaviour it guards was corrected in the product and is covered by a passing unit check, or, where the release deliberately superseded that check's premise, the check now asserts the behaviour the release requires at least as strictly as before and would fail on a regression.
- **AC-5**: Review finds that where every unit check already passed on the delivered tree the delivered change is empty — no product change, no rewritten check and no added check — and that no product change was made for behaviour this release did not change.
- **AC-6**: Review finds every unit check this task changes or adds deterministic and independent of check order and of state left behind by another check, establishing the state it needs and leaving none that changes another check's outcome.
- **AC-7**: Review finds no automated check, guard or assertion reading documentation text anywhere in the delivered change, and no recorded unit check run, run log, note or report used as the basis of the delivered behaviour, with no acceptance of this task resting on one.

## Work Packages

### 1. Restoring the complete unit check set without weakening it
- The complete set of the repository's unit checks keeps its declared form and still covers the entire set of unit checks; this task adds no exclusion, filter, skip, expected-failure marking or other narrowing of that set.
- Every unit check present before this task is present on the delivered tree and asserts at least what it asserted before: no check is deleted, disabled, skipped, excluded, marked as an expected failure or relaxed.
- On the delivered tree no unit check fails or errors.
- Review of the delivered repository state and the task's change set finds the declared complete unit check set unchanged in form and still covering every unit check, with no exclusion, filter, skip or expected-failure marking added.
- Review finds no existing unit check deleted, disabled, skipped, excluded, marked as an expected failure or relaxed: every check present before this task is present on the delivered tree and asserts at least as much as before.

### 2. Asserting the behaviour this release deliberately changed
- Each behaviour this release deliberately changed is asserted by a unit check on the delivered tree: complete command output delivered whole or in accessible parts with its end reachable to every role that reads it; owner messages and all other client commands handled inside the daemon's single main loop, with a user message taken up after one completed step of any agent and routed by the chat agent; the absence of the legacy built-in bot together with its related configuration, health reporting and deployment wiring; and the daemon's own start, stop and status staying direct operations while every other client operation is served by the daemon.
- Where a unit check fails on the delivered tree because the behaviour it guards was left out of step with a change this release deliberately made, the behaviour is corrected in the product so the check passes with its assertion unchanged.
- Where a unit check fails on the delivered tree only because this release deliberately superseded the premise the check was built on, the check is rewritten to assert the behaviour the release requires, at least as strictly as the assertion it replaced, and would fail again if that behaviour regressed.
- No part of the delivered change records a unit check run, run log, note or report as the basis of the delivered behaviour; what the delivered tree does is asserted by product behaviour and unit checks alone.
- Review finds each behaviour this release deliberately changed asserted by a unit check on the delivered tree: complete command output with its end reachable, owner messages and client commands handled inside the daemon's main loop with uptake after one completed step for any agent, the absence of the legacy built-in bot with its configuration, health reporting and deployment wiring, and the daemon's start, stop and status staying direct while every other client operation is served by the daemon.
- Review finds that where a unit check failed on the delivered tree, the behaviour it guards was corrected in the product and is covered by a passing unit check, or, where the release deliberately superseded that check's premise, the check now asserts the behaviour the release requires at least as strictly as before and would fail on a regression.

### 3. Empty delivery where the tree is already green
- Where every unit check already passes on the delivered tree, the delivered change is empty: no product change, no rewritten check and no added check.
- Review finds that where every unit check already passed on the delivered tree the delivered change is empty — no product change, no rewritten check and no added check — and that no product change was made for behaviour this release did not change.

### 4. Soundness of the checks that are changed or added
- Any unit check the task changes or adds is deterministic and independent of the order in which checks run: it establishes the state it needs, does not rely on state left by another check, and leaves no state that changes another check's outcome.
- No automated check, guard or assertion that reads documentation text is added, kept as part of this work or relied on; correctness of documentation is established by review of the text alone.
- Review finds every unit check this task changes or adds deterministic and independent of check order and of state left behind by another check, establishing the state it needs and leaving none that changes another check's outcome.
- Review finds no automated check, guard or assertion reading documentation text anywhere in the delivered change, and no recorded unit check run, run log, note or report used as the basis of the delivered behaviour, with no acceptance of this task resting on one.

## End-to-end Scope

—

## Scope Boundaries

- Restoring passing state of the engine's complete unit check set on the tree this release delivers, by correcting in the product the behaviour a failing unit check guards.
- Rewriting a unit check whose premise this release deliberately superseded so that it asserts the behaviour the release requires, at least as strictly as before.
- Keeping every existing unit check present and at least as strict, and keeping the declared form of the complete unit check set unchanged.
- Ensuring each behaviour this release deliberately changed is asserted by a unit check on the delivered tree.
- Leaving the delivered change empty when every unit check already passes.
- Keeping any unit check the task changes or adds deterministic and independent of the order in which checks run.
- Adding new unit checks beyond what asserting the corrected behaviour requires; where every unit check already passes, no check is added.
- Changing the declared form, selection, ordering or scope of the complete unit check set, including any exclusion, filter, skip or expected-failure marking.
- Running the engine's complete unit check set as this task's own check, or delivering a recorded run result, run log, note or report.
- Running, changing, adding or removing any end-to-end scenario or any part of the declared end-to-end set.
- Changing documentation text, or adding an automated check, guard or assertion that reads documentation text.
- Changing behaviour this release did not change, reworking unrelated code, or extending the release beyond its recorded scope.
- Changing the interactive client, or any later release on the roadmap — the SDK, the client on the SDK, the replacement bot, the migration of the daemon interface to a remote network form, and parallel work on several projects inside one daemon.
- Introducing hard limits or retry counters that interrupt the development loop.

## Risks

- A unit check failing on the delivered tree could stem from a defect outside this release's change; correcting it broadly would exceed this task and the release's scope.
- The required behaviour for a failing check may sit between the check's premise and a recorded decision; resolving it wrongly could drop a guarantee a later audit finds missing.
- Rewriting a superseded check too narrowly could let a regression pass, so the rewritten check must fail again when the required behaviour regresses.
- Because this task records no run, a latent failure surfaces only in the release audit's single complete unit check run, where a failing check is a release defect; the review must therefore judge the delivered repository state carefully.
- The complete unit check set is itself part of what this release delivers; a defect there could make the complete run red independently of the guarded behaviour, and correcting it is in scope only as far as it restores the declared form of that set without narrowing it.
- A reviewer may misread the empty change, required when every check already passes, as work not done.
- Making a changed check deterministic may expose state shared between checks that previously hid the coupling; fixing it must not weaken what either check asserts.

## Open Questions

- None.

## Assumptions

- A unit check that fails on the tree this release delivers guards behaviour the release changed, or rests on a premise the release deliberately superseded.
- Whether the release superseded a check's premise, and what the required behaviour is, is judged by review from the check, the product behaviour and the recorded owner decisions.
- Where every unit check already passes on the delivered tree, an empty delivered change is the correct result and is accepted as such.
- The complete unit check set is executed once by the release audit on the delivered tree; the review of this task judges the delivered repository state and the change set.
- The legacy built-in bot is the built-in messaging bot this release removes; its related configuration, health reporting and deployment wiring are removed with it.
- A unit check changed or added for a corrected behaviour needs nothing outside the product to run.

## Related Documents

- PLAN.md
- docs/engine-behaviour.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification: required the task to run the engine's complete unit check set and deliver two recorded all-passing run results, one of them in a different execution order, with acceptance anchored on the recorded result.
- 2.0.0 — rewritten after the planning review rejected 1.0.0: the outcome is now a property of the delivered tree; the requirement to run the complete unit set as the task's own gate, the recorded run results and the reordered-run deliverable are removed; the complete unit check run is stated as the repository's own gate performed once by the release audit; empty delivery is stated as correct when every check already passes.
- 2.1.0 — requirements and acceptance grouped into cohesive work packages of at most four acceptance criteria; implementation detail (file names, commands, tool and environment names, repository paths) removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; no recorded run or documentation-reading check required anywhere.
- 2.2.0 — each work package now carries an explicit title; content otherwise unchanged from 2.1.0.
