# Agent Run: Attribute and review the delivered release-audit gate and reviewer flow

- Task: `20261221100204_attribute-and-review-the-delivered-relea`
- Status: `done`
- Repository: `main`
- Steps: 107
- Finished: 2026-12-21T10:29:49+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Mechanical contradictions are checked deterministically from recorded evidence; semantic support and scope validity remain with the existing audit verdict gate model, which is limited to validity and adds no findings.
- A release task acceptance criterion has evidence when the task is done with a passing or skipped review and a QA status of pass, review or skipped; cancelled tasks are excluded from this check.
- A pass with coverage rows must give each row an acceptance criterion and evidence for it; an audit pass without coverage rows is accepted when the release task acceptance evidence is recorded.
- Review criterion coverage matches criterion text leniently on case, whitespace, trailing punctuation and containment, since a reviewer may quote or shorten the criterion.
- Publication requires a recorded gate agreement in addition to a completed audit verdict; existing manually-recorded test fixtures were updated to record that agreement.
- Final version records list the internal alpha tokens the finalizer actually replaced in the release mapping.

## Test Removals

- tests.test_release_train.ReleaseTrainTest.test_a_failing_recorded_check_is_context_not_a_runtime_recheck: replaced -> tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
- tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_not_repeated_by_the_runtime: replaced -> tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
- tests.test_release_train.ReleaseTrainTest.test_the_audit_report_has_no_runtime_recheck_section: replaced -> tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 107
- Estimated input tokens (all calls): 23712283
- Provider input/output tokens: 29413207 / 110447
- Provider cache hit/miss tokens: 29043200 / 370007
- Estimated prompt at the end: 378059 tokens
- State: not needed

## Specification (`docs/program/specs/20261221100204_attribute-and-review-the-delivered-relea.md`)

# Task Spec: Attribute and review the delivered release-audit gate and reviewer flow

## Document Information

| Field | Value |
|-------|-------|
| Feature | Attribute and review the delivered release-audit gate and reviewer flow |
| Project | — |
| Task | `20261221100204_attribute-and-review-the-delivered-relea` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-21T10:04:10+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A release audit verdict or a task review verdict can be accepted even when it contradicts the recorded evidence — a pass while a required check failed, a fail that states nothing, a review that addresses no acceptance criterion, or a result arriving through a different way of carrying out the audit. Publication or task completion then proceeds on an unsupported result, and the auditor or reviewer is never asked again with the concrete errors. Nothing in the release record shows what the audit and the final versioning step actually did.

**Outcome:** Every release audit result, pass or fail, and every task review result is judged before anything is published or marked complete on the same recorded evidence the audit or review was performed on. A result that contradicts that evidence is never accepted: nothing is published on it and the auditor or reviewer is asked again with the concrete errors named. A correct result proceeds by the recorded release policy, including publishing a fail that carries only non-blocking findings and the replacement of internal alpha versions by the final version. The decision is the same however the audit was carried out and however the answer arrived, and the release record reports the audit, the decision and the final versioning step.

## Product Intent

Forgel publishes only audited releases and the audit is a gate the owner relies on. Every audit result, pass or fail, is checked on the same data before anything is published, so a verdict the evidence contradicts cannot become a release while a sound verdict proceeds. The stages keep separate owners: the auditor audits, the verdict gate judges the validity of the returned result against the recorded evidence, and the final versioning step sets the final version.

## User Experience

The owner never sees a release published on a verdict the evidence contradicts. When the auditor or the task reviewer returns an unsupported result, the release or task stops for one re-ask that names the concrete errors — the failed check, the unsupported finding, the uncovered acceptance criterion, the missing evidence — and no owner action is needed. When the result is sound, publication or completion proceeds exactly as the policy states. A reader of the release record can follow what the auditor returned, what the gate decided, the errors named on a re-ask and the internal alpha versions replaced by the final version.

## Roadmap

—

## Goals

- Judge every audit result, pass or fail, on the recorded evidence before anything is published.
- Never let an incorrect audit result reach publication and always ask the auditor again with the concrete errors named.
- Let a correct result proceed by the recorded policy, including the final versioning step.
- Apply the same validity check to the task review flow.
- Give the same decision however the audit is carried out and however the answer arrives.
- Report the audit step, the gate's decision and the final versioning step in the release record.
- Cover the gate, the reviewer flow and the reporting with the repository's own checks and deliver the change in a reviewed task change set.

## Non-Goals

- Re-auditing the product, adding findings of the gate's own, or replacing the auditor
- Changing which audit findings block a release or how a blocking finding is routed
- Introducing a repeat counter or hard limit that interrupts the release for answers that carry no valid verdict
- Changing how release versions are computed, applied or published
- Changing how the audit investigates the change or which scope rules it applies
- Turning the audit into a human approval gate
- Changing planning, release order, the product description or any already completed task of the current release
- Adding any automated check that reads documentation text
- Changing any declared end-to-end scenario or any client behaviour

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-074: after the auditor's verdict, if any required check exited with a failure while the verdict was pass, the runtime calls the auditor again and points out that failure. | User decision log, D-074. |
| — | D-078: the auditor may split a large change set among reviewer subagents, aggregate their findings and re-verify each concrete finding against the full change set; subagent output is evidence, never an accepted verdict. | User decision log, D-078. |
| — | D-104: the release auditor and the task reviewer declare their stage-allowed actions to the model and execute structured calls, keeping a text fallback; no hard limit or repeat counter interrupting the development loop. | User decision log, D-104. |
| — | D-085, D-087, D-094: no hard limits or retry counters that interrupt the development loop may be introduced. | User decision log, D-085, D-087, D-094. |
| — | D-133: an invalid answer without a valid verdict is re-asked until a correct verdict is obtained. | User decision log, D-133. |
| — | D-134: when there is no answer at all, the existing attempt count applies and the runtime stops after five calls without an answer. | User decision log, D-134. |
| — | D-135: the behaviour is identical on the command path and on the model path. | User decision log, D-135. |
| — | D-122: every end-to-end scenario has a deterministic verifiable outcome and state is fully reset between scenarios or related groups. | User decision log, D-122. |

## Functional Requirements

- **FR-1**: Every release audit result, whether it reports a pass or a fail, is judged before any publication step on the same recorded evidence the audit was performed on: the delivered change set, the recorded outcomes of the checks run for that audit, the acceptance evidence of the release's tasks, the recorded scope of the release and the recorded owner decisions.
- **FR-2**: A result is incorrect when its verdict contradicts that evidence: a pass while a required check failed, while the result itself records a blocking finding, or while an acceptance criterion has no evidence; a fail that states no finding or states a finding the evidence does not support; a result whose verdict is missing or contradicts its own content; a result that does not address every acceptance criterion it was asked to judge.
- **FR-3**: An incorrect result is never accepted for publication: nothing is published on its basis, and the auditor is asked again with the concrete errors named — which required check failed, which finding is unsupported or has no action, which acceptance criterion was not covered, which piece of evidence is missing.
- **FR-4**: A correct result proceeds as the recorded release policy states: a pass publishes after the internal alpha versions have been replaced by the final version; a fail carrying a critical or major finding sends that finding back to work and publishes nothing; a fail carrying only non-blocking findings publishes with its findings kept in the audit report.
- **FR-5**: Judging a result never adds findings of its own and never replaces the audit; the judgement is limited to the validity of the returned result against the recorded evidence, and the stages keep their separate owners.
- **FR-6**: An answer that carries no valid verdict is asked again and never ends the release on its own, and no repeat counter or hard limit that interrupts the release is introduced for that case.
- **FR-7**: The task review flow is judged by the same validity check: a review that does not cover every acceptance criterion it was asked to judge, that passes while a criterion failed or lacks evidence, or whose verdict contradicts the recorded outcomes of the checks run for that task, is never accepted — the task does not become complete and the reviewer is asked again with the concrete errors named.
- **FR-8**: A result produced in one pass and a result produced by delegating parts of the change set to helper reviewers are judged by the same rules and give the same decision, and a helper's output is treated as evidence for the auditor and never accepted as the verdict.
- **FR-9**: A result delivered through actions declared to the model and a result delivered as text when the service declares none are judged by the same rules and give the same decision; a decision taken from a recorded command outcome and a verdict taken from a model answer give the same decision on the same evidence.
- **FR-10**: The release record reports the audit step, the gate's decision and the final versioning step: the returned verdict and its findings, the decision taken, the concrete errors named when the auditor was asked again, and the internal alpha versions replaced by the final version.
- **FR-11**: The repository's own checks pass and cover the gate, the reviewer flow and the reporting: each kind of incorrect result is returned with the concrete errors named and never accepted, correct results proceed by the recorded policy, and the reporting of the audit and final versioning steps is covered, with no previously passing check removed, skipped or weakened.
- **FR-12**: The change is confined to the described behaviour, carries the evidence the task reviewer accepts with no blocking finding, and contains no unrelated, temporary, debug or generated material.

