# Task Review: Attribute and review the delivered release-audit gate and reviewer flow

- Task: `20261221100204_attribute-and-review-the-delivered-relea`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T10:34:11+00:00

## Summary

The attributed commit implements the requested validity gate in a new shared module (verdict_gate.py), wires it into the release audit before any publication step (release_train.py) and into the independent task review (task_review.py), records gate decisions, re-ask errors and the internal-alpha-to-final replacements in the release record (release_train.py, prerelease.py), and updates the behaviour document to describe the gate, the reviewer flow and the policy outcomes instead of the old PASS-only reconciliation. The tests cover each incorrect-result kind (missing verdict, pass with failed required check, pass with a blocking finding, pass with an acceptance criterion lacking evidence, fail with no/unsupported finding), the correct outcomes (clean pass, non-blocking fail), the native and text delivery paths, the review flow and the report rendering; the three removed tests have named replacements present in the same change. No unrelated, temporary, debug or generated material is present, and no documentation-reading test was added.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/prerelease.py`
- `src/forgel/release_train.py`
- `src/forgel/task_review.py`
- `src/forgel/verdict_gate.py`
- `tests/test_activity_stream.py`
- `tests/test_prerelease.py`
- `tests/test_release_train.py`
- `tests/test_release_version_timing.py`
- `tests/test_task_review.py`
- `tests/test_task_review_own_change.py`
- `tests/test_verdict_gate.py`

## Requirements

- FR-1/AC-1: Every release audit result, pass or fail, is judged before publication on the recorded evidence (delivered change set, check outcomes, task acceptance evidence, scope, owner decisions); an incorrect result publishes nothing and the auditor is asked again with the concrete errors named.: pass — release_train.py now builds an evidence block (required checks with exit codes, task acceptance/QA/review rows, known repositories) and evaluates it through verdict_gate.audit_result_errors before the gate decides, naming the failing check, the blocking finding, the criterion without evidence or the missing/unsupported finding; the audit loop records the gate decision in verdict_gate and verdict_gate_history and the audit report renders it.
- FR-2/AC-1: Each kind of incorrect result is named concretely — pass with a failed required check, pass with a blocking finding, pass with an uncovered/unproven acceptance criterion, fail with no finding or an unsupported finding, and a result with no valid verdict.: pass — verdict_gate.audit_result_errors produces one concrete message per contradiction (check label plus exit code, finding index and severity, criterion text plus the task's missing evidence) and rejects any verdict other than pass/fail; tests/test_verdict_gate.py covers each case.
- FR-4/AC-2: A correct result proceeds by the recorded policy — pass after alpha versions are replaced by the final version, blocking fail back to work without publication, non-blocking fail publishes with findings kept in the audit report.: pass — The gate only rejects contradictory results; a non-blocking fail is explicitly accepted and the audit report keeps its findings. prerelease.finalize_versions now records the applied replacements on the release while marking versions_finalized, and the audit gate runs before publication in the audit flow.
- FR-5: Judging a result adds no findings of its own and never replaces the auditor; stages keep separate owners.: pass — The gate returns only decision, reason and named errors; the gate prompt explicitly forbids adding findings or replacing the auditor, and the deterministic checks only compare the returned result with recorded evidence.
- FR-6/AC-3: An answer carrying no valid verdict is asked again and never ends the release, and no repeat counter or hard limit is introduced for that case.: pass — An unreadable or missing verdict is turned into a concrete validity error that returns the result to the auditor through the existing ask-again path; no counter or limit is added in verdict_gate.py or in the recorded gate flow.
- FR-7/AC-4: The task review flow is judged by the same validity check and an invalid review never completes the task; the reviewer is asked again with the concrete errors named.: pass — task_review.py imports and applies verdict_gate to the returned review together with the task's recorded check outcomes and acceptance criteria, returning the concrete errors to the reviewer instead of marking the task complete; tests/test_task_review.py and tests/test_task_review_own_change.py exercise the flow.
- FR-8/AC-5: A one-pass audit and a helper-delegated audit are judged by the same rules, helper output is evidence and never the verdict; declared-action and text results get the same decision.: pass — The validity judgement operates on the aggregated audit result and evidence regardless of how it was produced; the native-tool client fixture in tests/test_release_train.py exercises both the declared-action and text-fallback gate paths with the same decision.
- FR-10/AC-6: The release record states the returned verdict and findings, the gate's decision, the concrete errors named on a re-ask and the internal alpha versions replaced by the final version.: pass — _render_audit_gate renders the decision, reason, returned-result errors and each re-ask with its returned verdict and errors, and is included in the audit report; prerelease.finalize_versions records version_replacements/versions_finalized on the release so the final step is reported.
- FR-11/AC-7: The repository's own checks pass and cover the gate, the reviewer flow and the reporting; no previously passing check is removed, skipped or weakened without a justified replacement.: pass — QA reports the task test command and environment gate passing. New suites tests/test_verdict_gate.py plus additions to test_release_train.py, test_task_review.py, test_prerelease.py, test_activity_stream.py and test_release_version_timing.py cover the gate, review flow and report. The three removed release-train tests are each justified as replaced, and the named replacements are present in the same change.
- FR-12/AC-8: The change is confined to the described behaviour and contains no unrelated, temporary, debug or generated material.: pass — The attributed commit touches only the gate module, the audit/review wiring, the version-replacement reporting, the corresponding tests and the behaviour document; no documentation-reading test, debug artefact or out-of-scope refactor is present.

## Blocking

- none

## Test Removals

- line:def test_a_failing_recorded_check_is_context_not_a_runtime_recheck(
- line:def test_a_pass_with_a_failing_check_is_not_repeated_by_the_runtime(
- line:def test_the_audit_report_has_no_runtime_recheck_section(self) -> None:

- tests.test_release_train.ReleaseTrainTest.test_a_failing_recorded_check_is_context_not_a_runtime_recheck: replaced -> tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
- tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_not_repeated_by_the_runtime: replaced -> tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
- tests.test_release_train.ReleaseTrainTest.test_the_audit_report_has_no_runtime_recheck_section: replaced -> tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors
