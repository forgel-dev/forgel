# Task Review: Make the engine's unit suite pass again

- Task: `20261212092853_make-the-engine-s-unit-suite-pass-again`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-12T16:55:23+00:00

## Summary

The attributed change fixes the two reasons the engine's own suite was red. The product defect was in the console: `_task_is_accepted` had been widened to treat any task whose status is `done` as accepted, and `_report_task_change` used it, so a release task that finished without a recorded acceptance was reported — exactly what the existing check `test_a_release_task_is_reported_only_when_accepted` (still present, unmodified, asserting `False` for a done-but-unaccepted task and `True` for a done-and-accepted one) refuses. The fix separates the two questions into `_task_has_acceptance` (recorded acceptance only) and `_task_is_accepted` (state done or recorded acceptance), and points `_report_task_change` at the narrower one, so the behaviour is corrected at its cause and the check asserts its original premise again. The second failure was in a scripted command check whose pre-recorded answer list describes the plan flow; the product stage now runs ahead of planning and consumed one of those answers, so the check declares the stage set its sequence actually describes instead of inheriting it. No assertion was removed, skipped, made conditional or relaxed, the change makes the check independent of inherited environment (it was environment-dependent before), and the cause of each failure is stated in the change itself (the new docstring and the inline comment). QA reports the full local run and the environment gate green, including the two-consecutive-run criterion; the worktree's modified control records under `docs/program` are pipeline bookkeeping, not product or documentation content rewritten by the verification, and the temporary debug test attributed to the task is not present in the tree, so no debug or generated file was committed.

## Requirements

- FR-1 / AC-1: a full run of the engine's own check suite completes with every check passing, none failing, erroring or skipped.: pass — QA verdict is pass for the local run and the environment gate, and the task test command exits 0; the deterministic gate is authoritative.
- FR-2: the behaviour that made the run fail is identified and corrected at its cause, so the checks guarding it pass on the behaviour they assert.: pass — The release-task reporting behaviour is corrected at its cause: the conflated `_task_is_accepted` is split and `_report_task_change` now consults only the recorded acceptance, matching the assertion of the existing check for done-unaccepted, cancelled and accepted release tasks.
- FR-3 / AC-2: no check was removed, disabled, skipped, made conditional or relaxed; every check that failed before still exists, is still executed and asserts the same behaviour.: pass — `tests/test_console.py` is unchanged in the net diff and its release-reporting assertions are intact. The only edited check keeps all its assertions and now pins the stage set it describes; it removes a dependence on inherited environment rather than adding a condition or a skip, and the recorded reason in the inline comment is the permitted premise correction.
- FR-4 / AC-3: the report of the change states which behaviour was failing, what caused it and what was corrected, and corrects behaviour rather than adjusting or replacing the guarding check.: pass — The change records both causes in place: the new `_task_has_acceptance` docstring states the acceptance-versus-done distinction that was conflated, and the inline comment in `tests/test_proposed_changes.py` states that the product stage running ahead of planning spent a scripted answer. The guarding console check was not adjusted; only a stale harness premise was stated explicitly.
- FR-5 / AC-4: consecutive full runs all complete successfully, independent of run order and of state left by an earlier run or an outside service.: pass — QA's run covers the consecutive-run criterion (pass, exit 0). The edited check no longer depends on an inherited stage configuration, which improves rather than harms repeatability.
- FR-6 / AC-5: a run leaves the engine's delivered content unchanged, so the next run starts from the same state.: pass — The attributed diff touches only `src/forgel/console.py` and one test; no product or documentation file is rewritten as part of verification. The modified files under `docs/program` in the worktree are runtime/QA control records for this task and other work, not delivered product content.
- Scope: only the change the task needs is included; no unrelated, temporary, debug or generated file is committed.: pass — The net diff is confined to the console behaviour and one harness premise fix. The debug test attributed to the task does not exist in the tree or in the net diff, and nothing adjacent to the correction was refactored.

## Blocking

- none

## Test Removals

- none


