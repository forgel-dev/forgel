# Agent Run: Make the client's question-state wait deterministic when the state file is empty or not yet written

- Task: `20261219230839_make-the-client-s-question-state-wait-de`
- Status: `done`
- Repository: `code`
- Steps: 13
- Finished: 2026-12-19T23:10:32+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The wait already has a time limit; determinism is achieved by re-reading within it rather than by lengthening it.
- An empty recorded state and an absent one are both treated as 'no state yet' by the wait.
- The delayed-arrival case is exercised by a state that becomes available after the wait has already begun, following an empty or absent first reading.
- The delayed-arrival case belongs to the client's own verification checks, since the behaviour under change lives there and the product's end-to-end surface is untouched.
- The timeout message itself is sufficient to identify both the awaited and the observed state; no new reporting channel is introduced.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 13
- Estimated input tokens (all calls): 405830
- Provider input/output tokens: 471185 / 5897
- Provider cache hit/miss tokens: 445056 / 26129
- Estimated prompt at the end: 35157 tokens
- State: not needed

## Specification (`docs/program/specs/20261219230839_make-the-client-s-question-state-wait-de.md`)

# Task Spec: Make the client's question-state wait deterministic when the state file is empty or not yet written

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the client's question-state wait deterministic when the state file is empty or not yet written |
| Project | — |
| Task | `20261219230839_make-the-client-s-question-state-wait-de` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-19T23:08:39+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Waiting for a recorded question to reach an expected state in the client's installation and release verification is not deterministic: when the recorded state is empty or not yet written at the first read, the wait treats that first reading as final. A state that arrives after a delay is therefore missed, causing a false failure, while a genuine timeout does not say clearly which state was awaited and which one was observed.

**Outcome:** The wait for a recorded question's state is deterministic: an empty or not-yet-written reading at the start is re-read until the expected state appears within the time limit; a state that does not arrive in time fails with a clear statement naming the awaited state beside the observed one; a state arriving after a delay is observed and reported as success; and the client's checks pass in full, including the delayed-arrival case.

## Product Intent

Installation and release verification of the client must judge question-state transitions on the state that actually arrives rather than on the first partial reading, so results are reproducible and a real timeout is diagnosable from its message alone.

## User Experience

A maintainer running the client's installation and release verification sees a delayed question state be picked up and pass instead of failing spuriously; when the expected state genuinely never arrives, the failure names the awaited state next to the state that was observed, so the cause is readable immediately.

## Roadmap

—

## Goals

- Make the wait for a recorded question's state deterministic when the recording is empty or not yet written.
- Make a genuine timeout diagnosable by naming the awaited state beside the observed one.
- Ensure a question state arriving after a delay is observed and reported as success.

## Non-Goals

- Changing Forgel Code's terminal-visible behaviour
- Changing the engine, the daemon or the question mechanism itself
- Introducing new recorded question states or a different waiting time limit
- Changing installation, packaging or release procedure
- Documentation-only edits to installation or release instructions
- Adding or changing product end-to-end scenarios

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-122: Verification outcomes are binding as deterministic and reliably verifiable, and state is reset between scenarios so run order cannot affect the outcome. | User decision log, D-122. |
| — | D-119: Forgel Code lives in its own public repository and is a thin client that imports nothing from the engine; client work stays in that repository. | User decision log, D-119. |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-123. |

## Functional Requirements

- **FR-1**: Waiting for a recorded question to reach an expected state re-reads the recorded state while it is empty or not yet written, and continues until the expected state appears or the wait's time limit elapses, instead of concluding from the first reading.
- **FR-2**: When the expected recorded state does not appear within the wait's time limit, the wait ends in failure rather than hanging indefinitely or reporting success.
- **FR-3**: A timed-out wait reports clearly the state that was waited for beside the state that was actually observed, so the two can be told apart from the message alone.
- **FR-4**: A question state recorded after the wait has begun, following an empty or absent first reading, is observed by the wait and treated as success once it appears within the time limit.
- **FR-5**: The client's verification retains every existing check of installation and release behaviour without removing, skipping or loosening any, and covers the case of a question state arriving after a delay.

## User Stories

- As a maintainer running the client's verification, I want the wait for a recorded question's state to keep reading past an empty or not-yet-written recording so that a state arriving after a delay is observed instead of failing spuriously.
- As a maintainer diagnosing a verification failure, I want the timeout message to name the awaited state beside the state that was observed so that I can see immediately what the recording held.

## Acceptance Criteria

- **AC-1**: A wait started while the recorded question state is empty or not yet written keeps reading and succeeds once the expected state appears within the time limit.
- **AC-2**: A wait whose expected state never appears ends in failure at the time limit, neither hanging past it nor reporting early success on the empty or missing reading.
- **AC-3**: The failure from a timed-out wait names the awaited state and the observed state together, and they are distinguishable in the message.
- **AC-4**: A question state that arrives after the first reading is observed by the wait.
- **AC-5**: The client's checks pass in full, including the delayed-arrival case, and no existing check of the verification behaviour is removed, skipped or loosened.

## Work Packages

### 1. Deterministic observation of an empty or delayed recorded question state
- Waiting for a recorded question to reach an expected state re-reads the recorded state while it is empty or not yet written, and continues until the expected state appears or the wait's time limit elapses, instead of concluding from the first reading.
- When the expected recorded state does not appear within the wait's time limit, the wait ends in failure rather than hanging indefinitely or reporting success.
- A question state recorded after the wait has begun, following an empty or absent first reading, is observed by the wait and treated as success once it appears within the time limit.
- A wait started while the recorded question state is empty or not yet written keeps reading and succeeds once the expected state appears within the time limit.
- A wait whose expected state never appears ends in failure at the time limit, neither hanging past it nor reporting early success on the empty or missing reading.
- A question state that arrives after the first reading is observed by the wait.

