# Task Review: Respec a task named by a user request without disturbing the queue

- Task: `20261223135007_respec-a-task-named-by-a-user-request-wi`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-23T18:16:04+00:00

## Summary

The attributed change completes the task-respecification branch of owner-message routing and proves both the current-task and queued-task cases. Task reference resolution now also matches a task through its own content (requirements, acceptance, constraints and specification document) while still preferring an exact title/summary match and still refusing to guess between several matches; the respecification reply states what actually happened to each status (current task continues from the step it reached, queued task stays queued, paused stays paused); the Live work state lists the queued tasks in queue order so the chat agent can name one; the chat agent prompts and the runtime action schema tell it to name the task by id, title or content and never to start or restart it; and the coding agent picks up rewritten requirements at a turn boundary of the running session and continues under them without restarting or repeating a step, keeping tool-call message ordering intact. Nothing outside the named task is touched, an unmatched or ambiguous reference changes nothing and is reported, no existing check is removed or weakened, and the declared real end-to-end scenario runs the real daemon and the real engine command against real records with only the external model provider scripted, on a fresh per-scenario state with deterministic assertions; QA reports the repository and environment gates passing. Two minor, non-blocking notes: the reply branch for a finished task that is requeued says it "stays queued", which is slightly imprecise wording; and content matching reads each task's specification document on every resolution attempt, which is only a cost consideration.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/agent.py`
- `src/forgel/coding_agent.py`
- `src/forgel/runtime_ops.py`
- `src/forgel/tasks.py`
- `src/forgel/work_state.py`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_owner_message_interruption.py`
- `tests/test_runtime_ops.py`
- `tests/test_tasks.py`
- `tests/test_work_state.py`
- `tests/test_coding_agent.py`

## Requirements

- **AC-1**: With work in progress, a requirements-change message from the owner is taken up at the next step boundary and answered while the task in progress is still running, background work is suspended only for the handling, and no task is aborted or restarted.: pass — tests/test_owner_message_interruption.py asserts the running task is still 'running' when the reply is produced and later completes done; the end-to-end scenario asserts the daemon log order of 'an owner message was taken up at a step boundary' before 'background work resumes from the step it reached'. The suspension itself is pre-existing machinery this task relies on, as its scope states.
- **AC-2**: The task whose requirements are rewritten is exactly the one the owner named — the task in progress, a queued task, or a task identified through its title or its content — and no other task's requirements are rewritten.: pass — tasks.resolve_task now falls back to the task's own text (title, summary, requirements, acceptance, constraints and specification document) after an exact title/summary match and raises an ambiguity error instead of guessing; tests/test_tasks.py covers resolution by requirement and specification content and by ambiguity. tests/test_runtime_ops.py and tests/test_owner_message_interruption.py assert only the named task changes.
- **AC-3**: After a request that changes the requirements of the task in progress, that task finishes under its rewritten requirements with no restart, no requeue and no repeated step.: pass — CodingAgent refreshes the task record it follows inside the running session and injects the requirements now in force at the turn boundary; tests assert one model call per turn, tool results stay adjacent to their tool calls, the earlier action transcript is unchanged (one read_file), and the end-to-end scenario asserts a single write_file across two coding calls and one completion.
- **AC-4**: The requirements and acceptance criteria recorded for the task are the owner's stated ones and no longer the replaced ones.: pass — The respecification writes the rewritten specification document and stores its requirements, acceptance, constraints and work packages on the task; tests assert the stored values equal the rewritten specification and the replaced requirement is absent.
- **AC-5**: After a request that changes the requirements of a queued task, that task is still queued with the rewritten requirements, is not started, and keeps its position and the queue order.: pass — The reply branch for a queued task leaves the record untouched apart from the specification fields; tests assert pending status, unchanged order, empty started_at, unchanged schedule key and next pending task, and the end-to-end scenario asserts the queued task is still pending at order 2 with the new requirement recorded.
- **AC-6**: The task that was in progress resumes from the step it reached and completes after the handling, and the respecified queued task is not run ahead of it.: pass — The daemon test asserts the running task's started_at is unchanged, its transcript contains only the earlier action, it finishes done, and the queued task remains the next pending task; the end-to-end scenario asserts the current task completes with the coding session continuing under the new requirements.
- **AC-7**: After a respecification, every other task's requirements, status, result and position, the current release, its plan and the roadmap are unchanged, no task is created, and no planning or volume sizing starts.: pass — tests/test_runtime_ops.py compares the sibling task record, the release record and the product description before and after; the end-to-end scenario compares the whole task id set, all orders, the product file bytes and the release status, title, plan_id and task list; the daemon test compares the untouched later task and the roadmap.
- **AC-8**: A request naming a task that matches none or several changes nothing and the owner is told that the request was not carried out and why.: pass — The unmatched message now reports 'matches no task' and the ambiguous one names the candidates; tests in tests/test_runtime_ops.py and tests/test_owner_message_interruption.py assert nothing changed, no specification document written, and the reply states the request could not be completed with its reason.
- **AC-9**: Passing checks assert the required outcome for both the current-task case and the queued-task case, and no pre-existing check is removed, skipped or weakened.: pass — New unit tests cover the running-task respecification, the queued-task respecification, content-based resolution, content ambiguity, the reply wording, the coding agent's in-flight refresh and same-turn completion case, and the queued-task listing in the work state; no test removal is recorded and earlier assertions were adapted to the improved messages rather than relaxed.
- **AC-10**: The declared real end-to-end verification of this behaviour passes and gives the same outcome when run alone, repeatedly and in another order.: pass — owner_message_task_respec is in the declared end-to-end set and registered in the runner; it runs the real daemon, the real engine command and real project records in a fresh temporary home per scenario, stubs only the external model provider through the scripted bridge, and asserts deterministic facts; QA reports the environment end-to-end gate passing.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The pass verdict matches the recorded evidence: QA passed, both recorded checks passed, and the change supports every acceptance criterion with no supported blocking defect.
- Evidence relied on: {"checks": [{"command": "env FORGEL_E2E_SCENARIOS=owner_message_task_respec python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py", "criterion": "environment e2e", "exit_code": 0, "verdict": "pass"}, {"command": "python3 -m unittest tests.test_coding_agent.CodingAgentTest.test_a_requirements_rewrite_during_a_tool_batch_waits_for_the_turn tests.test_coding_agent.CodingAgentTest.test_a_completion_in_the_same_turn_is_not_split_by_a_requirements_rewrite tests.test_owner_message_interruption tests.test_runtime_ops tests.test_tasks tests.test_work_state", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: With work in progress, a requirements-change message from the owner is taken up at the next step boundary and answered while the task in progress is still running, background work is suspended only for the handling, and no task is aborted or restarted.", "**AC-2**: The task whose requirements are rewritten is exactly the one the owner named — the task in progress, a queued task, or a task identified through its title or its content — and no other task's requirements are rewritten.", "**AC-3**: After a request that changes the requirements of the task in progress, that task finishes under its rewritten requirements with no restart, no requeue and no repeated step.", "**AC-4**: The requirements and acceptance criteria recorded for the task are the owner's stated ones and no longer the replaced ones.", "**AC-5**: After a request that changes the requirements of a queued task, that task is still queued with the rewritten requirements, is not started, and keeps its position and the queue order.", "**AC-6**: The task that was in progress resumes from the step it reached and completes after the handling, and the respecified queued task is not run ahead of it.", "**AC-7**: After a respecification, every other task's requirements, status, result and position, the current release, its plan and the roadmap are unchanged, no task is created, and no planning or volume sizing starts.", "**AC-8**: A request naming a task that matches none or several changes nothing and the owner is told that the request was not carried out and why.", "**AC-9**: Passing checks assert the required outcome for both the current-task case and the queued-task case, and no pre-existing check is removed, skipped or weakened.", "**AC-10**: The declared real end-to-end verification of this behaviour passes and gives the same outcome when run alone, repeatedly and in another order."], "qa_status": "pass"}

## Test Removals

- none


