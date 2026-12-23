# Task Review: Deliver full command output, tail included, to every role that reads it

- Task: `20261223163325_deliver-full-command-output-tail-include`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-23T18:09:02+00:00

## Summary

The attributed change removes the remaining fixed character cuts on command output and observations and replaces them with full delivery or reachable pages: the coding agent no longer truncates list, search, batch-read or command output and its prompt observation is whole; repo_tools returns long lines, every list entry and every match in full with line-range paging as the only boundary; web fetch no longer cuts the page; session-state observations are carried whole; controller and agent escalation, instruction and transcript evidence are no longer cut; and the reviewer's materials (diff, commit series, files, commit evidence, QA report, agent transcript) are rebuilt as a paged context window with a first-page/tail-page section plus a working context_page action on both the native and JSON paths, including the tail of a long failed QA report and the agent's command output. ContextWindow.render now appends the tail page, which carries the tail of a long failing check into the release audit prompt, and CommandOutputStore preserves the complete output of failed commands as project artifacts readable page by page. New tests in test_repo_tools, test_coding_agent, test_context_window, test_session_context, test_web_tools, test_task_review, test_task_review_native and test_release_train prove the tail is delivered and no test locks in truncation. QA and the task test command pass and no test was removed. Remaining observations are non-blocking: several helpers and constants are now inert placeholders, and the completion-step prompt that reuses the review prompt mentions a context_page action that role cannot invoke, as its former cap note mentioned an unavailable read_file.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/agent.py`
- `src/forgel/coding_agent.py`
- `src/forgel/context_window.py`
- `src/forgel/controller.py`
- `src/forgel/planner.py`
- `src/forgel/repo_tools.py`
- `src/forgel/session_context.py`
- `src/forgel/task_review.py`
- `src/forgel/web_tools.py`
- `tests/test_coding_agent.py`
- `tests/test_context_window.py`
- `tests/test_release_train.py`
- `tests/test_repo_tools.py`
- `tests/test_session_context.py`
- `tests/test_task_review.py`
- `tests/test_task_review_native.py`
- `tests/test_web_tools.py`

## Requirements

- Output longer than each removed limit is delivered through the paths that feed independent QA, the release auditor, the reviewer, the coding agent and the failure-context builders, and the final characters are present in what the role receives.: pass — QA (_feedback_from and the task QA output), the auditor (ContextWindow.render now appends the tail page), the reviewer (_materials_window/section), the coding agent (_cap, _cap_output and _prompt_observation are identity) and the failure-context builders (_feedback_from, _retry_prompt, planner and controller _cap) all carry the final characters; tests in test_task_qa, test_release_train, test_task_review and test_coding_agent assert the tail markers.
- Every page of a paged output, including the last page, is readable, the tail characters appear in the last page, and the reader is told how much more exists.: pass — ContextWindow.section, render and read print page N of total, the character count and a 'more exists' note naming the context_page action; command_output.render_page does the same for preserved outputs; test_context_window and test_command_output verify the page count, the tail page and out-of-range errors.
- An observation longer than the former limits reaches the role with its closing characters intact.: pass — read_text_page no longer truncates a long line, _prompt_observation returns the observation whole, SessionState keeps observations uncut, and the planner, task_review and agent _cap helpers are identity; covered by test_repo_tools, test_coding_agent and test_session_context.
- The output of a successful long-running command is equally reachable in full or by pages.: pass — test_a_command_output_is_delivered_whole runs a command exiting 0 with a 300k-character output and asserts the full text and its tail reach the observation; the cap helpers no longer distinguish success from failure.
- A command whose output exceeds every removed limit and that finishes with a non-zero exit code has its complete output retrievable afterwards, including its final characters.: pass — watchdog.run_command is wired to CommandOutputStore in the coding agent, controller, sandbox, task QA and orchestrator; test_a_failed_command_keeps_its_complete_output_in_the_project and test_a_failed_test_command_keeps_its_complete_output read the preserved artifact back and assert its last page carries the tail.
- The preserved output of a failed command can be read by independent QA, the release auditor, the reviewer and the coding agent, with the tail reachable through pages.: pass — The store exposes read, pages, page and render over the project artifact; the reviewer materials include the QA report and the agent transcript as paged items and the reviewer can request any page through context_page on both the native and JSON paths.
- The preserved output is still readable after the command's immediate result has been consumed.: pass — The artifact lives under the project's control tree independent of the run and is read back in the tests after the observation was returned; pruning keeps the most recent 200 artifacts.
- The failure context built from a failed command with a long output whose closing lines carry a distinct failure summary contains that closing summary.: pass — _feedback_from passes the full QA output and _retry_prompt no longer cuts feedback items; test_a_long_failing_qa_output_reaches_the_failure_context_whole asserts the whole body including the tail marker reaches the failure message and the feedback list.
- The release audit's evidence for a failed recorded check contains the failed command's tail, and other parts of that output are reachable.: pass — ContextWindow.render appends the tail page and the audit prompt declares context_page; test_a_long_failing_check_tail_reaches_the_audit_evidence asserts the opening marker, the tail marker, the 'the tail' header and the context_page action in the audit prompt.
- The reviewer's materials for a task with a long failed command output contain or give access to the tail through pages.: pass — _materials_window pages the QA report, transcript, diff, files and commit evidence; test_review_materials_carry_a_long_failed_command_tail, test_native_context_page_reads_a_review_material_page and test_reviewer_read_file_observation_is_delivered_whole verify the tail in the prompt and in a fetched page.
- Each formerly limited place keeps the text it previously discarded reachable to the role that reads it.: pass — List entries, search matches and line lengths in repo_tools and the coding agent, the web fetch body, escalation notes and the controller transcript are no longer cut; the remaining boundaries (a read_file line range with an offset hint, context pages, recall of recorded steps) keep every character reachable.
- No remaining place discards characters from command output or observations so that the discarded part cannot be reached page by page.: pass — Every inspected path either delivers the text whole or pages it with a way to reach the rest; the retained limits (lines per read, page size, search result count, activity-journal field trim, liveness-supervision evidence trim) are paging or display boundaries, or belong to the liveness logic this task is explicitly forbidden to change.
- No test asserts a truncated command output or observation as the expected result, and no existing test was deleted or weakened to obtain that.: pass — No test removal was detected; the updated tests assert the tail and the absence of truncation markers. test_output_caps_keep_the_failure_summary still exists and now asserts that head and tail are both kept, which remains true and is not a truncation assertion.
- The repository unit test suite passes, including the new tests that show the tail of a long command output reaching independent QA, the release audit evidence and the failure context.: pass — QA reports pass for the local gate and environment.yaml and the task test command exits 0; the attributed tests cover the QA, audit and failure-context tail paths.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The returned pass is consistent with the recorded evidence: every acceptance criterion is marked pass, QA status is pass, the task test command exited 0, and no blocking findings are stated.
- Evidence relied on: {"checks": [{"command": "python3 -m unittest tests.test_command_output tests.test_context_window tests.test_session_context tests.test_web_tools tests.test_repo_tools tests.test_coding_agent tests.test_task_review tests.test_task_review_native tests.test_release_train tests.test_task_qa tests.test_sandbox tests.test_watchdog tests.test_controller", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: Output longer than each removed limit is delivered through the paths that feed independent QA, the release auditor, the reviewer, the coding agent and the failure-context builders, and the final characters are present in what the role receives.", "**AC-2**: Every page of a paged output, including the last page, is readable, the tail characters appear in the last page, and the reader is told how much more exists.", "**AC-3**: An observation longer than the former limits reaches the role with its closing characters intact.", "**AC-4**: The output of a successful long-running command is equally reachable in full or by pages.", "**AC-5**: A command whose output exceeds every removed limit and that finishes with a non-zero exit code has its complete output retrievable afterwards, including its final characters.", "**AC-6**: The preserved output of a failed command can be read by independent QA, the release auditor, the reviewer and the coding agent, with the tail reachable through pages.", "**AC-7**: The preserved output is still readable after the command's immediate result has been consumed.", "**AC-8**: The failure context built from a failed command with a long output whose closing lines carry a distinct failure summary contains that closing summary.", "**AC-9**: The release audit's evidence for a failed recorded check contains the failed command's tail, and other parts of that output are reachable.", "**AC-10**: The reviewer's materials for a task with a long failed command output contain or give access to the tail through pages.", "**AC-11**: Each formerly limited place keeps the text it previously discarded reachable to the role that reads it.", "**AC-12**: No remaining place discards characters from command output or observations so that the discarded part cannot be reached page by page.", "**AC-13**: No test asserts a truncated command output or observation as the expected result, and no existing test was deleted or weakened to obtain that.", "**AC-14**: The repository unit test suite passes, including the new tests that show the tail of a long command output reaching independent QA, the release audit evidence and the failure context."], "qa_status": "pass"}

## Test Removals

- none


