# Task Review: Make the client's question-state wait deterministic when the state file is empty or not yet written

- Task: `20261219230839_make-the-client-s-question-state-wait-de`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-19T23:11:33+00:00

## Summary

The change makes the client's verification wait deterministic: `wait_for_question_states` no longer concludes from a first reading, it re-reads within the unchanged time limit, treats a missing or empty/unparsable state file as 'no state yet' (observed stays `None`), returns as soon as the expected states appear, and raises at the deadline with both the awaited and the observed state named. The two whole-session checks that previously read the question state once now go through the same bounded wait, and new checks cover an empty first read, a not-yet-written file, and a bounded, diagnosable timeout on empty or missing state. No check was removed, skipped or loosened; the default time limit and public behaviour of Forgel Code are untouched.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `tests/test_harness_isolation.py`
- `tests/test_release_audit_session.py`

## Requirements

- FR-1: Waiting for a recorded question state re-reads while empty or not yet written until the expected state appears or the time limit elapses: pass — The loop catches OSError (file not yet written) and ValueError (empty/partial JSON) from `states_of()` and keeps polling until the expected states are observed or the deadline passes.
- FR-2: A wait whose expected state never appears ends in failure at the time limit, not hanging and not reporting early success: pass — `observed` starts as None, so an empty or missing reading can never equal the expected list; the deadline check raises AssertionError immediately at the limit.
- FR-3: The timeout message names the awaited state beside the observed state, distinguishable from the message alone: pass — The AssertionError text carries both `expected` and `observed` with distinct labels; when nothing could be read, the observed state is reported as None rather than being omitted.
- FR-4: A question state recorded after the wait begins, following an empty or absent first reading, is observed and treated as success: pass — Delayed arrival is exercised by timer-driven timing in the new checks; the polling loop picks up the state as soon as it becomes readable within the limit.
- FR-5: Every existing check of installation and release behaviour is retained without removal, skipping or loosening, and delayed arrival is covered: pass — No tests were removed (QA reports none) and no existing assertions were weakened; the two whole-session sites now wait for the same exact list before asserting it. New checks cover empty first read, not-yet-written file and the bounded empty/missing timeout.
- AC-1: A wait started on an empty or missing state succeeds once the expected state appears in time: pass — Covered by `test_the_state_is_observed_when_the_file_is_empty_at_first_read` and `..._not_yet_written`.
- AC-2: A wait whose state never appears fails at the time limit without early success or hanging: pass — Covered by the new empty/missing timeout check asserting elapsed >= bound and < bound + PAST_THE_LIMIT, beside the retained pending-state timeout check.
- AC-3: Timed-out failure names awaited and observed state distinguishably: pass — Both the existing `['pending']` case and the new empty/missing case assert the awaited and observed values appear in the exception text.
- AC-4: A state arriving after the first reading is observed: pass — The polling loop re-reads on the interval; delayed state tests pass.
- AC-5: Client checks pass in full with no verification check removed, skipped or loosened: pass — QA passed the task test command; the diff only adds checks and routes two existing checks through the same exact-state wait.
- Constraint: Existing time limit preserved; only observation within it changes: pass — `QUESTION_STATE_WAIT` and the `timeout` default are unchanged; the deadline computation is identical.
- Constraint: Terminal-visible behaviour, engine, daemon and question mechanism unchanged; no doc-reading tests added: pass — Only the client's test-side wait helper and its checks are touched.

## Blocking

- none

## Test Removals

- none


