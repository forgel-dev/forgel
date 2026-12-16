# Task Review: Re-invoke the auditor when a test failed despite a PASS verdict

- Task: `20261216115814_re-invoke-the-auditor-when-a-test-failed`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-16T12:15:06+00:00

## Summary

The diff removes the one-shot reinvocation plus the `_unresolved_audit` fallback that recorded a not-passed audit and blocked the release on a repeated contradicted PASS, and makes the audit loop ask the release auditor again whenever a PASS still stands against recorded failing unit or end-to-end results, with no added limit, counter or backoff. The audit record now keeps the failing evidence (`failing_evidence` with the full recorded output) and the number of repeats (`reinvocations`), the verdict and findings from the last auditor answer are taken as the recorded result through the existing `audit.update(parsed)` path, and the audit report renders a 'Recorded check reconciliation' section naming the failing checks, their output, the number of times the auditor was asked again and the outcome of that repeated judgment. The auditor prompt, the audit result format, the severity and publication policy, and how tests are executed or collected are untouched; a clean PASS and a non-PASS verdict keep the single-call path. The removed test is justified as replaced, and all three named replacement tests exist in the attributed change. Documentation was updated by reading to describe the new repeat behaviour and the report content, without stating a concrete count, bound or scenario; the wording is consistent with the implementation.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/release_train.py`
- `tests/test_release_train.py`

## Requirements

- FR-1/AC-2: a passing verdict with any recorded failing unit or end-to-end test is not accepted as the audit result: pass — In `audit_release` the branch `if parsed.get('verdict') == 'pass' and recorded_failures:` now always continues the loop instead of breaking, so a contradicted PASS never reaches the recorded-result update.
- FR-2/AC-3: unit and end-to-end failures count equally, and a contradiction is detected when one of several recorded runs failed: pass — The check is driven purely by the existing `recorded_failures` collection, which is built from non-zero exits of both kinds; the diff does not narrow it to one test kind, and the new tests cover a unit-only failure and an end-to-end failure.
- FR-3/AC-5: the repeated call names the failing test run and carries its recorded output with the audit context: pass — The loop still appends `_failing_results_message(recorded_failures)` as the user message after the auditor's previous answer, so the failing check name, its exit status and its recorded output reach the repeat with the existing context; the new tests assert the command and 'UNIT-FAILURE-OUTPUT'/'E2E-FAILURE-OUTPUT' are present in every repeat request.
- FR-4/AC-6: the judgment of the repeated call becomes the recorded audit result with findings and severity handled by the existing policy: pass — After the loop breaks, `audit.update(parsed)` records the last auditor answer, and the blocking/publish logic below is unchanged; the removed `_unresolved_audit` rewrite is gone.
- FR-5/AC-7: a further contradicted PASS is followed by another auditor call, with no new limit, retry counter or backoff: pass — The `reinvoked` flag is removed and the branch is an unconditional `continue`, so only the pre-existing stopping causes (model error, unrecoverable value error, context handling) end the audit; the new tests assert 3 repeats and that a scripted exhausted client ends the audit as an error rather than a new counter stopping it.
- FR-6/AC-8: the audit report records the failing evidence, that the auditor was asked again, and the outcome of the repeat: pass — `_render_audit` adds a 'Recorded check reconciliation' section listing each failing record's label and output, the number of repeats, and the repeated verdict and summary; asserted by the two report tests.
- FR-7/AC-10: the release does not proceed on a contradicted PASS unless the auditor has judged that evidence: pass — The only way out of the contradicted-PASS branch is another auditor call; the previous escape hatch that made the audit 'fail' with an invented major finding and blocked the release is removed.
- FR-8/AC-1, AC-4, AC-9, AC-11: a consistent PASS and any non-PASS verdict keep the single answer; a failing verdict with failing tests causes no extra call; audit instructions, result format, severity and publication policy are unchanged: pass — The repeat condition is still gated on `verdict == 'pass' and recorded_failures`; `AUDIT_PROMPT`, finding grading and publication logic are untouched in the diff; the existing single-call tests remain.
- FR-9: the auditor's instructions carry no concrete failure case, incident, named service, credential or environment for this behaviour: pass — No change to `AUDIT_PROMPT` or any prompt text; the rule lives in the audit outcome handling.
- AC-12: release-audit paths outside this change continue to behave as before: pass — Only the contradicted-PASS loop, the audit record reset/fields, the report renderer and the dead `_unresolved_audit` helper changed; QA reports the repository tests and the task test command pass.
- Review-only: `docs/engine-behaviour.md` accurately describes the delivered audit behaviour and states no volatile implementation detail: pass — The rewritten paragraphs describe an observable outcome — failing evidence, that the auditor was asked again, the number of repeated calls and the repeated outcome — plus the absence of an added limit; no fixed count, bound, timing or step sequence is stated, and the summary acceptance bullet matches the prose. No test reading documentation was added.
- Removed test is covered by an allowed reason and the named replacement exists in the attributed change: pass — `test_a_pass_after_reinvocation_leaves_an_unresolved_defect` was replaced; `test_a_repeated_pass_against_failing_checks_keeps_asking`, `test_a_persistently_contradicted_pass_never_concludes_the_audit` and `test_the_audit_report_records_the_reinvoked_judgment` are all present in the diff and exercise the new behaviour.

## Blocking

- none

## Test Removals

- line:def test_a_pass_after_reinvocation_leaves_an_unresolved_defect(

- tests/test_release_train.py: ReleaseTrainTest.test_a_pass_after_reinvocation_leaves_an_unresolved_defect: replaced -> tests/test_release_train.py: test_a_repeated_pass_against_failing_checks_keeps_asking, test_a_persistently_contradicted_pass_never_concludes_the_audit, and test_the_audit_report_records_the_reinvoked_judgment
