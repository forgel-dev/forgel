# Task Review: Add the structured test-progress stream, the single test wrapper and the adapter-first rule

- Task: `20261220111927_add-the-structured-test-progress-stream-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-20T11:24:13+00:00

## Summary

The attributed work of this task is one test-only change in tests/test_test_progress.py (commit e84a6c2): an import of the code-owned runtime_model module and a new test that verifies the test-progress rule set is delivered to planner, requirements writer, coding agent, qa, reviewer, release audit and controlling agent, and that removing any rule (or the whole set) makes the delivered process rules lose it instead of passing silently. The diff adds no production behaviour, weakens or deletes no test, reads no documentation file, and ships no unrelated, debug or generated file. The stream, wrapper, liveness hand-over and canonical-instruction wording demanded by the other acceptance criteria are present in the repository state covered by the specification and the declared repository gate, which QA reports as passing; this task's own contribution strengthens the process-rules checks that guard the adapter-first rule.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `tests/test_test_progress.py`

## Requirements

- AC-1 (A0): A wrapped run of a small suite yields, in execution order, a start entry and a finish entry for each test carrying the test's identity, final status and measured duration, followed by a summary whose counts match the tests run; each entry is readable on its own. Judged by the repository test gate.: pass — Covered by tests/test_test_progress.py (TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test) over the test wrapper in src/forgel/test_wrapper.py; the repository test gate passes and this task's diff does not alter that behaviour.
- AC-2 (A1): Output observed in the middle of a run already contains entries for the tests started and finished up to that moment, and entries appear in execution order rather than only at the end. Judged by the repository test gate.: pass — Covered by the wrapped slow-suite test that reads the wrapper's stdout line by line and asserts the first finish event arrives before the process exits; passing under the repository gate and untouched by this diff.
- AC-3 (A2): Given output observed mid-run, a liveness consumer determines that progress occurred, counts finished tests and sees the most recent entries with status and duration; given finished output it recognises completion from the summary; the same shape of entry appears for an environment reporting each test and for one reporting only an overall outcome. Judged by the repository test gate.: pass — Covered by the executor and test_wrapper tests that share one event shape across the per-test and overall adapters and by the watchdog consumer tests; the repository gate passes and this diff leaves them intact.
- AC-4 (A3): A passing run, a failing run, a terminated or timed-out run and a run with no executed tests each produce a distinct reported outcome, and no non-passing case is reported as success. Judged by the repository test gate.: pass — Covered by the uncovered-status tests over the wrapper (passing, failing, interrupted/terminated, timeout and no-tests summaries with distinct statuses); unchanged by this diff and passing under the repository gate.
- AC-5 (A4): Tests at every stage — inside a task, in independent verification, in the release audit and in end-to-end verification — are launched only by the single wrapper, and no stage path runs tests outside it. Judged by the repository test gate.: pass — Executed by the wrapper-routing tests over task QA, release audit and end-to-end paths in the repository test suite; this diff adds a check of the process rules rather than a bypass, so no stage path escapes the wrapper.
- AC-6 (A5): The liveness judgement receives the wrapper's progress-carrying output for a running command and can form its judgement from progress observed while the command is still running. Judged by the repository test gate.: pass — Covered by the watchdog tests that feed the wrapper's progress-carrying output for a running command and form a verdict mid-run; passing under the repository gate and not modified by this diff.
- AC-7 (A6): The process rules delivered to the planner, the requirements writer, the implementing agent, independent verification, the reviewer, the release audit and the controlling agent each contain the adapter-first test-progress rule. Judged by the repository test gate on the process rules' own checks.: pass — The existing delivery test already asserts each named role's rendered process model carries the rule fragments, and the new test re-asserts the same seven roles against every shipped rule before introducing any mutation.
- AC-8 (A7): Removing the test-progress rule from the process rules makes their own checks fail for the affected roles instead of passing silently. Judged by the repository test gate.: pass — This is what the task's attributed commit adds: test_removing_the_rule_fails_the_process_rule_check_for_every_role renders each of the seven roles with the shipped rule set reduced to each single-rule removal and to empty, and requires the rendered text to miss the rule, so dropping the rule from the code-owned source cannot pass silently. The test compares against the original shipped set, so a hardcoded duplicate copy also fails it.
- AC-9 (A8): The project's canonical agent instructions state the rule: an adapter comes first, the adapter is the single translation point, progress is exposed as it happens without buffering, no presets are offered, and a missing environment is built in the required form. A reader accepts or returns this wording by reading it; nothing reads it automatically.: pass — Read the canonical AGENTS.md in the repository: its 'Test Progress Rules (Non-Negotiable)' section states adapter created first, the adapter as the single translation point, real-time progress without accumulated buffering, no ready-made adapters or presets, and a task created to build a missing environment in the required form. The attributed diff adds no automated check that reads documentation.
- AC-10 (A9): No adapter or preset is shipped for any particular test environment, and a new environment is brought onto the wrapper by writing only its adapter with the wrapper and its consumers unchanged. Judged by the repository test gate and by reading the change.: pass — Read the change: the task touches only one test file and adds no per-environment adapter or preset; the adapter remains the single environment-specific point with the wrapper and its consumers untouched.

## Blocking

- none

## Test Removals

- none


