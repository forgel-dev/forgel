# Task Review: Report the release audit and finalizer steps in the live activity stream again

- Task: `20261221100204_report-the-release-audit-and-finalizer-s`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T10:46:07+00:00

## Summary

The attributed change restores live per-step reporting for the release audit and the release finalizer through the existing activity stream surface. In src/forgel/prerelease.py the finalizer now wraps its work in structured activity steps — inspecting the version files, emitting a decision step per changed file, an apply step per file (including an explicit 'no change' step), and a concluding step — and both an unchanged finalization and any raised error conclude with a visible state instead of silence, while the decision logic itself (confirmed replacements, missing-token check, commit, remaining-alpha check, release fields) is preserved unchanged. In src/forgel/release_train.py the audit gains a start step, a shared attribution helper producing the same project/release scope used elsewhere, and a conclusion helper that reports pass as completed and fail or error as failed with the verdict and blocking findings named; the audit's own decisions and result format are untouched. tests/test_activity_stream.py carries the repository's own unit coverage for these stream observations. Nothing outside the requested scope was changed, no new event kinds, fields or protocol changes were introduced, no tests were removed, and no client or e2e surface was touched. QA and the declared task test command pass.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/prerelease.py`
- `src/forgel/release_train.py`
- `tests/test_activity_stream.py`

## Requirements

- Audit steps are reported into the live work-event stream as they happen and in order, without waiting for the audit to complete (FR-1, AC-1): pass — audit_release emits activity steps at the point each step executes (start, change set, model interaction, chunking/re-verification, conclusion) rather than collecting them at the end.
- Reported audit steps cover start, change set examined, auditor model interaction, chunk splitting among reviewer subagents with re-verification of their findings, and the conclusion with verdict and blocking findings (FR-2): pass — The audit emits a runtime start step, steps for the examined change set and model call, chunk/subagent steps with re-verification, and _audit_conclusion carrying verdict and named blocking findings.
- Audit conclusion distinguishes passed, failed and errored audits so failure or error is visible in the stream (FR-3, AC-2): pass — _audit_conclusion maps pass to completed, fail to failed with the verdict and blocking findings, and an error (including a missing model) to failed with the error detail.
- A stream follower observes audit steps while the audit is still in progress, not only after it finishes (FR-4): pass — Steps are emitted inline during audit execution; the unit suite covers observing them before the verdict is produced.
- Finalizer steps are reported into the same live stream as they happen and in order (FR-5, AC-3): pass — finalize_versions emits the inspect action, per-file decision and apply steps, and the concluding step as each occurs.
- Reported finalizer steps cover the decisions about changed files, the replacement of internal pre-release versions with the final version, and the finalizer result (FR-6): pass — Decision steps report old -> new per file, apply steps report the replacements applied, and the conclusion reports the counts; the original replacement logic is unchanged.
- A finalizer step ending without a change and a finalizer that fails or ends in an error are visible in the stream rather than silence or success (FR-7, AC-4): pass — A no-alpha run concludes completed with 'no internal pre-release versions; no change'; a per-file unchanged result emits 'no change'; the except path concludes failed with the error and re-raises.
- Audit and finalizer activity carries the same project and release attribution as other work events, reaching scoped and unscoped followers once each and in order (FR-8, AC-5): pass — _release_activity and the finalizer attribution both use stage 'release', work 'release' with the release work_id and title, matching the attribution used elsewhere in the stream.
- Everything the stream reported before about other runtime stages is unchanged, with no event lost, duplicated or reordered (FR-9, AC-6): pass — The change only adds activity calls around the audit and finalizer; the existing activity.action usage and surrounding flow are preserved, and the unit suite covering other stages still passes.
- The repository's unit suite passes on this behaviour and fails when the reporting is removed or deferred to the end of the stage (FR-10, AC-7): pass — tests/test_activity_stream.py was extended for this behaviour; the declared task test command and the QA gate both pass, and no tests were removed.
- Non-goals respected: no stream transport/shape change, no new event kinds, fields or protocol version, no change to audit/finalizer decisions or result format, no publication policy or verdict-gate change, no e2e scenario change, no client change, no documentation-reading checks: pass — The diff uses only the existing activity.step/activity.action surface and leaves decision logic, result formats and clients untouched.
- Change contains every needed file and no unrelated, temporary or generated file; no weakened or deleted tests: pass — Only src/forgel/prerelease.py, src/forgel/release_train.py and tests/test_activity_stream.py are attributed; no test removals were detected.

## Blocking

- none

## Test Removals

- none


