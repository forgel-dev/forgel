# Task Review: Prove long command output, tail included, reaches the release auditor and the reviewer

- Task: `20261223232621_prove-long-command-output-tail-included-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-24T11:46:57+00:00

## Summary

The change delivers whole-or-page-by-page long command output to both the release auditor and the task reviewer, proves it in unit tests and in the declared real-run e2e scenario, and states the rule in docs/agent-context.md. In src/forgel/release_train.py each recorded audit command becomes its own paged context item, run_results carries the output key, full size, page count and the tail page that carries the end (replacing the earlier start-page value), the audit material carries first and tail page with the manifest, and a withheld tail stops the audit as a fail naming the missing tail and its page. In src/forgel/task_review.py the reviewer's material carries a failed check's first and tail page with size, page count and the request action, page requests are served from the stored check output without re-running the check, and a withheld tail fails the review naming it. src/forgel/context_window.py and src/forgel/command_output.py add the helpers needed without changing the standard page size or the pagination shape. The e2e scenario drives the real review and audit paths with a real command producing the long failure, records the reachable tail and one command execution, and proves both withheld-tail outcomes fail naming the missing tail, each from a fresh per-case state; only the external model answers are scripted, as in the existing scenarios. Tests were added, none removed, and no unrelated or generated file is in the attributed diff. Documentation section 6 states every required point and explicitly refuses character-cut or lost-end behaviour as normal.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/agent-context.md`
- `src/forgel/command_output.py`
- `src/forgel/context_window.py`
- `src/forgel/release_train.py`
- `src/forgel/task_review.py`
- `tests/e2e/README.md`
- `tests/e2e/run_control_e2e.py`
- `tests/test_command_output.py`
- `tests/test_context_window.py`
- `tests/test_release_train.py`
- `tests/test_task_review.py`
- `tests/test_task_review_native.py`

## Requirements

