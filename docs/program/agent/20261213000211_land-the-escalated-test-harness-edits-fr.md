# Agent Run: Land the escalated test-harness edits from the bounded-stop and client work

- Task: `20261213000211_land-the-escalated-test-harness-edits-fr`
- Status: `done`
- Repository: `code`
- Steps: 49
- Finished: 2026-12-13T01:10:59+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The two escalated harness edits already exist in some form from the earlier client and bounded-stop work, and mainly need to be brought in on their own terms, completed where incomplete and kept consistent with the suites that exist today.
- The question state the release-audit session check asserts belongs to the structured agent question surface the owner approved earlier: an option list with a free-text answer plus a multi-select variant.
- Both suites are unit-level suites; this change does not touch the surface the real-terminal verification exercises, so the task is proven by the repository's unit gate.
- The bounded limit for waiting is chosen so that a prompt appearance is not delayed noticeably and a missing appearance fails quickly; the exact value is an implementation decision.
- The release-audit session check reaches the same verdicts on the product behaviour as today once it truly waits, so making the wait real adds no product-facing change.
- The bounded limit for the question-state wait is a harness implementation decision and is set to 20 s with a 20 ms poll interval, so a prompt state is read on the first pass and a missing state fails the check at the limit.
- The slash-suite floor of 31 executed checks is the count the suite runs today, recorded in the new check as the number its executed checks may not fall below.
- The two other reads of the engine's question record in the release-audit proof belong to checks the escalation did not touch, so they were left unchanged to keep the suites' outcomes identical.
- Running the whole slash-command suite twice inside one check (reverse order, then its own order) is the evidence for order independence and for repeated execution in one session; it adds about 18 s to that module of the repository gate.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 49
- Estimated input tokens (all calls): 2479979
- Provider input/output tokens: 3326257 / 29905
- Provider cache hit/miss tokens: 3271040 / 55217
- Estimated prompt at the end: 63771 tokens
- State: not needed

## Specification (`docs/program/specs/20261213000211_land-the-escalated-test-harness-edits-fr.md`)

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


## Summary

Landed both escalated harness edits as this task's change and completed them where they were incomplete.

1. Slash-command suite isolation (R-1..R-4). The escalated edit in `tests/test_slash.py` is kept as delivered: `open()` registers `self.end` with `addCleanup`, and `end()` ends the session the way the client does when its owner leaves (join the state read, end the accepted requests, mark the session stopped). Because it is a unittest cleanup it runs on the passing path and on the path where a check fails or aborts partway, and it runs before the temporary home is removed. Nothing in the checks themselves was touched: same checks, same assertions, no skip, no expected failure, no conditional bypass.

2. Release-audit session check (R-5..R-8). The escalated edit added `question_states()` but *replaced* the state assertion with a screen wait, which removed an assertion and reported no observed state. It is now completed: a new module-level `wait_for_question_states(states_of, expected, description, timeout=QUESTION_STATE_WAIT)` polls the engine's question record within a bounded limit (20 s, 20 ms interval), returns the state it actually observed when it matches, and otherwise raises an AssertionError that names the state waited for beside the state observed. The check now waits with it and then keeps its original `assertEqual(observed, ["answered"], ...)` assertion with the same message; every other assertion and verdict of that check is unchanged. A state that is already present is read on the first pass, so a prompt appearance costs no added delay; the engine writes its question record by replacing the file, so polling never reads a half-written record.

3. New evidence in `tests/test_harness_isolation.py` (5 checks):
   - a slash-command check that starts a request against a stand-in engine that answers late and then fails partway still ends what it started (its session has no live request thread, no running state read, `stopped` set, and its temporary home is gone), no thread it started survives, and the check that follows reaches its normal outcome;
   - the whole slash-command suite runs to the same per-check outcomes in reverse order and again in its own order in one session, with no failure, error, skip or expected failure, and no fewer checks than before the change (floor 31);
   - a question state that appears only after a delay is observed and returned, a state already there is taken without a wait, and a state that never appears fails after exactly its bound with both the waited-for and the observed state in the report.

Negative control performed: with `self.addCleanup(self.end)` temporarily removed, the new failing-check isolation check fails with "the failing check left work running" (live request thread plus a session that still counts a request as running), then the edit was restored to its delivered form.

Tests: `python3 -m unittest tests.test_slash tests.test_release_audit_session tests.test_harness_isolation` — 50 checks, all pass (31 slash + 14 release-audit session + 5 new). No product code changed; no client behaviour, question rendering or release behaviour touched; no documentation check added; no end-to-end run added to this task.

## Files Changed

