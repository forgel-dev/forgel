# Task Spec: Land the escalated test-harness edits from the bounded-stop and client work

## Document Information

| Field | Value |
|-------|-------|
| Feature | Land the escalated test-harness edits from the bounded-stop and client work |
| Project | — |
| Task | `20261213000211_land-the-escalated-test-harness-edits-fr` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T00:02:11+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Two harness edits from earlier client and bounded-stop work were left escalated instead of delivered. The slash-command suite starts work it never releases, so a result can be affected by what a previous check left behind and depends on execution order. The release-audit session check asserts a question state without waiting for that state to exist, so it can assert on something it never observed. Because both edits were escalated, they belong to no task and the suites stay order-dependent and timing-dependent.

**Outcome:** The slash-command suite releases everything it starts, so its results are the same in any order and nothing it started outlives it, including when a check fails partway. The release-audit session check waits, within a bounded limit, until the question state it asserts is actually present, asserts on the state it observed, and fails with a clear report of what it waited for and what it saw when that state never appears. Both suites keep the same outcomes, the same executed checks and the same assertion strength, with nothing removed, skipped or relaxed. The previously escalated harness edits are part of the repository as reviewed change.

## Product Intent

Forgel Code is the interactive terminal client over the engine, and its release work is only as trustworthy as the verification behind it. A harness that leaks state between checks, or a check that assumes a state has appeared, produces results nobody can rely on: they fail for reasons unrelated to the product and pass without ever observing the behaviour they claim to prove. This task makes the two suites honest about what they start and what they observe, without weakening what they prove.

## User Experience

The owner and the reviewer see the same results on every run and in any order, with no intermittent failure caused by a predecessor check. A check that depends on the owner's answers never reports a verdict about a question state it never saw; when that state genuinely does not appear, the failure says plainly what was expected and what was observed, instead of hanging or passing quietly.

## Roadmap

—

## Goals

- The slash-command suite leaves nothing behind for the following check and produces the same outcomes in any order.
- The release-audit session check asserts the question state it actually observed, waiting for it within a bounded limit and failing with a clear report when it never arrives.
- Both suites keep their present outcomes, executed checks and assertion strength.
- The previously escalated harness edits become part of the repository as reviewed change.

## Non-Goals

- Changing any behaviour the owner sees in the terminal
- Changing the shape, wording or rendering of the structured question surface
- Removing, skipping, loosening or conditionally bypassing any existing check or assertion
- Repairing unrelated flaky or failing checks that are not part of these two suites
- Adding any automated check that reads a documentation file
- Changing how releases are audited, versioned or published
- Adding an end-to-end run to this task's own verification
- Reworking the escalated unrelated product changes from earlier work

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051, project user decision log |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-020, project user decision log |
| — | Tests that read documentation text are forbidden; correctness of documentation is judged by reading it. | D-023, project user decision log |
| — | A universal agent question mechanism exists: options plus a free-text answer, several questions as a list, access granted only to agents that need it; Forgel Code renders it as options with choose-or-type-your-own, and a multi-select variant with checkboxes and free text. | D-044, D-045, D-046, project user decision log |
| — | Review is the last stage: a task whose independent review passes is done. | D-120, project user decision log |
| — | Escalated files are routed, never parked: a file outside a task's change set goes to the task whose recorded change set owns it, and a file no task owns reaches the controlling agent. | D-114, project user decision log |

## Functional Requirements

- **FR-1**: [Slash-command suite isolation — R-1] Each slash-command check releases everything it starts before it ends, so nothing it started is still running afterwards and nothing it created can be observed by the check that follows.
- **FR-2**: [Slash-command suite isolation — R-2] The slash-command suite produces the same per-check outcomes when its checks run in a different order and when the surrounding suite is executed repeatedly in one session; no check depends on a predecessor and none leaves state for a successor.
- **FR-3**: [Slash-command suite isolation — R-3] Releasing what a check started also happens when that check fails or aborts partway, so a failing check cannot change the result of the checks after it.
- **FR-4**: [Slash-command suite isolation — R-4] The slash-command suite keeps its present coverage and assertion strength: every check that runs today still runs, and no assertion is deleted, loosened, made conditional, declared as an expected failure or skipped.
- **FR-5**: [Release-audit session check — R-5] The release-audit session check waits until the question state it asserts is actually present, within a bounded limit, and then asserts on the state it observed rather than on a state it assumed had appeared.
- **FR-6**: [Release-audit session check — R-6] If the expected question state does not appear within the bounded limit, the check fails, and its report names the state that was waited for together with the state that was observed instead; it neither passes quietly nor waits without end.
- **FR-7**: [Release-audit session check — R-7] The waiting neither replaces nor weakens any other assertion of that check, and the verdicts it reaches on the product behaviour stay the same as they are today.
- **FR-8**: [Release-audit session check — R-8] The waiting stays bounded in time: when the question state appears promptly the check finishes without added visible delay, and when it never appears the check ends at the limit with a failure.
- **FR-9**: [Delivering the escalated harness edits — R-9] The harness edits escalated from the earlier client and bounded-stop work are delivered as part of this task's change and are present in the repository afterwards; no part of them stays pending, unowned or attributed to another task.
- **FR-10**: [Delivering the escalated harness edits — R-10] Both suites keep the same outcomes as before the change: the same checks run and reach the same results, and no new failure appears in either of them.
- **FR-11**: [Delivering the escalated harness edits — R-11] The whole repository suite still passes with the changed harnesses and runs no fewer checks than it does today.

