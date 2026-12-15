# Agent Run: Re-invoke the auditor when a test exited non-zero behind a PASS verdict

- Task: `20261215165428_re-invoke-the-auditor-when-a-test-exited`
- Status: `done`
- Repository: `main`
- Steps: 39
- Finished: 2026-12-15T17:49:04+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- One bounded re-invocation happens per audit round; a second PASS while recorded checks failed ends the audit as not passed, blocks the release, and records the failing result as an unresolved blocking defect.
- A re-invoked auditor accounts for a failing result by returning a non-PASS verdict; a fresh PASS while the failure stands is not accepted.
- Recorded run output is parsed for failing checks when resuming an audit from stored runs, so failures survive an earlier model error.
- The audit record gains call and failing-result fields while the auditor result shape and audit report format remain unchanged.
- Documentation was updated in docs/engine-behaviour.md; the historical delivery audit document was left unchanged.

## Test Removals

- tests/test_release_train.py::ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings: replaced -> The old assertion that a single PASS passes a failed audit contradicted D-074; the test now expects the re-invocation and the second verdict, and the new tests test_a_failing_unit_check_behind_pass_reinvokes_the_auditor, test_a_failing_e2e_check_behind_pass_reinvokes_the_auditor and test_a_pass_after_reinvocation_leaves_an_unresolved_defect cover the new rule.

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 39
- Estimated input tokens (all calls): 4207520
- Provider input/output tokens: 5092195 / 52316
- Provider cache hit/miss tokens: 4959488 / 132707
- Estimated prompt at the end: 143908 tokens
- State: not needed

## Specification (`docs/program/specs/20261215165428_re-invoke-the-auditor-when-a-test-exited.md`)

# Task Spec: Re-invoke the auditor when a test exited non-zero behind a PASS verdict

## Document Information