- WP1 — R1: the auditor receives the complete output when it fits one page and otherwise first page, tail page, full size, page count and how to request any page, never an undivided oversized block: pass — ContextWindow._paged_block renders a tail item whole when it fits one page, otherwise page 1 plus the tail page with char count, page count and the context_page request; _audit_material passes every output: key as a tail item, so no recorded command output is delivered undivided.
- WP1 — R2: every part including the closing failure summary is obtainable by the auditor by page requests, never re-running the command, and stays page-reachable on a later audit pass: pass — The output items are built from the stored audit run text, context_page reads them via window.read, and a later pass re-reads the stored run file (test_a_later_audit_pass_reaches_the_stored_tail_without_rerun asserts one unit run and a served tail).
- WP1 — R3: the record of a failing command points to the page carrying the end of its output: pass — _recorded_runs records tail_page (the last page, which carries the end) plus output_key, output_chars and output_pages, replacing the earlier start-page value; the unit test and the e2e material check assert '"tail_page": N' in the audit material.
- WP2 — R4: the reviewer's material carries a failed check's output whole or as first page, tail page, size, page count and how to request any page: pass — _review_check_window builds one item per failed QA check from the stored check output and ContextWindow.section renders whole or first+tail with size, page count and the context_page action; asserted in test_task_review.py, test_task_review_native.py and the e2e review proof.
- WP2 — R5: any page is obtainable by the reviewer without running the command again, served from stored output: pass — _review_page_text serves pages from the window built over the task's recorded QA output, in both the native and text review loops; the tests assert the served page equals the exact tail and the command ran once.
- WP2 — R6: the complete output of a failed check stays retained so a later review attempt still reaches its tail without re-running: pass — task_qa stores the complete output of a failing check in the task result and the reviewer rebuilds its window from it; the second-review case in test_task_review.py reaches the tail with the run counter still at one.
- WP3 — R7: a withheld tail in the audit or reviewer material is reported as failed and names the missing tail, never pass or skip: pass — _audit_missing_outputs/_audit_missing_tail_result fails the audit with a summary and report naming 'missing tail ... tail page N of N'; _review_missing_outputs fails the review and records the missing tail in the review result and failure message.
- WP3 — R8: the product's own checks and a real run prove the tail reaches the auditor and the reviewer and report failure naming the missing tail when lost: pass — Unit tests in tests/test_release_train.py, tests/test_task_review.py, tests/test_task_review_native.py and tests/test_command_output.py plus the e2e checks in tests/e2e/run_control_e2e.py cover the reachable tail, the page request and both withheld-tail failures.
- WP3 — R9: the proof exercises the real audit and review path with a real command, no stand-in for role or command, from fully reset state: pass — audit_release and run_task_review run for real against a real python3 command (long_failure.py) that writes its own run counter; the review and audit proof cases each build a fresh home, project, ledger and repository inside the scenario's own temporary directory, so no other run can change the outcome. Only the external model answers are scripted, matching the existing scenarios.
- WP4 — R10: documentation states whole-or-page-by-page delivery, reachability of every part including the closing failure summary, that reading a page never re-runs the command, and that a withheld tail is reported failed naming it: pass — docs/agent-context.md section 6 states each of these points and the summary list at the end repeats them; the text was read, not tested.
- WP4 — R11: documentation does not describe character-count cutting or losing the end as normal behaviour: pass — Section 6 states explicitly that the behaviour never depends on cutting at a character count or losing the end and that such a loss is a reported failure; no document in docs/ describes cutting command output as normal.
- **AC-1**: WP1 — A1: For a failed command whose output is far longer than one page, the release audit's evidence contains the closing failure summary or gives access to it through pages, and the command ran once.: pass — The audit material carries the tail page and the context_page request returns the exact end; test_a_long_failed_command_reaches_the_auditor_first_and_tail asserts the served tail and one unit run, and the e2e audit proof asserts the end marker, the page response and one command execution counted by the counter file.
- **AC-2**: WP1 — A2: An output longer than one page reaches the auditor as its first page, its tail page and a statement of its full size, its page count and how to request any page; the undivided oversized output is not presented to the auditor.: pass — _paged_block emits page 1, the tail page, char count, page count and the request action; both the unit test and the e2e material check assert the first page, the tail page, 'N chars', 'N page(s)', 'context_page' and that the middle marker and the whole body are absent from the material.
- **AC-3**: WP2 — A3: For a task whose long failed command output exceeds one page, the reviewer's materials contain the tail or give access to it through pages, and the command ran once.: pass — The reviewer's failed-check section carries the tail and the request action, the page request returns the exact tail, and the run counter stays at one; verified in test_task_review.py, test_task_review_native.py and the e2e review proof.
- **AC-4**: WP3 — A4: When the tail is withheld from the release audit's evidence, the verification outcome is reported as failed and names the missing tail, never as pass or skip.: pass — _audit_missing_tail_result sets verdict fail with the missing tail and its page named in the summary and audit.md and does not mark the release ready; the unit test and the e2e withheld case assert audit_release returns False, no model call is made and the report names 'missing tail'.
- **AC-5**: WP3 — A5: When the tail is withheld from the reviewer's materials, the verification outcome is reported as failed and names the missing tail, never as pass or skip.: pass — run_task_review fails before any model call with 'missing tail' in the summary and blocking list and the task is recorded failed; asserted in test_a_withheld_failed_check_tail_fails_the_review_naming_it and the e2e review withheld case.
- **AC-6**: WP3 — A6: The real run and the product's own checks exercise the real audit and review path, record the reachable tail, and report failure with the missing tail named when it is withheld.: pass — The long_output_reaches_reading_roles scenario in tests/e2e/run_control_e2e.py adds checks over the real reviewer and audit code with a real failing command: the first and tail pages in the material, the served tail page, one execution, and both withheld-tail failures naming the missing tail.
- **AC-7**: WP4 — A7: The documentation text describes that long command output reaches the audit and the reviewer whole or page by page with every part reachable, and is accepted or returned by review of the text alone.: pass — docs/agent-context.md section 6 describes the whole-or-page-by-page rule with every part reachable, reachable without re-running the command, and the withheld tail reported as failed; the change adds no test or guard that reads a documentation file.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The pass verdict is consistent with the recorded evidence: QA passed, the recorded check passed, and the attributed change supports each acceptance criterion with no supported blocking findings.
- Evidence relied on: {"checks": [{"command": "python3 -m unittest tests.test_command_output tests.test_context_window tests.test_task_review tests.test_task_review_native tests.test_e2e_policy tests.test_release_train.ReleaseTrainTest.test_a_long_failed_command_reaches_the_auditor_first_and_tail tests.test_release_train.ReleaseTrainTest.test_a_later_audit_pass_reaches_the_stored_tail_without_rerun tests.test_release_train.ReleaseTrainTest.test_a_withheld_audit_tail_fails_the_audit_naming_it", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: WP1 — A1: For a failed command whose output is far longer than one page, the release audit's evidence contains the closing failure summary or gives access to it through pages, and the command ran once.", "**AC-2**: WP1 — A2: An output longer than one page reaches the auditor as its first page, its tail page and a statement of its full size, its page count and how to request any page; the undivided oversized output is not presented to the auditor.", "**AC-3**: WP2 — A3: For a task whose long failed command output exceeds one page, the reviewer's materials contain the tail or give access to it through pages, and the command ran once.", "**AC-4**: WP3 — A4: When the tail is withheld from the release audit's evidence, the verification outcome is reported as failed and names the missing tail, never as pass or skip.", "**AC-5**: WP3 — A5: When the tail is withheld from the reviewer's materials, the verification outcome is reported as failed and names the missing tail, never as pass or skip.", "**AC-6**: WP3 — A6: The real run and the product's own checks exercise the real audit and review path, record the reachable tail, and report failure with the missing tail named when it is withheld.", "**AC-7**: WP4 — A7: The documentation text describes that long command output reaches the audit and the reviewer whole or page by page with every part reachable, and is accepted or returned by review of the text alone."], "qa_status": "pass"}

## Test Removals

- none