## User Stories

- As the release owner I want every audit result, pass or fail, judged on the same evidence before anything is published, so that a verdict the evidence contradicts never becomes a release.
- As the release owner I want an incorrect audit or review result returned to its author with the concrete errors named, so that the next answer corrects exactly what was wrong.
- As the release owner I want a sound audit result — including a fail with only non-blocking findings — to proceed by the recorded policy, so the gate does not stall a legitimate release.
- As a reader of the release record I want to see the auditor's verdict and findings, the gate's decision, the errors named on a re-ask and the versions the final step replaced, so the release can be traced.
- As a maintainer I want the gate, the reviewer flow and the reporting covered by the repository's checks and delivered in a reviewed change set, so the behaviour cannot silently regress.

## Acceptance Criteria

- **AC-1**: An audit result that contradicts the recorded evidence — a pass while a required check failed, a pass while the result records a blocking finding, a pass while an acceptance criterion has no evidence, a fail stating no finding or an unsupported finding, a result with no valid verdict — is rejected: nothing is published on it, and the auditor is asked again with the concrete errors named.
- **AC-2**: A correct audit result proceeds by the recorded policy: a pass publishes only after the internal alpha versions have been replaced by the final version; a fail with a critical or major finding goes back to work without publication; a fail with only non-blocking findings publishes with those findings kept in the audit report.
- **AC-3**: An answer that carries no valid verdict is asked again instead of ending the release, and no repeat counter or hard limit interrupts the release for that case.
- **AC-4**: A task review that does not cover every acceptance criterion, that passes while a criterion failed or lacks evidence, or whose verdict contradicts the recorded check outcomes is never accepted: the task does not become complete and the reviewer is asked again with the concrete errors named.
- **AC-5**: The decision is the same for a result produced in one pass and a result produced through helper reviewers, and for a result delivered through declared actions and one delivered as text when none are declared; a helper's output never stands as the verdict.
- **AC-6**: The release record states the returned verdict and findings, the gate's decision, the concrete errors named on a re-ask, and the internal alpha versions replaced by the final version.
- **AC-7**: The repository's own checks pass with the gate, the reviewer flow and the reporting covered, and no previously passing check is removed, skipped or weakened.
- **AC-8**: The change is confined to the described behaviour, supported by evidence the task reviewer accepts with no blocking finding, and free of unrelated, temporary or debug material.

## Work Packages

### 1. Judge every release audit result before publication
- Every release audit result, whether it reports a pass or a fail, is judged before any publication step on the same recorded evidence the audit was performed on: the delivered change set, the recorded outcomes of the checks run for that audit, the acceptance evidence of the release's tasks, the recorded scope of the release and the recorded owner decisions.
- A result is incorrect when its verdict contradicts that evidence: a pass while a required check failed, while the result itself records a blocking finding, or while an acceptance criterion has no evidence; a fail that states no finding or states a finding the evidence does not support; a result whose verdict is missing or contradicts its own content; a result that does not address every acceptance criterion it was asked to judge.
- An incorrect result is never accepted for publication: nothing is published on its basis, and the auditor is asked again with the concrete errors named — which required check failed, which finding is unsupported or has no action, which acceptance criterion was not covered, which piece of evidence is missing.
- A correct result proceeds as the recorded release policy states: a pass publishes after the internal alpha versions have been replaced by the final version; a fail carrying a critical or major finding sends that finding back to work and publishes nothing; a fail carrying only non-blocking findings publishes with its findings kept in the audit report.
- Judging a result never adds findings of its own and never replaces the audit; the judgement is limited to the validity of the returned result against the recorded evidence, and the stages keep their separate owners.
- An audit result that contradicts the recorded evidence — a pass while a required check failed, a pass while the result records a blocking finding, a pass while an acceptance criterion has no evidence, a fail stating no finding or an unsupported finding, a result with no valid verdict — is rejected: nothing is published on it, and the auditor is asked again with the concrete errors named.
- A correct audit result proceeds by the recorded policy: a pass publishes only after the internal alpha versions have been replaced by the final version; a fail with a critical or major finding goes back to work without publication; a fail with only non-blocking findings publishes with those findings kept in the audit report.

### 2. Answer without a valid verdict
- An answer that carries no valid verdict is asked again and never ends the release on its own, and no repeat counter or hard limit that interrupts the release is introduced for that case.
- An answer that carries no valid verdict is asked again instead of ending the release, and no repeat counter or hard limit interrupts the release for that case.

### 3. Task review judged by the same validity check
- The task review flow is judged by the same validity check: a review that does not cover every acceptance criterion it was asked to judge, that passes while a criterion failed or lacks evidence, or whose verdict contradicts the recorded outcomes of the checks run for that task, is never accepted — the task does not become complete and the reviewer is asked again with the concrete errors named.
- A task review that does not cover every acceptance criterion, that passes while a criterion failed or lacks evidence, or whose verdict contradicts the recorded check outcomes is never accepted: the task does not become complete and the reviewer is asked again with the concrete errors named.

### 4. Same decision however the audit is carried out and delivered
- A result produced in one pass and a result produced by delegating parts of the change set to helper reviewers are judged by the same rules and give the same decision, and a helper's output is treated as evidence for the auditor and never accepted as the verdict.
- A result delivered through actions declared to the model and a result delivered as text when the service declares none are judged by the same rules and give the same decision; a decision taken from a recorded command outcome and a verdict taken from a model answer give the same decision on the same evidence.
- The decision is the same for a result produced in one pass and a result produced through helper reviewers, and for a result delivered through declared actions and one delivered as text when none are declared; a helper's output never stands as the verdict.

### 5. Release record reporting of audit and final versioning
- The release record reports the audit step, the gate's decision and the final versioning step: the returned verdict and its findings, the decision taken, the concrete errors named when the auditor was asked again, and the internal alpha versions replaced by the final version.
- The release record states the returned verdict and findings, the gate's decision, the concrete errors named on a re-ask, and the internal alpha versions replaced by the final version.

### 6. Coverage and reviewed change
- The repository's own checks pass and cover the gate, the reviewer flow and the reporting: each kind of incorrect result is returned with the concrete errors named and never accepted, correct results proceed by the recorded policy, and the reporting of the audit and final versioning steps is covered, with no previously passing check removed, skipped or weakened.
- The change is confined to the described behaviour, carries the evidence the task reviewer accepts with no blocking finding, and contains no unrelated, temporary, debug or generated material.
- The repository's own checks pass with the gate, the reviewer flow and the reporting covered, and no previously passing check is removed, skipped or weakened.
- The change is confined to the described behaviour, supported by evidence the task reviewer accepts with no blocking finding, and free of unrelated, temporary or debug material.

## End-to-end Scope

—

## Scope Boundaries

- Judging every release audit result, pass or fail, on the recorded evidence before any publication step
- Returning an incorrect result to the auditor with the concrete errors named and never publishing on it
- Letting a correct result proceed by the recorded release policy, including the final versioning step
- Judging the task review flow by the same validity check
- Giving the same decision however the audit was carried out and however the answer arrived
- Reporting the audit step, the gate decision, the re-asks and the final versioning step in the release record
- Covering the gate, the reviewer flow and the reporting with the repository's own checks
- Delivering the change inside a reviewed task's change set
- Re-auditing the product, adding findings of the gate's own, or replacing the auditor
- Changing which audit findings block a release or how a blocking finding is routed
- Introducing a repeat counter or hard limit that interrupts the release for answers that carry no valid verdict
- Changing how release versions are computed, applied or published
- Changing how the audit investigates the change or which scope rules it applies
- Turning the audit into a human approval gate
- Changing planning, release order, the product description or any already completed task of the current release
- Adding any automated check that reads documentation text
- Changing any declared end-to-end scenario or any client behaviour

## Risks

- An auditor that keeps returning invalid results yields an unbounded series of re-asks; the owner's decisions forbid a counter for that case, so only a total absence of an answer ends the process and the gate must not turn an invalid verdict into a release failure.
- The gate could drift into a second auditor adding findings of its own; the specification limits it to judging the validity of the returned result.
- A legitimate fail carrying only non-blocking findings could be misread as an incorrect result and trigger a re-ask, contradicting the recorded release policy.
- The new gate overlaps the existing rule that re-asks when a pass accompanies a failed check and the rule that re-asks an answer without a valid verdict; if these places judge the same answer differently, identical answers would get different decisions.
- A helper reviewer's finding could be accepted as the auditor's verdict in a regression introduced while touching the audit flow.
- Because no declared end-to-end scenario covers the gate, the declared proof for this task is the repository's own checks; a regression outside those paths would surface only at the release audit's single run of the full declared end-to-end set.

## Open Questions

- None.

## Assumptions