| Field | Value |
|-------|-------|
| Feature | Re-invoke the auditor when a test exited non-zero behind a PASS verdict |
| Project | — |
| Task | `20261215165428_re-invoke-the-auditor-when-a-test-exited` |
| Plan | `20261215162516_fix-immediate-forgel-code-and-release-au` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-15T16:54:28+00:00 |
| Source | Plan `20261215162516_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The release audit records the auditor model's verdict as the audit's result, so when the unit test suites or the program end-to-end runs the audit itself executed exited with failure while the auditor answered PASS, the failed check is not challenged and the release can proceed behind a PASS that contradicts the recorded results.

**Outcome:** After the auditor returns a verdict, the release audit compares it with the recorded unit and end-to-end results of the release. When any of them exited with failure while the verdict is PASS, the auditor is called again with that failing result among its inputs, the earlier PASS never concludes the audit, and a release is never reported as having passed its audit while a failing check stands unaccounted for; for a clean run or a non-PASS verdict nothing changes, and the audit rules and audit result format stay as they are.

## Product Intent

The release audit must never let failing unit or end-to-end tests pass behind a model's PASS verdict, as the owner recorded: after the auditor model gives its verdict, if any unit or end-to-end test exited failing while the verdict was PASS, the runtime must call the auditor again and point out that failure.

## User Experience

During a release audit, when a unit or end-to-end check failed while the auditor says PASS, the auditor is asked again with the failing result in front of it; a release is not reported as passing its audit until the failure is addressed, and nothing changes for a clean run or a normal FAIL verdict.

## Roadmap

—

## Goals

- The release audit compares the auditor's verdict with the recorded unit and end-to-end results.
- A failing check behind a PASS verdict causes the auditor to be asked again with that failing result.
- A release is never reported as having passed its audit while a check failed and the auditor has not accounted for it.
- The audit rules and the audit result format remain unchanged.

## Non-Goals

- Changing the audit rules or the audit result format.
- Splitting an oversized audit change set among reviewer subagents (recorded as a later release).
- Delivering the whole failure context instead of its tail (recorded as a later release).
- Resolving request ambiguities through recorded owner questions and answers (recorded as a later release).
- Moving the end-to-end launch declaration into the acceptance repository (recorded as a later release).
- The client input fix, the three named no-project scenarios and removal of the old no-argument interactive engine client.
- Changing requirement coverage, findings routing, verdict classification, or the publish and finalize decisions.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-074: After the auditor model gives its verdict, if any unit or end-to-end test exited with a non-zero code while the verdict was PASS, the runtime must call the auditor again and point out that failure. | Owner's message 'Новые замечания в работу', item 2; recorded in the user decision log and the product block. |
| — | D-072: All five items of the owner's current message are new work for Forgel and Forgel Code. | Owner's message 'Новые замечания в работу'; recorded in the user decision log. |

## Functional Requirements

- **FR-1**: Verdict reconciliation (comparison) — After the release auditor returns its verdict, the runtime compares that verdict with the recorded results of the unit suites and program end-to-end runs it executed for the audited release, across every repository the release touched.
- **FR-2**: Verdict reconciliation (unchanged paths) — When every recorded unit and end-to-end run succeeded, or when the auditor's verdict is not PASS, the audit proceeds exactly as before this change and the auditor answers once for that verdict.
- **FR-3**: Verdict reconciliation (failing check behind PASS) — When any recorded unit or end-to-end run exited with failure while the auditor's verdict is PASS, the runtime asks the auditor again for the same change set and presents that failing result — the check that failed, its failure outcome and the output the runtime recorded — as part of the auditor's inputs.
- **FR-4**: Re-invocation outcome (first PASS does not conclude) — The earlier PASS never concludes the audit: the audit's result is the verdict the auditor gives after seeing the failing results, and the release is not reported as having passed its audit on the strength of a PASS returned while a check failed.
- **FR-5**: Re-invocation outcome (unaccounted failure) — When the auditor, asked again with the failing result, keeps answering PASS without accounting for that failure, the audit is recorded as not passed, the failing result stays an unresolved release defect, and the release does not proceed on the strength of that PASS; the same re-invocation is not repeated indefinitely.
- **FR-6**: Re-invocation input — Every recorded failing check of the audit run triggers the re-invocation — unit or end-to-end, one or several, in any repository of the release — and all failing results are presented to the auditor together, with the recorded output the audit compared, alongside the unchanged change set and the other audit inputs.
- **FR-7**: Audit invariants (rules and result format) — The audit rules and the audit result format are preserved: the auditor receives the same rules, returns the same verdict, findings and classification shape, and findings are still classified and routed to tasks exactly as before.
- **FR-8**: Audit trace — The audit record of the release shows that the auditor answered more than once when the re-invocation happened and names the failing result that caused it, without changing the audit report format.
- **FR-9**: Audit invariants (other behaviour unchanged) — All other release audit behaviour stays as it was: requirement coverage, findings routing to tasks, verdict classification, publish and finalize decisions, and the single-call audit path for clean runs and failing verdicts.

## User Stories

- As the owner, I want the audit to ask the auditor again when a unit or end-to-end check failed despite a PASS verdict, so a failing gate can never slip through.
- As the owner, I want a release not to be reported as passing its audit on the strength of a PASS that contradicts a failing check, so the release result is trustworthy.
- As the owner, I want the audit rules and result format to stay as they are, so the audit keeps its established meaning.

## Acceptance Criteria

- **AC-1**: With every other check passing and one recorded unit suite exited with failure while the auditor's first answer is a PASS, the audit asks the auditor again and that second request carries the failing unit result; the audit record shows two auditor calls.
- **AC-2**: With every other check passing and one recorded end-to-end run exited with failure while the auditor's first answer is a PASS, the audit asks the auditor again and that second request carries the failing end-to-end result.
- **AC-3**: With all recorded unit and end-to-end runs succeeded and the auditor's first answer a PASS, the auditor answers once and the audit result is the same as before this change.
- **AC-4**: With a recorded failing check and the auditor's first answer a FAIL, the audit takes the FAIL as its result without a second call caused by this rule.
- **AC-5**: When the auditor, asked again with the failing result, keeps answering PASS without accounting for that failure, the audit is recorded as not passed, the failing result remains an unresolved defect, and the release is not reported as having passed its audit.
- **AC-6**: The first PASS never decides the audit while a recorded check failed: the recorded audit outcome follows the last auditor verdict or the unresolved defect, never the first PASS.
- **AC-7**: With several recorded checks failed — unit and end-to-end mixed, across the repositories of the release — one re-invocation carries all of them, and a failing check in any repository of the release triggers it.
- **AC-8**: The audit rules and the audit result format are unchanged: the same rules reach the auditor, the same finding kinds and severities are accepted, and findings are still routed to tasks as before.
- **AC-9**: The audit path for a clean run and for a non-PASS verdict is unchanged, and findings from the re-invoked auditor still route to tasks as before.

## Work Packages

### 1. Verdict reconciliation after the auditor answers
- Verdict reconciliation (comparison) — After the release auditor returns its verdict, the runtime compares that verdict with the recorded results of the unit suites and program end-to-end runs it executed for the audited release, across every repository the release touched.
- Verdict reconciliation (unchanged paths) — When every recorded unit and end-to-end run succeeded, or when the auditor's verdict is not PASS, the audit proceeds exactly as before this change and the auditor answers once for that verdict.
- Verdict reconciliation (failing check behind PASS) — When any recorded unit or end-to-end run exited with failure while the auditor's verdict is PASS, the runtime asks the auditor again for the same change set and presents that failing result — the check that failed, its failure outcome and the output the runtime recorded — as part of the auditor's inputs.
- With every other check passing and one recorded unit suite exited with failure while the auditor's first answer is a PASS, the audit asks the auditor again and that second request carries the failing unit result; the audit record shows two auditor calls.
- With every other check passing and one recorded end-to-end run exited with failure while the auditor's first answer is a PASS, the audit asks the auditor again and that second request carries the failing end-to-end result.
- With all recorded unit and end-to-end runs succeeded and the auditor's first answer a PASS, the auditor answers once and the audit result is the same as before this change.

### 2. Outcome of the re-invocation
- Re-invocation outcome (first PASS does not conclude) — The earlier PASS never concludes the audit: the audit's result is the verdict the auditor gives after seeing the failing results, and the release is not reported as having passed its audit on the strength of a PASS returned while a check failed.
- Re-invocation outcome (unaccounted failure) — When the auditor, asked again with the failing result, keeps answering PASS without accounting for that failure, the audit is recorded as not passed, the failing result stays an unresolved release defect, and the release does not proceed on the strength of that PASS; the same re-invocation is not repeated indefinitely.
- With a recorded failing check and the auditor's first answer a FAIL, the audit takes the FAIL as its result without a second call caused by this rule.
- When the auditor, asked again with the failing result, keeps answering PASS without accounting for that failure, the audit is recorded as not passed, the failing result remains an unresolved defect, and the release is not reported as having passed its audit.
- The first PASS never decides the audit while a recorded check failed: the recorded audit outcome follows the last auditor verdict or the unresolved defect, never the first PASS.

### 3. Input of the re-invocation
- Re-invocation input — Every recorded failing check of the audit run triggers the re-invocation — unit or end-to-end, one or several, in any repository of the release — and all failing results are presented to the auditor together, with the recorded output the audit compared, alongside the unchanged change set and the other audit inputs.
- With several recorded checks failed — unit and end-to-end mixed, across the repositories of the release — one re-invocation carries all of them, and a failing check in any repository of the release triggers it.

### 4. Audit invariants preserved
- Audit invariants (rules and result format) — The audit rules and the audit result format are preserved: the auditor receives the same rules, returns the same verdict, findings and classification shape, and findings are still classified and routed to tasks exactly as before.
- Audit trace — The audit record of the release shows that the auditor answered more than once when the re-invocation happened and names the failing result that caused it, without changing the audit report format.
- Audit invariants (other behaviour unchanged) — All other release audit behaviour stays as it was: requirement coverage, findings routing to tasks, verdict classification, publish and finalize decisions, and the single-call audit path for clean runs and failing verdicts.
- The audit rules and the audit result format are unchanged: the same rules reach the auditor, the same finding kinds and severities are accepted, and findings are still routed to tasks as before.
- The audit path for a clean run and for a non-PASS verdict is unchanged, and findings from the re-invoked auditor still route to tasks as before.

## End-to-end Scope

—

## Scope Boundaries

- Comparing the auditor's verdict with the recorded unit and end-to-end results the release audit executed for the release, across every repository of the release.
- Asking the auditor again with every recorded failing result among its inputs when any of them exited with failure while the verdict was PASS.
- Keeping a re-invoked PASS from concluding the audit while a failing result stays unaccounted for, and recording that as an unresolved release defect.
- Preserving the audit rules, the audit result format, finding classification and routing, and the behaviour for clean runs and non-PASS verdicts.
- Changing the audit rules or the audit result format.
- Splitting an oversized audit change set among reviewer subagents (recorded as a later release).
- Delivering the whole failure context instead of its tail (recorded as a later release).
- Resolving request ambiguities through recorded owner questions and answers (recorded as a later release).
- Moving the end-to-end launch declaration into the acceptance repository (recorded as a later release).
- The client input fix, the three named no-project scenarios and removal of the old no-argument interactive engine client.
- Changing requirement coverage, findings routing, verdict classification, or the publish and finalize decisions.

## Risks

- The auditor may keep answering PASS while checks fail; without a bounded single re-invocation that records the unresolved defect, the audit could repeat indefinitely.
- The notion of accounting for a failing result could be read loosely and let a PASS through; recording the unresolved defect is the safeguard.
- Adding the failing result to the auditor's inputs must not alter the audit rules or the accepted result format.
- Existing audit checks may assume a single auditor call and must reflect the new rule for the failing-check case without weakening what they verify.
- If recorded results were taken outside the audit's own run, unrelated earlier failures could trigger re-invocation; the audit-run scope is the safeguard.
- This change must not be confused with the deferred follow-ups, which stay out of this task.

## Open Questions

- None.

## Assumptions

- A recorded result means a unit suite or program end-to-end run the release audit itself executed for the audited release, not a result from an earlier run.
- A re-invoked auditor accounts for a failing result by not returning PASS, for example a FAIL verdict with a finding; a fresh PASS while the failure stands unaccounted for is not accepted and ends the audit as not passed.
- One re-invocation presents all recorded failing results together, and the same re-invocation is not looped indefinitely.
- The re-invocation carries the same audit inputs with the failing results added; the change set and the other inputs are unchanged.
- Verification exercises each outcome with deterministic auditor answers together with genuine execution of the audited checks.
- The audit behaviour is exercised inside the engine's own checks; no program end-to-end scenario is changed by this task.

## Related Documents

- PLAN.md
- docs/engine-behaviour.md
- docs/engine-behaviour-audit.md

## Revision History

- 1.0.0 — initial specification for the auditor re-invocation on failing tests.
- 1.1.0 — grouped requirements and acceptance into work packages and restated them as observable behaviour only.
- 1.2.0 — titled every work package.


## Summary

Implemented release-audit verdict reconciliation: after the auditor returns PASS while any recorded unit-suite or program end-to-end check exited non-zero, the runtime re-invokes the auditor once with every failing result (check command, exit code and recorded output) added to the inputs, records the auditor call count and the failing checks that caused the re-invocation, and uses the re-invoked verdict as the audit result. A second PASS that still leaves recorded failures unaccounted for records the audit as not passed with a blocking unresolved code_defect finding, blocks the release from publication, and is not repeated. Clean runs and non-PASS verdicts keep the single-call path; audit rules, result shape, finding classification/routing and report format are unchanged. Updated docs/engine-behaviour.md to describe the behaviour and acceptance. Added tests covering failing unit/e2e checks behind PASS, clean runs, first-answer FAIL, unresolved second PASS and publication refusal, multiple mixed failures across repositories, finding routing from the re-invoked auditor, resume from stored run results, and recovery of genuine failing unit/e2e output.

## Files Changed

- `docs/engine-behaviour.md`
- `src/forgel/release_train.py`
- `tests/test_e2e_policy.py`
- `tests/test_release_train.py`

## Commands

- `["ls", "docs/program/agent"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261215165428_re-invoke-the-auditor-when-a-test-exited.transcript.jsonl"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "tests.test_e2e_policy"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "tests.test_e2e_policy"]` → exit 0

## Final Test Output

```
............................................................................................................
----------------------------------------------------------------------
Ran 108 tests in 256.171s

OK

```

## Actions

- bash: ls docs/program/agent/ | grep 20261215165428 || true; echo "---"; ls docs/program/specs/ | grep 20261215165428 || true — Locate this task's transcript and spec files
- search_files: release_audit|audit_release @ src/forgel — Locate release audit implementation
- run: ['ls', 'docs/program/agent'] — Check for this task's transcript
- bash: wc -l src/forgel/release_train.py; grep -n "PASS\|verdict\|unit_results\|e2e_results" src/forgel/release_train.py | head -100 — Find audit code lines and verdict usage
- run: ['wc', '-l', 'docs/program/agent/20261215165428_re-invoke-the-auditor-when-a-test-exited.transcript.jsonl'] — Check transcript size to inspect prior attempt
- search_files: def audit_release|audit_release\( @ src/forgel — Locate audit_release definition and callers
- search_files: audit @ tests *audit* — Find existing audit tests
- read_file: src/forgel/release_train.py — Read the audit_release implementation
- read_file: docs/program/agent/20261215165428_re-invoke-the-auditor-when-a-test-exited.transcript.jsonl — See what previous attempt did
- search_files: audit_release|_run_program_units|_run_program_e2e @ tests — Find tests exercising the release audit
- search_files: AUDIT_PROMPT|def _render_audit|def _parse_audit|def _run_program_units|def _run_program_e2e|def _audit_observation @ src/forgel/release_train.py — Find audit-related helpers and prompt
- read_file: docs/engine-behaviour-audit.md — Read audit documentation
- read_file: src/forgel/release_train.py — Read AUDIT_PROMPT and nearby prompt text
- read_file: src/forgel/release_train.py — Read audit observation, parse, render, and check runners
- read_file: tests/test_release_train.py — Read existing audit tests and fixtures
- search_files: audit\[|audit\.get\(|"rounds"|audit- @ src/forgel — Find all audit record fields and consumers
- search_files: def manifest_entries|def _repo_tasks @ src/forgel — Check repository scoping helpers
- search_files: audit @ docs/engine-behaviour.md — Find documented audit behavior
- read_file: docs/engine-behaviour.md — Read the release audit behavior documentation
- read_file: src/forgel/release_train.py — Read publication audit validation
- read_file: src/forgel/release_train.py — Read release train audit flow
- read_file: src/forgel/release_train.py — Read _repo_tasks helper
- search_files: def _route_findings|def _create_audit_task|def _hand_back_audit|def _release_scope|def manifest_entries @ src/forgel — Locate finding routing and manifest helpers
- read_file: src/forgel/release_train.py — Read audit finding routing implementation
- search_files: ^class |^PASS_AUDIT|^def |    def _release|    def _split_release|def __init__ @ tests/test_release_train.py — Locate test fixtures and helpers
- read_file: tests/test_release_train.py — Read test imports and scripted client
- read_file: tests/test_release_train.py — Read release test fixture setup
- search_files: def test_.*audit|def test_.*unit|def test_.*e2e @ tests/test_release_train.py — List existing audit-related tests
- read_file: tests/test_release_train.py — Read existing run-results audit test
- read_file: tests/test_release_train.py — Read publication audit tests
- search_files: class ScriptedModelClient @ src/forgel/model.py — Locate scripted model client behavior
- search_files: def _run_local @ src/forgel/task_qa.py — Locate _run_local for check result semantics
- search_files: def manifest_entries @ src/forgel/program_manifest.py — Inspect manifest repository entries
- read_file: src/forgel/model.py — Read ScriptedModelClient implementation
- read_file: src/forgel/task_qa.py — Read local check runner result tuple shape
- search_files: manifest_entries @ src/forgel — Find manifest_entries import origin
- read_file: src/forgel/program_manifest.py — Read manifest entries and environment setup
- read_file: src/forgel/release_train.py — Read release_train imports
- search_files: tail|truncate|TAIL|FAILURE @ src/forgel/release_train.py — Check existing failure-context truncation helpers
- read_file: src/forgel/context_window.py — Understand how audit context items render and page
- search_files: \[-\d+\]|tail\(|_tail|last \d+|MAX_.*OUTPUT|truncate @ src/forgel — Search for existing tail-truncation convention
- read_file: src/forgel/release_train.py — Read hand_back_audit behavior
- read_file: tests/test_release_train.py — Read blocking finding publish tests
- read_file: src/forgel/release_train.py — Read process_releases status and audit retry flow
- read_file: src/forgel/agent.py — Check how owner-facing messages use audit verdict
- read_file: src/forgel/runtime_ops.py — Read release_audit runtime operation output
- read_file: tests/test_activity_stream.py — Read activity stream audit expectation
- search_files: def begin|def finish @ src/forgel/activity.py — Inspect activity action API for attempt/retry semantics
- read_file: src/forgel/activity.py — Read activity action lifecycle and retry fields
- read_file: tests/test_e2e_policy.py — Read expectations on _run_program_* return shape
- search_files: EVIDENCE_TAIL|_tail_text|\[-|output_tail|failure_tail @ src/forgel — Inspect current tail truncation for failure contexts
- search_files: D-074|Re-invoke|non-zero|PASS verdict|re-invok @ . — Check existing mentions of the decision and behavior
- read_file: tests/test_release_train.py — Read end of release train test file
- read_file: tests/test_e2e_policy.py — Read e2e policy tests start
- edit_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py — Track failures returned by the audit checks and resume parsing
- edit_file: src/forgel/release_train.py — Collect every recorded failing check and reset per-run audit call fields
- read_file: src/forgel/release_train.py — Read updated audit model loop before editing
- edit_file: src/forgel/release_train.py — Track auditor calls and re-invocation attempts
- edit_file: src/forgel/release_train.py — Re-invoke the auditor once when a PASS contradicts failing recorded checks
- edit_file: src/forgel/release_train.py — Record an unresolved failure as not passed and block the release
- edit_file: tests/test_release_train.py — Bring the existing failing-run audit test in line with the re-invocation rule
- edit_file: tests/test_release_train.py — Add a helper to run the audit with deterministic recorded check results
- edit_file: tests/test_release_train.py — Add unit tests for audit verdict reconciliation and re-invocation
- edit_file: tests/test_e2e_policy.py — Import the recorded failure parser for real check output
- edit_file: tests/test_e2e_policy.py — Verify a genuine failing unit run is recovered from stored output
- edit_file: tests/test_e2e_policy.py — Verify a genuine failing end-to-end run is recovered from stored output
- run: ['python3', '-m', 'unittest', 'tests.test_release_train', 'tests.test_e2e_policy'] — Run the release train and e2e policy tests
- search_files: ^class  @ tests/test_activity_stream.py — Find test class for the audit activity test
- bash: cat Makefile | head -60 — Check project lint and test commands
- read_file: Makefile — Read project lint and test targets
- run: ['python3', '-m', 'unittest', 'tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported'] — Verify the audit activity stream test still passes
- edit_file: docs/engine-behaviour.md — Document the audit verdict reconciliation behavior
- edit_file: docs/engine-behaviour.md — State the acceptance for the audit verdict reconciliation behavior
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Compile the source and tests as the lint target does