- `tests/test_harness_isolation.py`
- `tests/test_release_audit_session.py`
- `tests/test_slash.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_slash", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_harness_isolation", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_harness_isolation.SlashSuiteIsolationTest.test_a_check_that_fails_partway_ends_what_it_started"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_slash", "tests.test_release_audit_session", "tests.test_harness_isolation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_harness_isolation", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_harness_isolation.SlashSuiteIsolationTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_slash", "tests.test_release_audit_session", "tests.test_harness_isolation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_slash", "tests.test_release_audit_session", "tests.test_harness_isolation"]` → exit 0

## Final Test Output

```
..................................................
----------------------------------------------------------------------
Ran 50 tests in 111.618s

OK

```

## Actions

- bash: git status --porcelain — See which files are modified
- read_file: tests/test_slash.py
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_slash.py
- search_files: def wait_for|def raw|def screen|def wait\(|class TerminalSession @ tests/test_release_audit_session.py
- search_files: questions_state @ tests
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_check_cleanup.py
- read_file: tests/test_slash.py
- search_files: def join_state_reader|def end_requests|def stopped|def wait_for_idle|join_state_reader|end_requests @ forgel_code
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: tests/test_slash.py
- read_file: forgel_code/engine.py
- read_file: tests/stub_engine.py
- read_file: forgel_code/engine.py
- read_file: tests/test_release_audit_session.py
- run: ['python3', '-m', 'unittest', 'tests.test_slash', '-v'] — Check the slash suite passes with the escalated edit and see its runtime
- search_files: self\.worker_thread|self\.worker = |self\.stopped = |self\.state_reader =  @ forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- read_file: forgel_code/interactive.py
- search_files: DELIVERY_QUESTIONS @ tests/delivery_engine.py
- search_files: QUESTIONS @ tests/delivery_engine.py
- read_file: tests/delivery_engine.py
- read_file: tests/delivery_engine.py
- search_files: self\.active = False @ forgel_code/interactive.py
- edit_file: tests/test_release_audit_session.py — Add the bounded, observed wait for the question state the check asserts
- edit_file: tests/test_release_audit_session.py — Placeholder to force exact replacement below
- edit_file: tests/test_release_audit_session.py — Make the check wait for the question state and assert the state it observed
- read_file: tests/test_release_audit_session.py
- read_file: tests/test_release_audit_session.py
- write_file: tests/test_harness_isolation.py — Add the checks proving both harness edits behave as the requirements state
- edit_file: tests/test_harness_isolation.py — Replace a meaningless margin with one that bounds the wait past its limit
- edit_file: tests/test_harness_isolation.py — Use the corrected bound for the never-appearing state
- run: ['python3', '-m', 'unittest', 'tests.test_harness_isolation', '-v'] — Run the new harness checks
- edit_file: tests/test_slash.py — Temporarily disable the escalated cleanup to prove the new checks catch its absence
- run: ['python3', '-m', 'unittest', 'tests.test_harness_isolation.SlashSuiteIsolationTest.test_a_check_that_fails_partway_ends_what_it_started'] — Confirm the isolation check fails when the session cleanup is removed
- edit_file: tests/test_slash.py — Restore the escalated cleanup now that its absence has been proven detected
- edit_file: tests/test_slash.py — Restore the escalated cleanup after the negative control
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words', '-v'] — Run the changed release-audit check against the real installed client
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session'] — Run the whole changed release-audit session module
- read_file: tests/test_release_audit_installed.py
- read_file: tests/test_harness_isolation.py
- run: ['python3', '-m', 'unittest', 'tests.test_slash', 'tests.test_release_audit_session', 'tests.test_harness_isolation'] — Run all changed and added test modules together
- read_file: tests/test_harness_isolation.py
- bash: awk 'length > 88 {printf "%s:%d: %d\n", FILENAME, NR, length}' tests/test_harness_isolation.py — Find lines over the project's wrapping width
- run: ['python3', '-c', "import pathlib\np=pathlib.Path('tests/test_harness_isolation.py')\nfor i,l in enumerate(p.read_text().splitlines(),1):\n    if len(l)>88: print(i,len(l),l)"] — List the lines of the new module longer than the project's width
- edit_file: tests/test_harness_isolation.py — Wrap an over-long line to the project width
- edit_file: tests/test_harness_isolation.py — Wrap an over-long assertion line
- edit_file: tests/test_harness_isolation.py — Wrap an over-long assertion line
- edit_file: tests/test_harness_isolation.py — Wrap an over-long assertion line
- run: ['python3', '-m', 'unittest', 'tests.test_harness_isolation', '-v'] — Re-run the new checks after the formatting edits
- read_file: tests/test_slash.py
- edit_file: tests/test_harness_isolation.py — Prove a failing check also leaves nothing it created for the next check
- run: ['python3', '-m', 'unittest', 'tests.test_harness_isolation.SlashSuiteIsolationTest', '-v'] — Re-run the slash isolation checks after the added assertion
- run: ['python3', '-m', 'unittest', 'tests.test_slash', 'tests.test_release_audit_session', 'tests.test_harness_isolation'] — Final run of the changed and added test modules
