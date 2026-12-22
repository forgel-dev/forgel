# Task Review: Make the engine unit suite pass as one run

- Task: `20261222041644_make-the-engine-unit-suite-pass-as-one-r`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-22T14:07:33+00:00

## Summary

The change fixes the causes of the whole-suite unit failures inside the engine rather than trimming the suite. (1) tests/test_project_test_environment.py was failing because the release added the planner-gates e2e script, while the adapter's declared project e2e script list and the declared scenario count were stale; the constant now lists run_planner_gates_native_e2e.py and the count expectation tracks the five declared scenario commands, so the assertion is broadened, not relaxed, and no e2e surface is added or changed. (2) tasks.premature_release_failure turned every pre-check failure in a multi-task plan back to pending, so a first task failure could never be recorded; it now applies only to later plan tasks whose earlier tasks are complete, with two added unit tests covering the recorded-failure cases. (3) the watchdog now bounds the stack sampler by the diagnosis budget (also on macOS through the shared inspection helper), checks whether a command or guarded call has already ended before judging or before applying the no-answer stop, and aligns the next check to the check start, plus one new unit test for an ended command. No unit test is removed, skipped, deselected or relaxed (no removals detected), no e2e scenario or declared surface is touched, no hard limit or repeat counter is introduced, and every attributed file is needed. QA reports the whole-suite task command and the environment gate passing, which is authoritative for the deterministic gate. Two non-blocking notes: the tasks.update_task docstring still describes the older broader 'kept pending' rule, and a plan without order numbers now records early failures rather than holding them pending.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/tasks.py`
- `src/forgel/test_wrapper.py`
- `src/forgel/watchdog.py`
- `tests/test_project_test_environment.py`
- `tests/test_tasks.py`
- `tests/test_watchdog.py`

## Requirements

- **AC-1**: The engine's unit gate passes when the complete unit test suite is run together with this release's changes present.: pass — QA verdict is pass (local + environment.yaml) and the task test command exits 0; the diff leaves the unit gate command and discovery untouched, so the pass comes from the whole suite run with this change present.
- **AC-2**: Review of the change confirms that no existing unit test expectation was weakened, removed, skipped, deselected or relaxed to obtain the pass.: pass — Review confirms it: no test is deleted (the removal detector reports none), no assertion is loosened. The single edited expectation, len(environment.e2e_scenarios) 4 -> 5 in tests/test_project_test_environment.py, is a stale-count correction for the release-added planner-gates e2e command, and the same test still requires the script set to equal PROJECT_E2E_SCRIPTS, which was extended with the new script, so coverage is widened. All other test changes only add new tests.
- **AC-3**: The passing result comes from one whole-suite unit run in which no unit test is excluded or deselected.: pass — No exclusion, skip, filter or deselection is added anywhere in the diff; the normal whole-suite unit gate is unchanged and its reported pass is one run over every existing and release-added unit test.
- FR-2 / non-goals: no existing unit test removed, skipped, deselected, weakened or relaxed, no e2e scenario or declared e2e surface changed, no unrelated behaviour change or product feature, nothing outside the engine, no hard limit or repeat counter that interrupts the development loop.: pass — All six attributed files are engine sources or engine unit tests. tests/e2e and environment.yaml are untouched; registering run_planner_gates_native_e2e.py in PROJECT_E2E_SCRIPTS only aligns the adapter constant with the script already present and already declared. The tasks and watchdog edits address the failing expectations (stale pre-check failure rule, sampler outliving its budget, already-ended process being judged or stopped, check-schedule drift) and add no attempt or retry limit: NO_VERDICT_CHECKS and the no-answer logic are unchanged, and D-113 automatic re-pickup of failed tasks still applies.
- The change is internally consistent and complete: every needed file is present, and no unrelated, temporary, debug or generated file is committed.: pass — One coherent commit touching src/forgel/tasks.py, src/forgel/test_wrapper.py, src/forgel/watchdog.py and the three unit test modules that exercise them; no scratch, debug or generated artifacts.

## Blocking

- none

## Test Removals

- none


