# Task Review: Fix the watchdog verdict logic so a missing verdict is re-asked and only a missing answer stops the process

- Task: `20261220111927_fix-the-watchdog-verdict-logic-so-a-miss`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-20T14:11:58+00:00

## Summary

The attributed change implements the corrected watchdog rule consistently: an answer without a usable verdict is now a distinct outcome (a new UnusableVerdict result from the diagnoser, including the tool-call path that exhausts its rounds without a verdict and the plain-text path that returns unparseable prose or markup), which the watched call asks again on immediately without being counted, while only a judge call that produced no answer at all increments the counter and stops the call after five consecutive such calls with a shared, model-unavailable reason. The command path uses the counter for no-answer results only, resets it on a usable verdict, keeps the judge's own call bounded by one interval, renews the runtime lock before each ask, and re-asks without waiting a full interval while the watched process is polled so a fast exit during re-asking is still noticed; the model path uses the same shared reason and keeps the call's budget alive at each judge check so no second, divergent stopping condition remains for missing verdicts. docs/liveness.md is updated to state the re-ask rule, the five-consecutive-no-answer stop, the identical behaviour of both paths and the corrected model budget wording, with the stale 'only the absence of any verdict for the whole budget' statement replaced; the model.py and watchdog.py docstrings and comments match the new behaviour and nothing outside the requirements (no new limit, no change to the threshold, interval, evidence, declared judge actions or general availability handling) was touched. The single test replacement (a judge that answers nothing returning no verdict) is properly justified as a behaviour change and the named replacement is present in the change. No unrelated, temporary or generated file is carried by the commit, and the QA verdict and task test command are recorded as passing.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/liveness.md`
- `src/forgel/model.py`
- `src/forgel/watchdog.py`
- `tests/test_watchdog.py`

## Requirements

- FR-1: a judge answer without a usable verdict (malformed content, missing/unrecognised verdict, prose or markup) is asked again at once on the same watched call while the call keeps running: pass — Diagnoser now returns UnusableVerdict instead of None for such answers on both the tool-call and the plain-text path; watch_process sets reask and calls the judge again at once with the process still running and polled for exit.
- FR-2: such an answer is never counted and never stops the call, task or process; asking repeats until a valid verdict arrives, with no hard limit: pass — The UnusableVerdict branch does not touch the no-answer counter and never stops the call; there is no counter or bound on unusable answers anywhere in the branch.
- FR-3: every valid verdict is acted on and recorded; a 'can finish' verdict lets the call continue and the judge is asked again after the interval, a 'hung' verdict stops it with the stated reason: pass — The valid-verdict path is unchanged apart from the renamed counter; the verdict is logged and acted on as before, hung still stops with the judge's reason, and the next check is scheduled from the check start.
- FR-4: no answer at all (unavailable model, failed judge call, or overrunning its own bounded lifetime) counts as one call without an answer and stops the process only after five consecutive such calls: pass — watch_process increments no_answer only when the diagnoser returns None and stops at the existing NO_VERDICT_CHECKS limit; Diagnoser returns None only when the client produced no reply or no str, never for unusable content.
- FR-5: the stop reports the existing unavailability reason as a normal failure, fewer than five leave the call running, and a valid verdict before the fifth clears the count: pass — The shared _judge_unavailable_reason states the model is unavailable rather than hung; the counter is only compared against the limit, and the valid-verdict branch resets it.
- FR-6: the command path and the model path behave identically for unusable answers and for five consecutive unanswered calls: pass — Both paths share the UnusableVerdict type and the single _judge_unavailable_reason helper, and docs/liveness.md states the same rule for both; the diagnoser is the common judge for both.
- FR-7: no extra budget, bound or counter on the model path stops or interrupts a long-running model call because of a missing or invalid verdict: pass — The model call budget is documented and treated as renewed at every judge check, so a missing or invalid verdict no longer ends the call; the five-consecutive-no-answer rule replaces the earlier 'no verdict for the whole budget' condition rather than sitting beside it.
- FR-8: all other liveness behaviour is unchanged: pass — Threshold, interval, judge evidence, hang detection, declared actions and the judge call's bounded lifetime are untouched; a fast call is still never judged, alive still re-judges after the interval, hung still stops with reason and diagnostics, and renew_lock still runs before each ask.
- FR-9: the liveness documentation states the corrected rule consistently, judged by reading it: pass — docs/liveness.md now describes the immediate re-ask and non-counting of unusable answers, the five consecutive unanswered calls and the shared rule for both paths, and its contradicting 'only the absence of any verdict for the whole budget' wording was replaced; no automated check of the documentation was added.
- AC-1: many unusable answers well past five never stop the call, each triggers a new ask, and a later valid verdict is honoured: pass — The re-ask branch loops on the judge without incrementing any counter and exits only to a valid verdict; the replacement test test_an_answer_without_a_verdict_is_not_a_verdict covers the unusable-answer outcome in the attributed change.
- AC-2: five consecutive unanswered judge calls stop the call with the unavailability reason, fewer leave it running, and a verdict before the fifth restarts the count: pass — Counter increments only on a None outcome, compares against the existing limit, and is cleared on a usable verdict; the stop reason is the shared model-unavailable text, not a hung verdict.
- AC-3: identical outcomes for the same sequence of judge outcomes on the command path and the model path: pass — Both paths classify through the same Diagnoser return values and stop/continue through the same reason helper; the model path's separate budget-based stop for missing verdicts is removed.
- AC-4: remaining liveness behaviour unchanged and documentation consistent with the corrected rule: pass — Only the verdict classification, the counter's meaning and the documentation wording changed; the long-call lock renewal, the one-interval bound on the judge call and the recording of verdicts stay in place.
- Deleted or replaced tests carry an allowed justification and the named replacement is present: pass — DiagnoserTest.test_a_judge_that_answers_nothing_returns_no_verdict was replaced because the behaviour changed, and test_an_answer_without_a_verdict_is_not_a_verdict is present in the attributed change.
- The change is coherent and contains no unrelated, temporary, debug or generated file and no unrequested feature: pass — The commit touches only docs/liveness.md, src/forgel/model.py (comments and docstrings describing the corrected rule), src/forgel/watchdog.py and tests/test_watchdog.py; nothing outside the requirements is added.

## Blocking

- none

## Test Removals

- none

- tests/test_watchdog.py DiagnoserTest.test_a_judge_that_answers_nothing_returns_no_verdict: replaced -> test_an_answer_without_a_verdict_is_not_a_verdict