### 2. Diagnosable timeout statement naming awaited and observed states
- A timed-out wait reports clearly the state that was waited for beside the state that was actually observed, so the two can be told apart from the message alone.
- The failure from a timed-out wait names the awaited state and the observed state together, and they are distinguishable in the message.

### 3. Existing client verification checks kept in force and passing
- The client's verification retains every existing check of installation and release behaviour without removing, skipping or loosening any, and covers the case of a question state arriving after a delay.
- The client's checks pass in full, including the delayed-arrival case, and no existing check of the verification behaviour is removed, skipped or loosened.

## End-to-end Scope

—

## Scope Boundaries

- Waiting for a recorded question to reach an expected state during client installation and release verification
- Repeated observation of an empty or not-yet-written recorded state within the existing time limit
- Failure reporting when the expected state does not arrive in time
- Observing a question state recorded after a delay
- Keeping the client's existing verification checks in force and passing
- Changing Forgel Code's terminal-visible behaviour
- Changing the engine, the daemon or the question mechanism itself
- Introducing new recorded question states or a different waiting time limit
- Changing installation, packaging or release procedure
- Documentation-only edits to installation or release instructions
- Adding or changing product end-to-end scenarios

## Risks

- A delayed-arrival case that sets up the state before the wait starts, or that relies on fixed pauses instead of the bounded condition, would pass without exercising the defect.
- Re-reading without an explicit end condition could replace a false failure with an unbounded wait.
- Reading from a stale or cached snapshot could keep missing a record that becomes available later.
- A race between the state becoming available and the final timeout decision could make the behaviour flaky rather than deterministic.
- Treating an empty or missing initial reading as a failure on some paths would leave the reported defect only partially fixed.

## Open Questions

- None.

## Assumptions

- The wait already has a time limit; determinism is achieved by re-reading within it rather than by lengthening it.
- An empty recorded state and an absent one are both treated as 'no state yet' by the wait.
- The delayed-arrival case is exercised by a state that becomes available after the wait has already begun, following an empty or absent first reading.
- The delayed-arrival case belongs to the client's own verification checks, since the behaviour under change lives there and the product's end-to-end surface is untouched.
- The timeout message itself is sufficient to identify both the awaited and the observed state; no new reporting channel is introduced.

## Related Documents

- AGENTS.md
- FORGEL.md
- docs/engine-contract.md

## Revision History

- 1.0.0 - Initial specification: deterministic wait for a recorded question's state when the recording is empty or not yet written, diagnostic timeout naming awaited and observed states, delayed arrival observed, existing client checks kept in force.


## Summary

Made the client's question-state wait deterministic when the recorded state file is empty or not yet written. The wait in the release-audit session harness now re-reads the state within its existing bound on read errors (absent or empty file), returns as soon as the expected state is read, and decides timeout only after a fresh read so a state arriving at the limit is still observed. The timeout failure names the awaited and observed states. Added unit coverage for empty and not-yet-written first reads (delayed arrival observed as success) and for the timeout path with an empty or missing file, while keeping every existing installation and release verification check unchanged and passing. Verified with tests.test_harness_isolation (8 tests) and the three affected WholeSessionProofTest checks in tests.test_release_audit_session (3 tests), all passing.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `tests/test_harness_isolation.py`
- `tests/test_release_audit_session.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_harness_isolation", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_harness_isolation"]` → exit 0

## Final Test Output

```
........
----------------------------------------------------------------------
Ran 8 tests in 23.628s

OK

```

## Actions

- read_file: tests/test_release_audit_session.py — Inspect the current wait_for_question_states implementation and its docstring
- read_file: tests/test_harness_isolation.py — Inspect the question-state wait tests
- read_file: tests/test_harness_isolation.py — Read the remainder of the question-state wait tests
- search_files: wait_for_question_states|question_states @ tests — Find all uses of the question-state wait helper and state fixture
- read_file: tests/test_harness_isolation.py — Inspect the top of the test module including imports and constants
- read_file: tests/test_release_audit_session.py — Inspect the question_states fixture used by checks
- read_file: tests/test_release_audit_session.py — Inspect the third use of the wait helper
- search_files: questions.json|question.*state|QUESTION_STATE @ tests — Check whether installation verification has another question-state wait to fix
- search_files: def wait_for|monotonic\(\).*deadline|while .*monotonic @ tests/test_install_fresh_shell_answer.py — Check install verification wait logic for question states
- search_files: deadline|timeout|monotonic @ tests test_install*.py — Check installation tests for bounded waits mentioning question states
- edit_file: tests/test_release_audit_session.py — Read before each timeout decision so a state arriving at the limit is still observed
- edit_file: tests/test_harness_isolation.py — Cover the timeout path when the state file is empty or not yet written
- run: ['python3', '-m', 'unittest', 'tests.test_harness_isolation', '-v'] — Run the changed unit tests for the question-state wait
- search_files: class InstalledCase|class WholeSessionProofTest|def setUpClass|skipUnless|FORGEL_REAL|@unittest @ tests/test_release_audit_session.py — Check how the whole-session checks are gated and how long they may take
- read_file: tests/test_release_audit_session.py — Inspect the installed-case base and class gate
- search_files: InstalledCase|SKIP|skip @ tests/test_release_audit_session.py — Locate InstalledCase definition and skip logic
- search_files:     def test_ @ tests/test_release_audit_session.py — List the checks in the release-audit session module
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once', 'tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words', '-v'] — Run the release-audit session checks that now use the bounded question-state wait