- A verdict gate and a reviewer verdict check already exist in part; this task completes their behaviour on the same evidence, aligns them with the recorded release policy and covers them with the repository's checks.
- A result carries no valid verdict when the verdict is missing, unreadable, or contradicted by the result's own content; the gate decides this from the returned result and the recorded evidence.
- A fail carrying only non-blocking findings is a correct result and publishes with its findings in the audit report; it is not treated as an incorrect result.
- The gate compares the returned verdict with the recorded check outcomes, the recorded acceptance evidence and the findings the result states; it does not judge the product on its own.
- The auditor's and reviewer's answers reach the runtime through the existing model client, and the repository's checks exercise both the declared-action path and the text-fallback path without a live model service.
- The change touches no declared end-to-end scenario and adds none, so this task is proven by the repository's own checks while the full declared end-to-end set still runs once at the release audit.
- The release audit flow and the task review flow read the same recorded check outcomes and acceptance evidence, so one shared judgement serves both.

## Related Documents

- PLAN.md
- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — initial specification for the task that attributes and reviews the delivered release-audit gate and reviewer flow.
- 1.1.0 — split the criteria into cohesive work packages of at most four acceptance criteria, removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions, and dropped the documentation-check criterion.
- 1.2.0 — gave every work package its title.


## Summary

Delivered the shared release-audit and task-review verdict validity gate, aligned policy handling and added release-record reporting.

What changed:
- Added a shared validity module that judges returned audit and review results against recorded evidence: verdict presence/shape, pass with a failed required check, pass with a blocking finding, pass without acceptance or coverage evidence, fail with no finding or unsupported finding, blocking finding without a usable action, missing/unreadable/contradictory verdicts, and acceptance-criterion coverage.
- Wired the deterministic audit validity check ahead of the existing audit verdict gate model, narrowed the gate prompt to validity only, recorded gate history and concrete re-ask errors, and preserved re-asking without a repeat counter or hard limit for answers without a valid verdict.
- Kept correct-result policy behavior: pass proceeds after alpha replacement, blocking fail routes findings without publication, non-blocking fail publishes with findings kept, and publication now requires recorded gate agreement.
- Applied the same validity check to the task reviewer: rejects missed criteria, pass with failed/missing criterion verdicts or blocking content, and pass contradicting QA check outcomes; asks the reviewer again with concrete errors instead of silently flipping or completing the task.
- Reported the returned verdict/findings, final gate decision, re-ask errors and internal alpha versions replaced by the final version in the audit report and release record.
- Updated the behavior documentation to describe the verdict gate, reviewer validity and reporting.
- Added tests for every rejected result kind, policy outcomes, no-limit re-asking, action vs text parity, helper-reviewer parity/evidence-only handling, reviewer flow rejections and reporting; updated existing fixtures and replaced three outdated tests whose expectations contradicted the new gate behavior.

Tests: `python3 -m unittest tests.test_verdict_gate tests.test_prerelease tests.test_task_review tests.test_task_review_own_change tests.test_release_version_timing tests.test_activity_stream tests.test_release_train` — 239 passed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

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

## Commands

- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate"]` → exit 0
- `["python3", "tests/e2e/run_control_e2e.py", "control_extraction"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_task_review"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_task_review_own_change"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_task_review"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review_own_change"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_verdict_gate", "tests.test_prerelease"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_version_timing.ReleaseVersionTimingTest.test_the_fixed_version_stays_for_the_rest_of_the_release"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_activity_stream"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_version_timing", "tests.test_activity_stream"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_verdict_gate", "tests.test_prerelease", "tests.test_task_review", "tests.test_task_review_own_change", "tests.test_release_version_timing", "tests.test_activity_stream", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel", "tests/test_verdict_gate.py"]` → exit 0
- `["make", "lint"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_verdict_gate", "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_verdict_gate", "tests.test_prerelease", "tests.test_task_review", "tests.test_task_review_own_change", "tests.test_release_version_timing", "tests.test_activity_stream", "tests.test_release_train"]` → exit 0

## Final Test Output