## User Stories

- As the owner, I want the slash-command suite to release what it starts so that a result never depends on which check ran before it.
- As the owner, I want the release-audit session check to wait for the question state it asserts so that its verdict reflects what actually happened.
- As the owner, I want a missing question state to fail the check loudly with what was expected and what was seen so that a real regression is never reported as a pass.
- As the reviewer, I want the escalated harness edits delivered as their own reviewed change so that no harness edit stays parked outside the repository.

## Acceptance Criteria

- **AC-1**: [Slash-command suite isolation — AC-1] Running the slash-command checks in an order different from the one used today yields the same per-check outcomes as that order does — judged by the repository test gate.
- **AC-2**: [Slash-command suite isolation — AC-2] After the last slash-command check ends, nothing it started is still running and nothing it created is visible to the following check — judged by the repository test gate.
- **AC-3**: [Slash-command suite isolation — AC-3] A slash-command check that fails or aborts partway still releases everything it started, and the checks that follow it produce their normal outcomes — judged by the repository test gate.
- **AC-4**: [Slash-command suite isolation — AC-4] The number of executed slash-command checks and the set of their assertions are not smaller than before the change, and no check carries a skip, an expected failure or a conditional bypass it did not carry before — judged by the repository test gate and by review.
- **AC-5**: [Release-audit session check — AC-5] When the question state appears only after a delay, the check observes it and reaches the same verdict it reaches today instead of failing or skipping — judged by the repository test gate.
- **AC-6**: [Release-audit session check — AC-6] When the question state never appears, the check fails within its bounded limit and reports the state it waited for together with the state it observed — judged by the repository test gate.
- **AC-7**: [Release-audit session check — AC-7] The other assertions and verdicts of that check are unchanged, and none of them was removed or eased — judged by review.
- **AC-8**: [Release-audit session check — AC-8] Both outcomes of the check end on their own: the run in which the state appears promptly and the run in which it never appears each terminates without an unbounded wait — judged by the repository test gate.
- **AC-9**: [Delivering the escalated harness edits — AC-9] The previously escalated harness edits are present in the repository as part of this task's change, and no part of them remains pending or assigned to another task — judged by review.
- **AC-10**: [Delivering the escalated harness edits — AC-10] The whole repository suite passes with the changed harnesses, runs no fewer checks than before, and no check was removed, skipped or relaxed — judged by the repository test gate and by review.

## Work Packages

### 1. Slash-command suite releases what it starts and stays order-independent
- [Slash-command suite isolation — R-1] Each slash-command check releases everything it starts before it ends, so nothing it started is still running afterwards and nothing it created can be observed by the check that follows.
- [Slash-command suite isolation — R-2] The slash-command suite produces the same per-check outcomes when its checks run in a different order and when the surrounding suite is executed repeatedly in one session; no check depends on a predecessor and none leaves state for a successor.
- [Slash-command suite isolation — R-3] Releasing what a check started also happens when that check fails or aborts partway, so a failing check cannot change the result of the checks after it.
- [Slash-command suite isolation — R-4] The slash-command suite keeps its present coverage and assertion strength: every check that runs today still runs, and no assertion is deleted, loosened, made conditional, declared as an expected failure or skipped.
- [Slash-command suite isolation — AC-1] Running the slash-command checks in an order different from the one used today yields the same per-check outcomes as that order does — judged by the repository test gate.
- [Slash-command suite isolation — AC-2] After the last slash-command check ends, nothing it started is still running and nothing it created is visible to the following check — judged by the repository test gate.
- [Slash-command suite isolation — AC-3] A slash-command check that fails or aborts partway still releases everything it started, and the checks that follow it produce their normal outcomes — judged by the repository test gate.
- [Slash-command suite isolation — AC-4] The number of executed slash-command checks and the set of their assertions are not smaller than before the change, and no check carries a skip, an expected failure or a conditional bypass it did not carry before — judged by the repository test gate and by review.

