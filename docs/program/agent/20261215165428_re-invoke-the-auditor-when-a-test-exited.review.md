# Task Review: Re-invoke the auditor when a test exited non-zero behind a PASS verdict

- Task: `20261215165428_re-invoke-the-auditor-when-a-test-exited`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-15T17:54:52+00:00

## Summary

The attributed change implements verdict reconciliation in the release audit: recorded unit and program e2e results of the audit run are collected (from freshly executed checks, or recovered from the stored audit run outputs on a same-change run), and when any of them exited non-zero while the auditor answered PASS, the auditor is asked exactly once more with every failing check, its exit code and its recorded output appended to the same audit conversation and the unchanged change set and rules. The first PASS can no longer conclude the audit: the loop continues until the re-invoked verdict is taken as the result, and a fresh PASS that leaves the failure unaccounted for records the audit as not passed (verdict fail plus an unresolved-failure marker, release blocked, no publish path) without looping. Clean runs, non-PASS verdicts, the audit rules, the result shape; finding routing and classification, and the prompt construction are untouched, and the audit record shows the call count and the failing checks that caused the re-invocation. The behavior is documented as observable behavior in docs/engine-behaviour.md without volatile implementation detail, and no test was added that reads documentation. The one replaced test asserted the old behaviour that D-074 explicitly overturns, and the named replacement tests are present in the attributed change; QA and the task test command pass.

## Requirements

- FR-1 Verdict reconciliation compares the auditor's verdict with the recorded unit and e2e results of the audit run across the release's repositories: pass — recorded_failures is built from the freshly executed check results when the audit ran them and from the stored audit run outputs when the same-change run reuses them, for both unit and e2e kinds and across repositories.
- FR-2 Clean runs and non-PASS verdicts behave exactly as before, with a single auditor answer: pass — The re-invocation branch is guarded by verdict == pass and a non-empty recorded failure list; otherwise the loop breaks on the first answer as before.
- FR-3 A failing check behind PASS causes the auditor to be asked again with the failing check, its exit code and recorded output among its inputs: pass — The second request repeats the same messages with the failing checks, exit codes and recorded outputs appended as structured evidence for the same change set.
- FR-4 The first PASS never concludes the audit; the result is the verdict after seeing the failing results: pass — On the first PASS with recorded failures the loop continues and the audit result is taken from the subsequent answer.
- FR-5 A further PASS leaving the failure unaccounted records the audit as not passed, keeps the failure as an unresolved defect and does not repeat indefinitely: pass — reinvoked is set once, the second PASS sets unresolved, the parsed result is rewritten to fail with the failing checks recorded as unresolved_failures, the release is blocked and audit_release returns False before any publish path.
- FR-6 Every recorded failing check (unit or e2e, one or several, any repository) triggers one re-invocation carrying all of them: pass — All failing entries of both kinds are concatenated into one message and one re-invocation is issued.
- FR-7 Audit rules and audit result format are preserved: pass — AUDIT_PROMPT and _parse_audit are unchanged; the reconciliation message reuses the same result shape and finding classification.
- FR-8 The audit record shows more than one answer and names the failing result that caused it, without changing the report format: pass — audit['calls'] counts the answers and audit['reinvoked_for'] names kind, command and exit code of each triggering failure.
- FR-9 Other audit behaviour (coverage, findings routing, verdict classification, publish and finalize) is unchanged: pass — Routing, coverage and the non-failing paths run the same code; findings from a re-invoked non-PASS verdict proceed to _route_findings as before.
- AC-1 Failing unit suite behind first PASS triggers a second call carrying the failing unit result, two auditor calls in the record: pass — Covered by the implementation and the named replacement test test_a_failing_unit_check_behind_pass_reinvokes_the_auditor; calls is incremented per successful completion.
- AC-2 Failing e2e run behind first PASS triggers a second call carrying the failing e2e result: pass — e2e failures are collected through the same path and the named test test_a_failing_e2e_check_behind_pass_reinvokes_the_auditor covers it.
- AC-3 Clean run with PASS answers once and yields the same result: pass — recorded_failures is empty and the loop breaks on the first answer.
- AC-4 Failing check with a first FAIL takes the FAIL without a second call from this rule: pass — The re-invocation branch requires verdict pass; a FAIL breaks immediately.
- AC-5 Second PASS yields an audit recorded as not passed with an unresolved defect: pass — unresolved_failures is recorded, the verdict rewritten to fail, the release blocked and the function returns False; covered by test_a_pass_after_reinvocation_leaves_an_unresolved_defect.
- AC-6 The first PASS never decides the audit while a check failed: pass — The audit result always derives from the post-reconciliation verdict or the unresolved defect.
- AC-7 Several mixed failing checks across repositories arrive in one re-invocation: pass — All recorded failures of both kinds are assembled into a single reconciliation message.
- AC-8 Audit rules, finding kinds and severities and routing are unchanged: pass — No change to AUDIT_PROMPT, the parser or the routing function.
- AC-9 Clean and non-PASS paths unchanged, findings from the re-invoked auditor still route: pass — The break-out path falls through to the existing routing and blocking logic unchanged.
- Documentation is judged by review; no test reads documentation: pass — docs/engine-behaviour.md adds a behavior description without volatile internals; the added tests exercise product code only.
- Changed test replaces a scenario whose assertion contradicted D-074 and names present replacements: pass — The old single-PASS-over-failed-checks expectation is invalidated by the owner decision, and the three named replacement tests are in the attributed change.
- No unrelated, temporary, debug or generated files in the attributed change: pass — Only release_train.py, docs/engine-behaviour.md and the two test files are attributed; control artifacts stay uncommitted for the runtime.

## Blocking

- none

## Test Removals

- none

- tests/test_release_train.py::ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings: replaced -> The old assertion that a single PASS passes a failed audit contradicted D-074; the test now expects the re-invocation and the second verdict, and the new tests test_a_failing_unit_check_behind_pass_reinvokes_the_auditor, test_a_failing_e2e_check_behind_pass_reinvokes_the_auditor and test_a_pass_after_reinvocation_leaves_an_unresolved_defect cover the new rule.