```
running tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.4e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected", "type": "test_start"}
passed tests.test_verdict_gate.AuditResultGateTest.test_a_blocking_finding_without_an_action_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid
passed tests.test_verdict_gate.AuditResultGateTest.test_a_clean_pass_is_valid (0.000s)
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected", "type": "test_finish"}
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_a_non_blocking_finding_is_valid (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_an_unsupported_finding_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected
FORGEL_TEST_EVENT {"duration": 3.7e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.1e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_missing_verdict_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected", "type": "test_finish"}
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_blocking_finding_is_recorded_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected (0.000s)
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected", "type": "test_start"}
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_criterion_lacks_evidence_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_coverage_row_names_no_criterion_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_a_required_check_failed_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid", "type": "test_start"}
running tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected
passed tests.test_verdict_gate.AuditResultGateTest.test_a_pass_while_an_acceptance_criterion_has_no_evidence_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000114, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_clean_pass_is_valid", "type": "test_finish"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_a_blocking_finding_is_valid (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected", "type": "test_finish"}
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_contradicting_recorded_checks_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected", "type": "test_start"}
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected (0.000s)
running tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected
FORGEL_TEST_EVENT {"duration": 4.8e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_failed_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.1e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_while_a_criterion_lacks_a_verdict_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected", "type": "test_start"}
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_pass_with_blocking_findings_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_a_reviewed_feature_gets_an_alpha_version_and_tag", "type": "test_start"}
running tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected
passed tests.test_verdict_gate.ReviewResultGateTest.test_a_review_not_covering_every_criterion_is_rejected (0.000s)
running tests.test_prerelease.PrereleaseTest.test_a_reviewed_feature_gets_an_alpha_version_and_tag
passed tests.test_prerelease.PrereleaseTest.test_a_reviewed_feature_gets_an_alpha_version_and_tag (0.610s)
FORGEL_TEST_EVENT {"duration": 0.609603, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_a_reviewed_feature_gets_an_alpha_version_and_tag", "type": "test_finish"}
running tests.test_prerelease.PrereleaseTest.test_discover_base_ignores_internal_alphas
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_discover_base_ignores_internal_alphas", "type": "test_start"}
passed tests.test_prerelease.PrereleaseTest.test_discover_base_ignores_internal_alphas (0.280s)
FORGEL_TEST_EVENT {"duration": 0.27965, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_discover_base_ignores_internal_alphas", "type": "test_finish"}
running tests.test_prerelease.PrereleaseTest.test_the_finalizer_replaces_every_internal_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_the_finalizer_replaces_every_internal_version", "type": "test_start"}
passed tests.test_prerelease.PrereleaseTest.test_the_finalizer_replaces_every_internal_version (0.719s)
FORGEL_TEST_EVENT {"duration": 0.719465, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_the_finalizer_replaces_every_internal_version", "type": "test_finish"}
running tests.test_prerelease.PrereleaseTest.test_the_scan_ignores_tests_and_untracked_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_the_scan_ignores_tests_and_untracked_files", "type": "test_start"}
passed tests.test_prerelease.PrereleaseTest.test_the_scan_ignores_tests_and_untracked_files (0.259s)
FORGEL_TEST_EVENT {"duration": 0.259003, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_the_scan_ignores_tests_and_untracked_files", "type": "test_finish"}
running tests.test_prerelease.PrereleaseTest.test_the_version_context_names_the_internal_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_the_version_context_names_the_internal_version", "type": "test_start"}
passed tests.test_prerelease.PrereleaseTest.test_the_version_context_names_the_internal_version (0.520s)
FORGEL_TEST_EVENT {"duration": 0.519581, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_the_version_context_names_the_internal_version", "type": "test_finish"}
running tests.test_prerelease.PrereleaseTest.test_versions_parse_and_compare
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_prerelease.PrereleaseTest.test_versions_parse_and_compare", "type": "test_start"}
passed tests.test_prerelease.PrereleaseTest.test_versions_parse_and_compare (0.200s)
FORGEL_TEST_EVENT {"duration": 0.20024, "status": "passed", "test": "tests.test_prerelease.PrereleaseTest.test_versions_parse_and_compare", "type": "test_finish"}
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.355s)
FORGEL_TEST_EVENT {"duration": 0.354923, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.291s)
FORGEL_TEST_EVENT {"duration": 0.290571, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (0.289s)
FORGEL_TEST_EVENT {"duration": 0.289025, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.478s)
FORGEL_TEST_EVENT {"duration": 0.477631, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.423s)
FORGEL_TEST_EVENT {"duration": 0.422516, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.625s)
FORGEL_TEST_EVENT {"duration": 0.625112, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (0.535s)
FORGEL_TEST_EVENT {"duration": 0.535069, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (2.707s)
FORGEL_TEST_EVENT {"duration": 2.707483, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (0.414s)
FORGEL_TEST_EVENT {"duration": 0.414264, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.467s)
FORGEL_TEST_EVENT {"duration": 0.467216, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (0.434s)
FORGEL_TEST_EVENT {"duration": 0.434019, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task (0.168s)
FORGEL_TEST_EVENT {"duration": 0.167938, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094983, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (0.479s)
FORGEL_TEST_EVENT {"duration": 0.478639, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.228s)
FORGEL_TEST_EVENT {"duration": 0.227998, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.868s)
FORGEL_TEST_EVENT {"duration": 0.867519, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.213s)
FORGEL_TEST_EVENT {"duration": 0.212987, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.122s)
FORGEL_TEST_EVENT {"duration": 0.122061, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.219s)
FORGEL_TEST_EVENT {"duration": 0.219411, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.215s)
FORGEL_TEST_EVENT {"duration": 0.215, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.214s)
FORGEL_TEST_EVENT {"duration": 0.214413, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.239s)
FORGEL_TEST_EVENT {"duration": 0.239373, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.150s)
FORGEL_TEST_EVENT {"duration": 0.150232, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (1.130s)
FORGEL_TEST_EVENT {"duration": 1.129647, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review (0.157s)
FORGEL_TEST_EVENT {"duration": 0.157175, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.208s)
FORGEL_TEST_EVENT {"duration": 0.208047, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.241s)
FORGEL_TEST_EVENT {"duration": 0.241171, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted (0.441s)
FORGEL_TEST_EVENT {"duration": 0.440569, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (1.259s)
FORGEL_TEST_EVENT {"duration": 1.259463, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (0.597s)
FORGEL_TEST_EVENT {"duration": 0.596649, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.329s)
FORGEL_TEST_EVENT {"duration": 0.329274, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.407s)
FORGEL_TEST_EVENT {"duration": 0.40682, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085965, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task (0.417s)
FORGEL_TEST_EVENT {"duration": 0.417251, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.258s)
FORGEL_TEST_EVENT {"duration": 0.257875, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.208s)
FORGEL_TEST_EVENT {"duration": 0.208331, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.164s)
FORGEL_TEST_EVENT {"duration": 0.164012, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.214s)
FORGEL_TEST_EVENT {"duration": 0.214145, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.206s)
FORGEL_TEST_EVENT {"duration": 0.205632, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204224, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.161s)
FORGEL_TEST_EVENT {"duration": 0.161239, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone (0.097s)
FORGEL_TEST_EVENT {"duration": 0.096786, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.297s)
FORGEL_TEST_EVENT {"duration": 0.297055, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.396s)
FORGEL_TEST_EVENT {"duration": 0.396284, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.172s)
FORGEL_TEST_EVENT {"duration": 0.172073, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.160s)
FORGEL_TEST_EVENT {"duration": 0.160402, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.221s)
FORGEL_TEST_EVENT {"duration": 0.221117, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_a_task_inside_its_requirements_passes_around_other_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_a_task_inside_its_requirements_passes_around_other_work", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_a_task_inside_its_requirements_passes_around_other_work (3.714s)
FORGEL_TEST_EVENT {"duration": 3.713744, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_a_task_inside_its_requirements_passes_around_other_work", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_a_task_without_own_work_is_reviewed_as_an_empty_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_a_task_without_own_work_is_reviewed_as_an_empty_change", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_a_task_without_own_work_is_reviewed_as_an_empty_change (0.193s)
FORGEL_TEST_EVENT {"duration": 0.192964, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_a_task_without_own_work_is_reviewed_as_an_empty_change", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_reviewing_the_same_task_twice_shows_the_same_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_reviewing_the_same_task_twice_shows_the_same_change", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_reviewing_the_same_task_twice_shows_the_same_change (1.441s)
FORGEL_TEST_EVENT {"duration": 1.440581, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_reviewing_the_same_task_twice_shows_the_same_change", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_lists_the_task_s_own_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_lists_the_task_s_own_files", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_lists_the_task_s_own_files (0.094s)
FORGEL_TEST_EVENT {"duration": 0.093597, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_lists_the_task_s_own_files", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_says_when_the_task_has_no_own_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_says_when_the_task_has_no_own_change", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_says_when_the_task_has_no_own_change (0.094s)
FORGEL_TEST_EVENT {"duration": 0.093966, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_agent_report_says_when_the_task_has_no_own_change", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_the_own_change_is_the_net_of_the_task_s_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_own_change_is_the_net_of_the_task_s_commits", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_the_own_change_is_the_net_of_the_task_s_commits (0.801s)
FORGEL_TEST_EVENT {"duration": 0.801217, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_own_change_is_the_net_of_the_task_s_commits", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_the_report_names_the_file_of_an_unrelated_own_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_report_names_the_file_of_an_unrelated_own_change", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_the_report_names_the_file_of_an_unrelated_own_change (0.782s)
FORGEL_TEST_EVENT {"duration": 0.781839, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_report_names_the_file_of_an_unrelated_own_change", "type": "test_finish"}
running tests.test_task_review_own_change.OwnChangeTest.test_the_reviewed_change_leaves_out_work_between_its_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_reviewed_change_leaves_out_work_between_its_commits", "type": "test_start"}
passed tests.test_task_review_own_change.OwnChangeTest.test_the_reviewed_change_leaves_out_work_between_its_commits (1.056s)
FORGEL_TEST_EVENT {"duration": 1.056166, "status": "passed", "test": "tests.test_task_review_own_change.OwnChangeTest.test_the_reviewed_change_leaves_out_work_between_its_commits", "type": "test_finish"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_newer_published_version_replaces_the_planning_value
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_newer_published_version_replaces_the_planning_value", "type": "test_start"}
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_newer_published_version_replaces_the_planning_value (0.385s)
FORGEL_TEST_EVENT {"duration": 0.385107, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_newer_published_version_replaces_the_planning_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_stopped_before_work_begins_fixes_its_version_on_resume", "type": "test_start"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_stopped_before_work_begins_fixes_its_version_on_resume
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_stopped_before_work_begins_fixes_its_version_on_resume (0.382s)
FORGEL_TEST_EVENT {"duration": 0.382455, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_stopped_before_work_begins_fixes_its_version_on_resume", "type": "test_finish"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_that_never_starts_presents_no_released_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_that_never_starts_presents_no_released_version", "type": "test_start"}
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_that_never_starts_presents_no_released_version (0.262s)
FORGEL_TEST_EVENT {"duration": 0.261625, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_a_release_that_never_starts_presents_no_released_version", "type": "test_finish"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_active_work_begins_with_the_version_from_the_latest_available
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_active_work_begins_with_the_version_from_the_latest_available", "type": "test_start"}
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_active_work_begins_with_the_version_from_the_latest_available (0.277s)
FORGEL_TEST_EVENT {"duration": 0.277354, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_active_work_begins_with_the_version_from_the_latest_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_pause_and_resume_keep_the_version_fixed_at_start", "type": "test_start"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_pause_and_resume_keep_the_version_fixed_at_start
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_pause_and_resume_keep_the_version_fixed_at_start (0.375s)
FORGEL_TEST_EVENT {"duration": 0.374897, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_pause_and_resume_keep_the_version_fixed_at_start", "type": "test_finish"}
running tests.test_release_version_timing.ReleaseVersionTimingTest.test_the_fixed_version_stays_for_the_rest_of_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_the_fixed_version_stays_for_the_rest_of_the_release", "type": "test_start"}
passed tests.test_release_version_timing.ReleaseVersionTimingTest.test_the_fixed_version_stays_for_the_rest_of_the_release (0.903s)
FORGEL_TEST_EVENT {"duration": 0.903079, "status": "passed", "test": "tests.test_release_version_timing.ReleaseVersionTimingTest.test_the_fixed_version_stays_for_the_rest_of_the_release", "type": "test_finish"}
running tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own", "type": "test_start"}
passed tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own (0.816s)
FORGEL_TEST_EVENT {"duration": 0.815611, "status": "passed", "test": "tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own", "type": "test_finish"}
running tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed", "type": "test_start"}
passed tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed (0.301s)
FORGEL_TEST_EVENT {"duration": 0.300905, "status": "passed", "test": "tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed", "type": "test_finish"}
running tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state", "type": "test_start"}
passed tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state (0.098s)
FORGEL_TEST_EVENT {"duration": 0.098165, "status": "passed", "test": "tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state", "type": "test_finish"}
running tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts", "type": "test_start"}
passed tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts (0.467s)
FORGEL_TEST_EVENT {"duration": 0.466636, "status": "passed", "test": "tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported", "type": "test_start"}
running tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported
passed tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported (0.301s)
FORGEL_TEST_EVENT {"duration": 0.300697, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress (0.529s)
FORGEL_TEST_EVENT {"duration": 0.52907, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live (0.317s)
FORGEL_TEST_EVENT {"duration": 0.317251, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking (0.150s)
FORGEL_TEST_EVENT {"duration": 0.149757, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens (0.300s)
FORGEL_TEST_EVENT {"duration": 0.29999, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported (0.483s)
FORGEL_TEST_EVENT {"duration": 0.483152, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs (0.316s)
FORGEL_TEST_EVENT {"duration": 0.31589, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result (0.303s)
FORGEL_TEST_EVENT {"duration": 0.303293, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result", "type": "test_finish"}
running tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates", "type": "test_start"}
passed tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates (0.303s)
FORGEL_TEST_EVENT {"duration": 0.302885, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates", "type": "test_finish"}
running tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered", "type": "test_start"}
passed tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered (0.308s)
FORGEL_TEST_EVENT {"duration": 0.307524, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered", "type": "test_finish"}
running tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status", "type": "test_start"}
passed tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status (0.319s)
FORGEL_TEST_EVENT {"duration": 0.318979, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository (0.764s)
FORGEL_TEST_EVENT {"duration": 0.76354, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing (0.673s)
FORGEL_TEST_EVENT {"duration": 0.672903, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task (0.698s)
FORGEL_TEST_EVENT {"duration": 0.697815, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release (1.122s)
FORGEL_TEST_EVENT {"duration": 1.121679, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate (1.328s)
FORGEL_TEST_EVENT {"duration": 1.328217, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation (0.933s)
FORGEL_TEST_EVENT {"duration": 0.933275, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active (0.791s)
running tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied
FORGEL_TEST_EVENT {"duration": 0.790557, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied (0.656s)
FORGEL_TEST_EVENT {"duration": 0.655803, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits
passed tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits (1.090s)
FORGEL_TEST_EVENT {"duration": 1.089884, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned (0.642s)
running tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.641924, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned (0.668s)
FORGEL_TEST_EVENT {"duration": 0.668023, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes (3.232s)
FORGEL_TEST_EVENT {"duration": 3.232488, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped (0.652s)
FORGEL_TEST_EVENT {"duration": 0.651673, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work (0.638s)
FORGEL_TEST_EVENT {"duration": 0.638218, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller (0.858s)
FORGEL_TEST_EVENT {"duration": 0.857903, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff (0.647s)
FORGEL_TEST_EVENT {"duration": 0.646521, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work (0.695s)
FORGEL_TEST_EVENT {"duration": 0.694781, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks (0.707s)
FORGEL_TEST_EVENT {"duration": 0.707306, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task (0.678s)
FORGEL_TEST_EVENT {"duration": 0.677555, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task (0.628s)
FORGEL_TEST_EVENT {"duration": 0.627997, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.680251, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only (0.680s)
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available (1.202s)
FORGEL_TEST_EVENT {"duration": 1.201853, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly (0.627s)
FORGEL_TEST_EVENT {"duration": 0.626615, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused (0.718s)
FORGEL_TEST_EVENT {"duration": 0.717879, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision (0.607s)
FORGEL_TEST_EVENT {"duration": 0.60727, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported (0.663s)
FORGEL_TEST_EVENT {"duration": 0.662995, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository
passed tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository (0.617s)
FORGEL_TEST_EVENT {"duration": 0.617434, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned (0.663s)
FORGEL_TEST_EVENT {"duration": 0.663167, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned (0.664s)
FORGEL_TEST_EVENT {"duration": 0.663544, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.640398, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor (0.640s)
running tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned (0.631s)
FORGEL_TEST_EVENT {"duration": 0.63119, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository (1.064s)
FORGEL_TEST_EVENT {"duration": 1.063916, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it (0.629s)
FORGEL_TEST_EVENT {"duration": 0.628858, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited (0.549s)
FORGEL_TEST_EVENT {"duration": 0.548663, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work
passed tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work (0.600s)
FORGEL_TEST_EVENT {"duration": 0.600067, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed (0.543s)
FORGEL_TEST_EVENT {"duration": 0.543215, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves
passed tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves (1.021s)
FORGEL_TEST_EVENT {"duration": 1.02092, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation (0.910s)
FORGEL_TEST_EVENT {"duration": 0.90962, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest (1.268s)
FORGEL_TEST_EVENT {"duration": 1.268305, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks (0.632s)
FORGEL_TEST_EVENT {"duration": 0.631788, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled (0.600s)
FORGEL_TEST_EVENT {"duration": 0.600457, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason (0.575s)
FORGEL_TEST_EVENT {"duration": 0.574525, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both (1.535s)
FORGEL_TEST_EVENT {"duration": 1.534911, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task (0.626s)
FORGEL_TEST_EVENT {"duration": 0.625868, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task (0.595s)
FORGEL_TEST_EVENT {"duration": 0.59529, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait
passed tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait (0.677s)
FORGEL_TEST_EVENT {"duration": 0.676783, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work (0.596s)
FORGEL_TEST_EVENT {"duration": 0.596228, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding
passed tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding (0.667s)
FORGEL_TEST_EVENT {"duration": 0.667169, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train (0.588s)
FORGEL_TEST_EVENT {"duration": 0.587815, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task (0.553s)
FORGEL_TEST_EVENT {"duration": 0.553456, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release (0.560s)
FORGEL_TEST_EVENT {"duration": 0.559533, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision (0.709s)
FORGEL_TEST_EVENT {"duration": 0.708696, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit (0.604s)
FORGEL_TEST_EVENT {"duration": 0.604116, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused (1.190s)
FORGEL_TEST_EVENT {"duration": 1.190013, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit (0.691s)
FORGEL_TEST_EVENT {"duration": 0.690754, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding (0.755s)
FORGEL_TEST_EVENT {"duration": 0.754695, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running
FORGEL_TEST_EVENT {"duration": 0.666655, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running (0.667s)
running tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588734, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller (0.641s)
FORGEL_TEST_EVENT {"duration": 0.641128, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused (0.573s)
FORGEL_TEST_EVENT {"duration": 0.572567, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused (0.635s)
FORGEL_TEST_EVENT {"duration": 0.634755, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context (0.716s)
FORGEL_TEST_EVENT {"duration": 0.715987, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately
passed tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately (0.680s)
FORGEL_TEST_EVENT {"duration": 0.680234, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected
passed tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected (0.612s)
FORGEL_TEST_EVENT {"duration": 0.612202, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents (0.621s)
FORGEL_TEST_EVENT {"duration": 0.620915, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks (0.546s)
FORGEL_TEST_EVENT {"duration": 0.54648, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller (0.764s)
FORGEL_TEST_EVENT {"duration": 0.76351, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused (0.643s)
FORGEL_TEST_EVENT {"duration": 0.642702, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used
passed tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used (1.140s)
FORGEL_TEST_EVENT {"duration": 1.140056, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried (0.603s)
FORGEL_TEST_EVENT {"duration": 0.603152, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor (0.584s)
FORGEL_TEST_EVENT {"duration": 0.583586, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request (0.616s)
FORGEL_TEST_EVENT {"duration": 0.615765, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588595, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity
passed tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity (0.584s)
FORGEL_TEST_EVENT {"duration": 0.583941, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure (0.570s)
FORGEL_TEST_EVENT {"duration": 0.570071, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog
passed tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog (0.622s)
FORGEL_TEST_EVENT {"duration": 0.622457, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks (0.540s)
FORGEL_TEST_EVENT {"duration": 0.540396, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set (0.572s)
FORGEL_TEST_EVENT {"duration": 0.572412, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event
passed tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event (0.530s)
FORGEL_TEST_EVENT {"duration": 0.530346, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task (15.813s)
FORGEL_TEST_EVENT {"duration": 15.812654, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings (17.390s)
running tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees
FORGEL_TEST_EVENT {"duration": 17.390367, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees (0.674s)
FORGEL_TEST_EVENT {"duration": 0.674268, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files (1.050s)
FORGEL_TEST_EVENT {"duration": 1.050094, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework (0.579s)
FORGEL_TEST_EVENT {"duration": 0.578624, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only (0.663s)
FORGEL_TEST_EVENT {"duration": 0.663132, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set
passed tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set (0.537s)
FORGEL_TEST_EVENT {"duration": 0.536538, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller (0.561s)
FORGEL_TEST_EVENT {"duration": 0.561395, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused
passed tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused (0.571s)
FORGEL_TEST_EVENT {"duration": 0.571287, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing (0.605s)
FORGEL_TEST_EVENT {"duration": 0.604596, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan (0.515s)
FORGEL_TEST_EVENT {"duration": 0.515255, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release (1.360s)
FORGEL_TEST_EVENT {"duration": 1.360397, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code (0.631s)
FORGEL_TEST_EVENT {"duration": 0.631456, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings (3.014s)
FORGEL_TEST_EVENT {"duration": 3.01387, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line (0.584s)
FORGEL_TEST_EVENT {"duration": 0.583622, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck (2.672s)
FORGEL_TEST_EVENT {"duration": 2.672256, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict (0.677s)
FORGEL_TEST_EVENT {"duration": 0.676889, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits (0.663s)
FORGEL_TEST_EVENT {"duration": 0.662893, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer (0.680s)
FORGEL_TEST_EVENT {"duration": 0.679801, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings (0.648s)
FORGEL_TEST_EVENT {"duration": 0.648295, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state (0.538s)
FORGEL_TEST_EVENT {"duration": 0.537768, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default (0.516s)
FORGEL_TEST_EVENT {"duration": 0.516094, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement (0.579s)
FORGEL_TEST_EVENT {"duration": 0.578558, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action (0.670s)
FORGEL_TEST_EVENT {"duration": 0.670219, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page (0.670s)
FORGEL_TEST_EVENT {"duration": 0.670389, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap (1.346s)
FORGEL_TEST_EVENT {"duration": 1.346468, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix (0.870s)
FORGEL_TEST_EVENT {"duration": 0.870211, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors (0.676s)
FORGEL_TEST_EVENT {"duration": 0.675628, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged (0.678s)
FORGEL_TEST_EVENT {"duration": 0.677674, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs (0.713s)
FORGEL_TEST_EVENT {"duration": 0.71262, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict (0.811s)
FORGEL_TEST_EVENT {"duration": 0.810757, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release (0.694s)
FORGEL_TEST_EVENT {"duration": 0.69372, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix (0.621s)
FORGEL_TEST_EVENT {"duration": 0.620975, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context (0.596s)
FORGEL_TEST_EVENT {"duration": 0.596055, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement (0.629s)
FORGEL_TEST_EVENT {"duration": 0.628782, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases (0.992s)
FORGEL_TEST_EVENT {"duration": 0.992229, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs (1.108s)
FORGEL_TEST_EVENT {"duration": 1.107651, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings (0.873s)
FORGEL_TEST_EVENT {"duration": 0.872919, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page (0.944s)
FORGEL_TEST_EVENT {"duration": 0.943672, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision (0.832s)
FORGEL_TEST_EVENT {"duration": 0.831744, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict (0.804s)
FORGEL_TEST_EVENT {"duration": 0.803892, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools (0.783s)
FORGEL_TEST_EVENT {"duration": 0.782728, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk (0.841s)
FORGEL_TEST_EVENT {"duration": 0.841278, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission (0.729s)
FORGEL_TEST_EVENT {"duration": 0.728884, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text (0.732s)
FORGEL_TEST_EVENT {"duration": 0.732281, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools (0.693s)
FORGEL_TEST_EVENT {"duration": 0.69282, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error (0.749s)
FORGEL_TEST_EVENT {"duration": 0.748812, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error (0.638s)
FORGEL_TEST_EVENT {"duration": 0.638146, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release
passed tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release (1.122s)
FORGEL_TEST_EVENT {"duration": 1.122202, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it (0.672s)
FORGEL_TEST_EVENT {"duration": 0.67199, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks (0.620s)
FORGEL_TEST_EVENT {"duration": 0.61986, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs
passed tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs (0.665s)
FORGEL_TEST_EVENT {"duration": 0.664979, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit
passed tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit (0.698s)
FORGEL_TEST_EVENT {"duration": 0.698478, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions (0.758s)
FORGEL_TEST_EVENT {"duration": 0.758085, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree (23.087s)
FORGEL_TEST_EVENT {"duration": 23.08675, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state (1.088s)
FORGEL_TEST_EVENT {"duration": 1.087605, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release (0.593s)
FORGEL_TEST_EVENT {"duration": 0.593189, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_version_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_version_rules (0.545s)
FORGEL_TEST_EVENT {"duration": 0.54524, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_finish"}

----------------------------------------------------------------------
Ran 239 tests in 197.205s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 239, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: audit_verdict_gate|verdict_gate|AuditVerdictGate @ . — locate the audit verdict gate implementation
- search_files: def _release_audit|def release_audit|def run_release_audit|def audit_release @ . — locate release audit entry point
- search_files: alpha\.|final_version|finalizer|replace_alpha @ . — locate final versioning step
- search_files: def review_task|def _review|def task_review|reviewer @ . — locate reviewer flow
- read_file: src/forgel/release_train.py — read the audit verdict gate and audit_release flow
- read_file: src/forgel/task_review.py — read the task review flow
- read_file: src/forgel/prerelease.py — read final versioning step
- read_file: src/forgel/release_train.py — read the rest of audit_release and publication flow
- read_file: src/forgel/release_train.py — read gate prompt and action declarations
- search_files: AUDIT_VERDICT_GATE_PROMPT|AUDIT_VERDICT_GATE_DECLARATION|_parse_audit|_render_audit|_write_audit_coverage @ src/forgel — find gate prompt, audit parsing and rendering
- search_files: reinvoked_for|failing_evidence|gate_returns|_audit_findings_problem|_audit_coverage_problem @ src/forgel — find existing re-ask and findings validation logic
- search_files: def run_task_review|blocking|def _parse_review|verdict @ src/forgel/task_review.py — locate review verdict validation in task_review
- read_file: src/forgel/release_train.py — read audit prompt, gate prompt, action declaration
- read_file: src/forgel/release_train.py — read audit parse, coverage and rendering
- read_file: src/forgel/task_review.py — read review parsing and run flow
- search_files: def _audit_observation|def _run_chunk_reviews|def _audit_findings_problem|def _audit_routing_correction|def _reinvoke|reinvoke @ src/forgel/release_train.py — locate observation, chunk reviews, findings problem, reinvoke logic
- search_files: prerelease|finalizer|finalised|finalized|replacements @ src/forgel/release_train.py — locate release record reporting of finalization
- search_files: class .*Test|def test_.*gate|def test_.*audit|def test_.*review @ tests/test_release_train.py — list audit and gate tests in release train
- read_file: tests/test_task_review.py — inspect task review test structure
- read_file: src/forgel/release_train.py — read audit observation builder
- read_file: src/forgel/release_train.py — read findings problem and routing correction
- read_file: tests/test_release_train.py — read existing gate tests
- read_file: src/forgel/release_train.py — read release record rendering and finalization
- read_file: src/forgel/release_train.py — read release finalization step
- read_file: src/forgel/prerelease.py — read finalize_versions implementation
- read_file: tests/test_release_train.py — read gate policy tests
- read_file: tests/test_activity_stream.py — read reporting test for audit and finalizer
- read_file: src/forgel/release_train.py — read chunk reviewer helper flow
- search_files: class ContextWindow|def render\(|PAGE_CHARS @ src/forgel — find context window rendering
- search_files: PASS_AUDIT|FAIL_AUDIT|MINOR_AUDIT|GATE_AGREE|GATE_RETURN|def _audit_with_results|class ScriptedModelClient|class _GateToolClient @ tests/test_release_train.py — read test fixtures for audit and gate
- search_files: acceptance_evidence|"acceptance"|result.get\("acceptance"\)|acceptance": @ src/forgel — find task acceptance evidence fields
- read_file: tests/test_release_train.py — read test fixtures and audit helper
- read_file: tests/test_release_train.py — read audit test helper
- read_file: src/forgel/context_window.py — read context window render behavior
- search_files: def _review_prompt|def _expected_acceptance|acceptance @ src/forgel/task_review.py — find review prompt task context
- read_file: src/forgel/task_review.py — read review prompt and task context
- read_file: tests/test_task_review.py — read task review tests
- read_file: tests/test_task_review.py — read remaining task review tests
- read_file: tests/test_task_review.py — read remaining task review tests
- search_files: class ScriptedModelClient @ src/forgel/model.py — find scripted model client for tests
- read_file: src/forgel/model.py — read ScriptedModelClient behavior
- search_files: release\.md|audit\.md|versions_finalized|_render_release_record @ tests — find tests of release record and audit report
- search_files: class TaskQAResult|checks.*=|\"checks\" @ src/forgel/task_qa.py — find QA result structure for task check outcomes
- search_files: def _task_revision|def _release_scope|release\["audit"\]|audit.get\("verdict_gate"\) @ src/forgel — find release audit record validation and routing
- read_file: src/forgel/release_train.py — read audit prompt and result schema
- search_files: coverage|evidence @ src/forgel/release_train.py — find coverage validation
- search_files: def list_releases|def plan_release|"audit":|audit = \{ @ src/forgel/release_train.py — inspect release record initialization
- read_file: src/forgel/release_train.py — read audit prompt rules on coverage and evidence
- read_file: src/forgel/release_train.py — read release audit record initialization
- read_file: src/forgel/release_train.py — read release publish audit validation
- read_file: src/forgel/release_train.py — read publication audit completeness check
- search_files: verdict gate|audit verdict|validity|re-ask|reask|alpha versions|release record @ docs/engine-behaviour.md — read documented expected behaviour for the gate and flow
- search_files: verdict gate|audit verdict gate|audit_release|_audit_verdict_gate|finalize_versions @ PLAN.md — find plan notes describing the delivered gate
- search_files: audit verdict|verdict_gate|finalize_versions|replacements @ docs — find docs mentioning the gate and finalizer reporting
- read_file: docs/engine-behaviour.md — read documented release behaviour
- read_file: docs/engine-behaviour-audit.md — read audit behaviour notes
- read_file: src/forgel/release_train.py — check imports and avoid circular dependency
- search_files: from \.task_review|import task_review @ src/forgel — check module dependencies for shared validator
- read_file: src/forgel/task_qa.py — read QA result structure
- search_files: def _accepted|def release_tasks|def _release_scope @ src/forgel/release_train.py — read accepted and release scope helpers
- read_file: tests/test_release_train.py — check coverage test and _split_release helper
- search_files: def _split_release|def _release_split|acceptance": \[|create_task\( @ tests/test_release_train.py — find audit test tasks and their acceptance criteria
- read_file: tests/test_release_train.py — read publication tests and task setups
- read_file: tests/test_release_train.py — read multi-task release audit test setup
- read_file: tests/test_release_train.py — read split release helper
- search_files: run_task_review|process_task_result\(|_review_prompt\( @ tests — find all tests exercising task review verdicts
- search_files: "verdict": "pass"|"verdict":"pass"|"verdict": "fail" @ tests — find review verdict fixtures
- search_files: def _expected_acceptance|_expected_acceptance\( @ src/forgel/task_review.py — check expected acceptance helper usage
- read_file: tests/test_activity_stream.py — read activity stream review fixture
- read_file: tests/test_task_review_own_change.py — read own change review fixtures and tests
- read_file: tests/test_task_review_own_change.py — read own change review tests
- read_file: tests/test_pending_messages.py — read pending message review test
- read_file: tests/test_release_version_timing.py — read version timing test fixtures
- read_file: tests/e2e/run_control_e2e.py — check e2e audit/review fixture compatibility
- read_file: tests/e2e/run_release_session_e2e.py — check release session e2e verdict fixture
- read_file: tests/e2e/run_self_hosting_e2e.py — check self hosting e2e verdict fixture
- read_file: tests/test_release_version_timing.py — check version timing release fixture and audit usage
- search_files: The fixture offers|acceptance|PLANNED|TASK @ tests/e2e/run_control_e2e.py — check e2e task acceptance and audit fixture
- search_files: audit.*PASS|AUDIT|verdict_gate|finalize_versions|replacements|release.md|audit.md @ tests/e2e/run_control_e2e.py — check e2e expectations for release record and audit
- search_files: _review_verdict|acceptance_items|audit @ tests/e2e/run_release_session_e2e.py — check release session e2e audit response
- read_file: tests/test_task_review_own_change.py — check own change test task acceptance
- read_file: tests/test_activity_stream.py — check activity stream review tests
- read_file: tests/test_activity_stream.py — check activity stream second review test
- search_files: PASS_REVIEW|run_task_review|review_verdict @ tests — find all review fixture consumers
- search_files: def _task\(|def _plan_spec|acceptance @ tests/test_activity_stream.py — find task acceptance in activity stream tests
- read_file: tests/test_e2e.py — read e2e test of review verdict helper
- search_files: acceptance|PASS_REVIEW|review @ tests/e2e/run_self_hosting_e2e.py — check self hosting e2e acceptance alignment
- read_file: tests/test_activity_stream.py — read activity stream task helper
- read_file: tests/test_activity_stream.py — see task creation before review in activity stream test
- read_file: tests/e2e/run_release_session_e2e.py — see how e2e parses acceptance criteria from prompt
- read_file: src/forgel/release_train.py — check release_tasks includes cancelled tasks or not
- read_file: src/forgel/release_train.py — read release processing before audit for items and status
- search_files: active =|items = \[|release_tasks\(layout, release_id\) @ src/forgel/release_train.py — find how release items exclude cancelled tasks
- read_file: src/forgel/release_train.py — read items and active task filtering in process_releases
- read_file: src/forgel/release_train.py — read task accepted helper
- read_file: src/forgel/release_train.py — read task revision and release scope helpers
- read_file: src/forgel/release_train.py — read finalize_release start and release loading
- read_file: src/forgel/release_train.py — read finalize_release beginning and release loading
- read_file: tests/e2e/run_control_e2e.py — check e2e model responses for audit gate
- search_files: _audited\(|"audit": \{|audit= @ tests — find tests that record audit without gate
- search_files: _audit_verdict_gate|verdict_gate|GATE|gate @ tests/e2e — check e2e handling of the audit verdict gate
- search_files: GATE|gate|decision.*agree @ tests/e2e/run_release_session_e2e.py — check release session e2e gate decision responses
- read_file: environment.yaml — check declared e2e commands and scenarios
- search_files: def installed_engine|installed_engine\( @ tests/e2e/run_control_e2e.py — understand how control e2e runs the engine and audit gate
- search_files: verdict_gate|_audit_verdict_gate|AUDIT_VERDICT_GATE|installed_engine @ tests/e2e/run_release_session_e2e.py — check whether release session e2e handles gate prompts
- read_file: tests/e2e/run_control_e2e.py — read installed_engine helper in control e2e
- search_files: audit verdict gate|review the audit result|agree|return.*errors|decision.*agree @ tests/e2e — find e2e gate response handling
- read_file: tests/e2e/run_release_session_e2e.py — read release session e2e bridge dispatch by system prompt
- search_files: You audit a completed release|audit verdict|AUDIT_MARKER|release auditor|GATE_PROMPT|You review one release audit @ tests/e2e — check e2e audit and gate prompt markers
- search_files: You review one release audit|AUDIT_VERDICT_GATE_PROMPT|release auditor @ tests — check unit e2e references to gate prompt
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate'] — confirm current gate behavior in a single test
- run: ['python3', 'tests/e2e/run_control_e2e.py', 'control_extraction'] — check current e2e control scenario compatibility with gate behavior
- read_file: src/forgel/task_qa.py — verify QA checks stored in task result
- read_file: tests/test_release_train.py — read existing audit invalid verdict tests
- search_files: ## Repositories|Finalized:|release\.md|_repo_record|# Release  @ tests — check existing assertions on release record text
- search_files: def _repo_record @ src/forgel/release_train.py — find repo release record renderer
- read_file: src/forgel/release_train.py — read repo release record renderer
- search_files: finalize_release\( @ tests — find tests calling finalize_release directly
- search_files: _unpublished_reason|not published.*audit|no verdict for this change set @ tests — find tests of publication refusal
- search_files: finalize_versions|prerelease @ tests — find tests of prerelease finalization
- search_files: def _release\(|process_releases\( @ tests/test_release_train.py — count process_releases tests and helper usage
- read_file: tests/test_prerelease.py — read existing finalize_versions test
- write_file: src/forgel/verdict_gate.py — create shared validity judgement for audit and review results
- edit_file: src/forgel/release_train.py — limit the gate prompt to validity against recorded evidence
- edit_file: src/forgel/release_train.py — import the shared verdict validity module
- edit_file: src/forgel/release_train.py — add deterministic audit validity check before the model gate
- edit_file: src/forgel/release_train.py — reset gate history for each audit attempt
- edit_file: src/forgel/release_train.py — judge every audit result against recorded evidence and record the gate decision
- edit_file: src/forgel/release_train.py — render the audit result, gate decision and re-ask errors in the audit report
- edit_file: src/forgel/release_train.py — include the gate section in the rendered audit report
- edit_file: src/forgel/release_train.py — report the audit, gate decision, re-ask errors and final versioning in the release record
- edit_file: src/forgel/release_train.py — refuse publication unless the recorded audit result passed the verdict gate
- edit_file: src/forgel/prerelease.py — record that the final versioning step ran with no alpha tokens
- edit_file: src/forgel/prerelease.py — record the internal alpha versions replaced by the final version
- edit_file: src/forgel/task_review.py — import the shared verdict validity module in the reviewer flow
- edit_file: src/forgel/task_review.py — state that a contradictory review verdict is returned rather than silently flipped
- edit_file: src/forgel/task_review.py — keep a contradictory pass verdict so the gate can reject it with concrete errors
- edit_file: src/forgel/task_review.py — judge a review result against its acceptance criteria and recorded check outcomes
- read_file: src/forgel/task_review.py — read review loop region to edit
- edit_file: src/forgel/task_review.py — reject a contradictory review result and ask the reviewer again with concrete errors
- edit_file: src/forgel/task_review.py — record only a review that passed the validity check
- run: ['python3', '-m', 'unittest', 'tests.test_task_review'] — see which task review tests need fixture alignment for the new validity check
- run: ['python3', '-m', 'unittest', 'tests.test_task_review_own_change'] — see own-change review test failures under the new validity check
- read_file: tests/test_release_train.py — read release train review fixture tests
- search_files: PASS_REVIEW|REVIEW_PASS|"requirements":|run_task_review @ tests/test_release_train.py — find review fixtures in release train tests
- edit_file: tests/test_task_review.py — align review fixture requirements with the task acceptance criterion
- edit_file: tests/test_task_review_own_change.py — align own-change review fixture with the task acceptance criterion
- edit_file: tests/test_activity_stream.py — align activity stream review fixture with the task acceptance criterion
- search_files: The file exists|The note exists @ tests/test_task_review.py — find tests with acceptance criteria not matching the shared fixture
- edit_file: tests/test_task_review.py — match the shared review fixture criterion in the daemon review test
- edit_file: tests/test_task_review.py — match the shared review fixture criterion in the stopped-task test
- read_file: tests/test_task_review.py — read stopped task definitions for exact edit
- edit_file: tests/test_task_review.py — match the shared review fixture criterion in the stopped-task test
- read_file: tests/e2e/run_self_hosting_e2e.py — check self hosting e2e acceptance criterion text
- edit_file: src/forgel/verdict_gate.py — match review criteria whose wording differs only by trailing punctuation
- run: ['python3', '-m', 'unittest', 'tests.test_task_review'] — verify task review tests after fixture alignment
- run: ['python3', '-m', 'unittest', 'tests.test_task_review_own_change'] — verify own-change review tests after fixture alignment
- run: ['python3', '-m', 'unittest', 'tests.test_release_train'] — find release-train tests that need alignment and verify gate integration
- read_file: tests/test_release_train.py — read unroutable finding re-ask test
- read_file: tests/test_release_train.py — read old recheck and gate tests to replace
- read_file: tests/test_release_train.py — read gate and audit report tests to adapt
- read_file: tests/test_release_train.py — read publication refusal and blocking finding tests using _audited
- edit_file: tests/test_release_train.py — record gate agreement in the manually audited test fixture
- edit_file: tests/test_release_train.py — adapt the unroutable finding test to the deterministic gate re-ask
- edit_file: tests/test_release_train.py — replace outdated pass-with-failing-check expectations with the gate rejection behavior
- edit_file: tests/test_release_train.py — replace outdated gate and audit-report expectations with the new validity behavior
- edit_file: tests/test_release_train.py — keep the resume test valid under the gate by returning a fail that does not contradict the failing check
- read_file: tests/test_release_train.py — read chunk review test setup for parity test
- read_file: tests/test_release_train.py — check test imports for adding report and prerelease tests
- edit_file: tests/test_release_train.py — add integration tests for every audit gate rejection and reporting rule
- edit_file: tests/test_release_train.py — import the release record renderer for reporting coverage
- edit_file: tests/test_release_train.py — verify the real publication path writes the audit and finalization report
- edit_file: tests/test_prerelease.py — assert the final versioning step records the alpha versions it replaced
- edit_file: tests/test_task_review.py — add reviewer validity tests for every rejection rule and re-ask behavior
- write_file: tests/test_verdict_gate.py — cover the shared validity check rules with focused tests
- run: ['python3', '-m', 'unittest', 'tests.test_verdict_gate', 'tests.test_prerelease'] — verify the shared gate unit tests and finalization record
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned', 'tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context', 'tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it', 'tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor', 'tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected', 'tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors', 'tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code', 'tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck', 'tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor'] — verify updated release audit gate tests
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned', 'tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned', 'tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned', 'tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned', 'tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit', 'tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision', 'tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only', 'tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions', 'tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository', 'tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing', 'tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files', 'tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused', 'tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly', 'tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation'] — verify new audit gate tests and updated publication fixtures
- run: ['python3', '-m', 'unittest', 'tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again', 'tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted', 'tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected', 'tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected', 'tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected', 'tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected', 'tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again'] — verify new reviewer validity tests
- search_files: release_finalize|finalize_release\(|process_releases\( @ tests — find other test modules that publish releases or record audit verdicts
- search_files: "audit": @ tests — find manually recorded audit fixtures in other tests
- read_file: tests/test_release_version_timing.py — check version timing release publication fixture
- read_file: tests/test_runtime_ops.py — check runtime ops release finalize test fixture
- run: ['python3', '-m', 'unittest', 'tests.test_release_version_timing.ReleaseVersionTimingTest.test_the_fixed_version_stays_for_the_rest_of_the_release'] — check whether the version timing publication test needs a gate response
- run: ['python3', '-m', 'unittest', 'tests.test_activity_stream'] — run activity stream tests after review fixture change
- search_files: ScriptedModelClient\(\[PASS_AUDIT\] @ tests — find tests that omit the gate response after an audit pass
- search_files: ScriptedModelClient\(\[.*PASS_AUDIT.*\]\) @ tests — find any other audit pass scripted responses
- edit_file: tests/test_activity_stream.py — give the activity stream audit test a gate response
- edit_file: tests/test_activity_stream.py — include the gate response in the activity stream audit test
- edit_file: tests/test_release_version_timing.py — give the version timing publication test a gate response
- edit_file: tests/test_release_version_timing.py — include the gate response in the version timing publication test
- search_files: verdict.*skipped|\"skipped\" @ src/forgel/task_qa.py — check whether skipped QA checks are recorded in task results
- edit_file: src/forgel/verdict_gate.py — reject a pass whose coverage row names no acceptance criterion
- run: ['python3', '-m', 'unittest', 'tests.test_release_version_timing', 'tests.test_activity_stream'] — verify version timing and activity stream tests with gate responses
- run: ['python3', '-m', 'unittest', 'tests.test_release_train'] — re-run the full release train test module after updates
- search_files: process_task_result\( @ tests — find other tests that run the reviewer flow
- search_files: "verdict": "pass".*requirements|REVIEW = |REVIEW_PASS|review_response @ tests/test_daemon.py — check daemon test review fixtures
- search_files: "requirements":|"verdict": "pass" @ tests/test_runtime_ops.py — check runtime ops review fixtures
- edit_file: docs/engine-behaviour.md — document the delivered verdict gate and reviewer validity behavior
- edit_file: docs/engine-behaviour.md — update the release advance acceptance statements to the verdict gate and reporting
- edit_file: tests/test_verdict_gate.py — cover the coverage-row criterion requirement in the gate tests
- edit_file: tests/test_verdict_gate.py — cover the coverage-row criterion requirement in the audit gate tests
- run: ['python3', '-m', 'unittest', 'tests.test_verdict_gate', 'tests.test_prerelease', 'tests.test_task_review', 'tests.test_task_review_own_change', 'tests.test_release_version_timing', 'tests.test_activity_stream', 'tests.test_release_train'] — run the full set of tests covering the gate, reviewer flow and reporting
- read_file: Makefile — check lint/format commands expected by the repository
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel', 'tests/test_verdict_gate.py'] — syntax-check the changed Python modules
- read_file: src/forgel/task_qa.py — check whether disabled e2e leaves a skipped check in the task record
- read_file: src/forgel/task_qa.py — inspect QA checks verdicts for review-only criteria
- search_files: complete_with_tools|supports_tools|ActionDeclaration|native @ src/forgel/task_review.py — check whether task reviewer has a native action path
- search_files: review_result|native tools|task reviewer @ src/forgel/runtime_model.py — check process model statement about reviewer native tools
- run: ['make', 'lint'] — run the repository lint target
- search_files: test_a_failing_recorded_check_is_context_not_a_runtime_recheck|test_a_pass_with_a_failing_check_is_not_repeated_by_the_runtime|test_the_audit_report_has_no_runtime_recheck_section @ tests — confirm the replaced tests are no longer present
- search_files: def test_a_pass_contradicting_a_failing_recorded_check_is_returned|def test_a_pass_with_a_failing_check_is_returned_to_the_auditor|def test_the_audit_report_states_gate_decision_and_reask_errors @ tests/test_release_train.py — confirm the replacement tests are present
- search_files: reconciled with the recorded checks|repeated audit|Recorded check reconciliation|verdict gate|validity check @ docs — check for leftover stale documentation of the old audit check
- search_files: qa.*skipped|task_qa=False|if not settings.task_qa|review.*skipped @ src/forgel/daemon.py — check QA/review status recorded when stages are disabled
- search_files: task_review=False|review.*skipped|skipped.*review @ src/forgel — check review status recorded when review is disabled
- read_file: src/forgel/task_review.py — read review skipped recording to know fields present
- read_file: src/forgel/daemon.py — read task QA/review stage handling for disabled settings
- edit_file: src/forgel/verdict_gate.py — require recorded review and QA evidence for a release task acceptance criterion
- edit_file: tests/test_release_train.py — record QA and review evidence in the multi-repository audit fixture
- run: ['python3', '-m', 'unittest', 'tests.test_verdict_gate', 'tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both', 'tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate', 'tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned', 'tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository'] — verify the stricter acceptance-evidence gate and affected release tests