### 2. Release-audit session check waits for and asserts the observed question state
- [Release-audit session check — R-5] The release-audit session check waits until the question state it asserts is actually present, within a bounded limit, and then asserts on the state it observed rather than on a state it assumed had appeared.
- [Release-audit session check — R-6] If the expected question state does not appear within the bounded limit, the check fails, and its report names the state that was waited for together with the state that was observed instead; it neither passes quietly nor waits without end.
- [Release-audit session check — R-7] The waiting neither replaces nor weakens any other assertion of that check, and the verdicts it reaches on the product behaviour stay the same as they are today.
- [Release-audit session check — R-8] The waiting stays bounded in time: when the question state appears promptly the check finishes without added visible delay, and when it never appears the check ends at the limit with a failure.
- [Release-audit session check — AC-5] When the question state appears only after a delay, the check observes it and reaches the same verdict it reaches today instead of failing or skipping — judged by the repository test gate.
- [Release-audit session check — AC-6] When the question state never appears, the check fails within its bounded limit and reports the state it waited for together with the state it observed — judged by the repository test gate.
- [Release-audit session check — AC-7] The other assertions and verdicts of that check are unchanged, and none of them was removed or eased — judged by review.
- [Release-audit session check — AC-8] Both outcomes of the check end on their own: the run in which the state appears promptly and the run in which it never appears each terminates without an unbounded wait — judged by the repository test gate.

### 3. Escalated harness edits delivered with unchanged outcomes and coverage
- [Delivering the escalated harness edits — R-9] The harness edits escalated from the earlier client and bounded-stop work are delivered as part of this task's change and are present in the repository afterwards; no part of them stays pending, unowned or attributed to another task.
- [Delivering the escalated harness edits — R-10] Both suites keep the same outcomes as before the change: the same checks run and reach the same results, and no new failure appears in either of them.
- [Delivering the escalated harness edits — R-11] The whole repository suite still passes with the changed harnesses and runs no fewer checks than it does today.
- [Delivering the escalated harness edits — AC-9] The previously escalated harness edits are present in the repository as part of this task's change, and no part of them remains pending or assigned to another task — judged by review.
- [Delivering the escalated harness edits — AC-10] The whole repository suite passes with the changed harnesses, runs no fewer checks than before, and no check was removed, skipped or relaxed — judged by the repository test gate and by review.

## End-to-end Scope

—

## Scope Boundaries

- Releasing everything the slash-command suite starts, on the success path and on the failure path
- Making the slash-command suite independent of execution order and of anything a previous check left behind
- Waiting, within a bounded limit, for the question state the release-audit session check asserts, and asserting on the observed state
- Failing the release-audit session check with a clear report when the expected question state never arrives
- Delivering the previously escalated harness edits as part of this task's change
- Keeping both suites' outcomes, executed checks and assertion strength exactly as they are today
- Changing any behaviour the owner sees in the terminal
- Changing the shape, wording or rendering of the structured question surface
- Removing, skipping, loosening or conditionally bypassing any existing check or assertion
- Repairing unrelated flaky or failing checks that are not part of these two suites
- Adding any automated check that reads a documentation file
- Changing how releases are audited, versioned or published
- Adding an end-to-end run to this task's own verification
- Reworking the escalated unrelated product changes from earlier work

## Risks

- Releasing what a check started can itself introduce intermittency if it interferes with the behaviour under test, which would contradict the requirement that outcomes stay the same.
- A fixed delay instead of an observed wait would slow every run and would still not prove that the asserted state existed.
- A wait that treats any observed state as success could hide a genuine product defect the check exists to catch.
- The escalated edits may contain more than the two described behaviours, so any extra part must be examined on its own terms to keep outcomes unchanged.
- Making the slash-command suite order-independent may reveal a real ordering dependency in the product rather than in the harness; if so, the finding must be reported instead of hidden by reordering.
- The release-audit session check may pass today only because it asserts early; once it truly waits, a product-side delay could turn it red, and that is a product finding to report, not a harness change to smooth over.

## Open Questions

- None.

## Assumptions

- The two escalated harness edits already exist in some form from the earlier client and bounded-stop work, and mainly need to be brought in on their own terms, completed where incomplete and kept consistent with the suites that exist today.
- The question state the release-audit session check asserts belongs to the structured agent question surface the owner approved earlier: an option list with a free-text answer plus a multi-select variant.
- Both suites are unit-level suites; this change does not touch the surface the real-terminal verification exercises, so the task is proven by the repository's unit gate.
- The bounded limit for waiting is chosen so that a prompt appearance is not delayed noticeably and a missing appearance fails quickly; the exact value is an implementation decision.
- The release-audit session check reaches the same verdicts on the product behaviour as today once it truly waits, so making the wait real adds no product-facing change.

## Related Documents

- AGENTS.md
- FORGEL.md
- README.md
- CHANGELOG.md

## Revision History

- 1.0.2 — gave every work package an explicit title and kept the grouping of requirements and acceptance into three cohesive packages of at most four acceptance criteria each.
- 1.0.1 — regrouped the requirements and acceptance into three cohesive work packages, removed implementation-level wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions, and excluded documentation checks through the non-goals instead of a constraint.
- 1.0.0 — initial specification of the task 'Land the escalated test-harness edits from the bounded-stop and client work' for the client repository.
