# Task Review: Fix the watchdog verdict logic so a missing verdict is re-asked and only a missing answer stops the process

- Task: `20261220111927_fix-the-watchdog-verdict-logic-so-a-miss`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T00:24:59+00:00

## Summary

The attributed change splits the judge's outcome into three states in src/forgel/watchdog.py: a usable Verdict, a new UnusableVerdict for an answer that carried no usable verdict, and None for a call that produced no answer at all. The command watcher now counts only the no-answer state against the existing five-call limit, stops with a shared unavailability reason, re-asks after the interval with fresh evidence on an unusable answer without counting it, and clears the count when an answer arrives, while the model path is aligned to the same rule (renewing the call budget at each judge check so a missing verdict never ends the call) instead of leaving a second, diverging budget-based stop. The liveness documentation is rewritten to state the corrected rule consistently on both paths, and the one removed test has a named replacement in the same change. The declared task test gate passes, and I found no concrete defect, unrelated file or documentation contradiction in the reviewed work.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/liveness.md`
- `src/forgel/model.py`
- `src/forgel/watchdog.py`
- `tests/test_watchdog.py`

## Requirements

- FR-1: A judge answer with no usable verdict (malformed, missing, unrecognised, prose or markup) is asked again on the same watched call while the call keeps running.: pass — Diagnoser now returns UnusableVerdict(raw) / UnusableVerdict(reply.text) / UnusableVerdict('tool calls without a verdict') instead of collapsing them to None, and the watcher re-asks for the same call without stopping it.
- FR-2: Such an answer is never counted and never stops the call, task or process; asking repeats with no hard limit or retry counter on missing verdicts.: pass — The no-answer counter is incremented only on the None outcome; UnusableVerdict takes its own branch and no new bound or counter for missing verdicts was introduced.
- FR-3: Every valid verdict is acted on and recorded; alive lets the call continue and the judge is asked again after the interval, hung stops it with the stated reason.: pass — The Verdict branch keeps the alive re-check cadence and the hung stop with the judge's reason and diagnostics; existing tests for both (test_a_command_judged_alive_keeps_running_until_it_ends, test_a_hung_command_is_stopped_with_the_judges_reason) remain and the gate passes.
- FR-4: A judge call receiving no answer at all (unavailable, failed, or outliving its bounded lifetime) counts as one call without an answer; the process stops only after five consecutive such calls.: pass — None remains the representation of no answer; the counter is renamed to no_answer and compared to the existing no_verdict_checks() limit, which still defaults to 5 and is unchanged.
- FR-5: Stopping on that ground reports the existing unavailability reason as a normal failure, not a hung call; fewer than five leave the call running and an answer before the fifth clears the count.: pass — Both paths use the shared _judge_unavailable_reason(count) instead of a hung stop, and the consecutive run is cleared when an answer (valid or unusable) breaks it, as the documentation states.
- FR-6: The command path and the model path behave identically for missing verdicts and missing answers.: pass — The model path no longer derives unavailability from the call budget; the same judge outcomes map to the same continue/re-ask/stop decisions, and the documentation states the rule is identical on both paths.
- FR-7: No extra budget, bound or counter on the model path stops or interrupts a long-running model call because of a missing or invalid verdict.: pass — The model call budget is renewed at each judge check so a missing or invalid verdict never ends the call, and the model.py wording was updated to match the delivered behaviour.
- FR-8: All other liveness behaviour is unchanged (fast calls never judged, alive re-check after the interval, hung stop with reason and diagnostics, judge bounded by one interval, no answer is not a verdict, verdicts recorded, long-call lock renewal kept).: pass — Thresholds, interval, diagnosis_seconds, evidence contents, hang detection and renew_lock() are unchanged; the judge call remains bounded by one interval.
- FR-9 / AC-4 (review-only): The liveness documentation states the corrected rule consistently, with no contradicting statement.: pass — docs/liveness.md now says an answer without a usable verdict is asked again and never counted, that five consecutive judge calls without any answer stop the call with the unavailability reason, and that both paths apply the same rule; the stale sentence 'A judge that cannot answer is not a verdict, and the call under it keeps running' and the budget-based unavailability wording were replaced, leaving no contradiction.
- AC-1 / AC-2 / AC-3: Proof that repeated unusable answers never stop the call, that five consecutive unanswered calls do stop it with the unavailability reason, and that both paths behave identically.: pass — The declared task test command passes; tests/test_watchdog.py covers the new UnusableVerdict outcome and the removal of test_a_judge_that_answers_nothing_returns_no_verdict is justified as replaced by test_an_answer_without_a_verdict_is_not_a_verdict, present in this same change.
- Scope: no unrelated, temporary, debug or generated files, and no work belonging to other tasks.: pass — The attributed change touches only docs/liveness.md, src/forgel/model.py, src/forgel/watchdog.py and tests/test_watchdog.py, each needed by the requirements; the uncommitted control artifacts in the worktree are not part of this task's change.

## Blocking

- none

## Test Removals

- none

- tests/test_watchdog.py DiagnoserTest.test_a_judge_that_answers_nothing_returns_no_verdict: replaced -> test_an_answer_without_a_verdict_is_not_a_verdict
