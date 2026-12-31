# Task Review: Remove task acceptance completely from the engine and re-point the declared real-terminal acceptance scenario

- Task: `20261230214302_remove-task-acceptance-completely-from-t`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-31T05:35:45+00:00

## Summary

The change removes the separate task-acceptance decision from every engine surface and from the model-facing, reporting and documentation material, keeps review as the last stage and keeps rework working everywhere, deletes the legacy acceptance handling (confirm_complete, reject_task, accept_parked_green_tasks, reconcile_accepted, ledger acceptances and task_accept/task_reject events, cost acceptance section, doctor acceptance placeholder, console "accepted" view) while leaving old recorded acceptance data untouched, and re-points the declared real-terminal `task_accept` scenario in place under its existing name and position so it asserts a refusal on the client or the engine, no acceptance outcome on the terminal, no acceptance recorded, an unchanged finished task, a view without any accept action or stage, and a successful rework of the same task from the same prompt; the declared `task_send_back` scenario is preserved, scenarios keep their per-scenario fixture restore and fresh session, and the attributed commits contain only task-relevant files. Attributed test removals all have a present replacement in the change (verified individually), and the recorded checks (task test command and environment e2e) passed. Only minor non-blocking leftovers exist (a stale sentence in the task_review.py module docstring still describing the removed owner confirmation, an outdated test method name, and a template env comment mentioning acceptance in a file this task did not touch).

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `README.md`
- `docs/daemon-api.md`
- `docs/engine-behaviour.md`
- `environment.yaml`
- `src/forgel/agent.py`
- `src/forgel/client.py`
- `src/forgel/client_cli.py`
- `src/forgel/console.py`
- `src/forgel/control_flow.py`
- `src/forgel/costs.py`
- `src/forgel/daemon.py`
- `src/forgel/escalation_routing.py`
- `src/forgel/ledger.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/release_train.py`
- `src/forgel/runtime_model.py`
- `src/forgel/task_review.py`
- `src/forgel/tasks.py`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/test_agent_native.py`
- `tests/test_chat_router.py`
- `tests/test_client.py`
- `tests/test_client_terminal_decisions.py`
- `tests/test_console.py`
- `tests/test_controller.py`
- `tests/test_controller_native.py`
- `tests/test_costs.py`
- `tests/test_daemon.py`
- `tests/test_daemon_api.py`
- `tests/test_doctor.py`
- `tests/test_runtime_model.py`
- `tests/test_storage_sessions.py`
- `tests/test_task_review.py`
- `tests/test_tasks.py`
- `tests/test_escalation_routing.py`
- `src/forgel/chat.py`
- `tests/fixtures/daemon_command_baseline.json`

## Requirements

- **AC-1**: Judged by the repository's own checks: a request to accept a task on each engine surface is refused as an action the engine does not have, and the task's status, finish moment, history and recorded result are unchanged afterwards.: pass — The client/engine `forgel task` parser no longer offers `accept`, client_cli.task refuses any other action with `client_unknown_task_action`, the chat router `/task` accepts only cancel|retry|review and the chat agent's action set has no accept; tests in test_client.py, test_chat_router.py, test_console.py and test_daemon_api.py assert refusal and an unchanged task.
- **AC-2**: Judged by the repository's own checks: sending a finished task back for rework with a stated reason still returns it to implementation with that reason recorded, on every surface that offered it.: pass — client_cli reject (rework_task), daemon task action reject, chat agent reject, controller task_rework and the coding-agent progress rework path all remain and record the reason as feedback; covered by tests in test_client.py, test_tasks.py, test_chat_router.py, test_runtime_ops.py and the e2e send-back scenarios.
- **AC-3**: Judged by the repository's own checks: a task whose review passes finishes with no acceptance decision recorded and no acceptance event, and no task history ever contains an acceptance stage.: pass — finish_reviewed marks the task done and pushes; confirm_complete and task_accept events are gone from task_review.py and ledger.py; tests assert no `acceptance` in the result and no task_accept event.
- **AC-4**: Judged by the repository's own checks: no engine surface, report or view returns an acceptance decision or reports a task as accepted.: pass — The cost report no longer reads acceptance records, the console outcome/observation no longer carries the decision, and the client task view/report has no acceptance state.
- **AC-5**: Judged by the repository's own checks: no runtime pass completes a task parked for an acceptance decision, reconciles a previously accepted task, resumes a task into an acceptance stage, or records an acceptance decision or acceptance event.: pass — The daemon loops calling accept_parked_green_tasks and reconcile_accepted are removed, resume_stage no longer accepts `acceptance`, and the ledger approval/event wiring for task acceptance is deleted; tests cover each removal.
- **AC-6**: Judged by the repository's own checks: a project whose stored tasks already carry an old acceptance record is left untouched and yields no acceptance outcome, report, event or stage.: pass — No migration or deletion is added; tests assert an old `result.acceptance` record survives a green finish, a routing resume and a cost report while producing no outcome, event or report line.
- **AC-7**: Judged by the repository's own checks: recovery, retry, rework, resume and completion of a task behave as before everywhere outside the removed acceptance handling.: pass — Only acceptance-specific branches were removed; the affected suites (tasks, task_review, daemon, escalation routing) still exercise recovery, retry, rework, resume and completion and pass.
- **AC-8**: Judged by the repository's own checks: the cost report carries no acceptance count, no per-decision lines and no promise of task acceptance, and still reports cost by stage and by generation.: pass — costs.py and its locale keys for acceptance counts/lines are removed, the command description no longer promises task acceptance, and per-stage/per-generation output is intact.
- **AC-9**: Judged by the repository's own checks: diagnostic output reports the pipeline without an acceptance step and without an unfilled acceptance placeholder.: pass — The pipeline report key now renders `qa={qa}, review={review}` with no acceptance entry, the doctor baseline fixture is updated and test_doctor asserts no acceptance wording.
- **AC-10**: Judged by the repository's own checks: the local console reports a finished task as finished after its review and never as accepted, and its greeting, help and outcome wording contains no acceptance of a task.: pass — Console accepted-state helpers are removed, the finish path keys on the done status, `/task accept` is refused with the usage line and the greeting/help/outcome locale strings carry no acceptance wording; covered by test_console.
- **AC-11**: Judged by the repository's own checks: the action set and instructions handed to the chat agent contain no accept action, no description and no example of accepting a task, describe a task's process as ending at review, and still declare and handle rework.: pass — AGENT_ACTIONS and CHAT_ACTION_SPECS have no accept, the prompt's accept entry and task_process wording are corrected to 'QA and review for a task', and reject/rework stays declared and handled.
- **AC-12**: Judged by the repository's own checks: no allowed operation of the deciding agent at any stage is an accept operation, and rework still returns work to implementation.: pass — `accept` is removed from control_flow.CONTROLLER_OPERATIONS, controller.decide validates against OPERATIONS and raises ControllerError for accept instead of falling through to rework, and rework remains declared for the stages; covered by test_controller and test_controller_native.
- **AC-13**: Judged by the repository's own checks: the process description delivered to models states review as the last stage and contains no statement that a role accepts a task or that acceptance is a stage of a task.: pass — runtime_model PROCESS/ROLES no longer state that a role accepts a task or that acceptance is a stage; test_runtime_model asserts review as last stage and the absence of acceptance statements.
- **AC-14**: Judged by reading the text: help, the command reference, the published API documentation and the current product documentation state review as the last stage, list no acceptance action, contain no acceptance command, step or wording for tasks, and name only commands that exist.: pass — README, docs/daemon-api.md (task action list), docs/engine-behaviour.md, tests/e2e/README.md and the en/ru help strings are updated: no task-accept command or step remains and their command lists match the parsers; PLAN.md and the behaviour audit remain as historical records per the non-goal.
- **AC-15**: Judged by reading the text: recorded product decisions, past release records, changelog entries and past audit snapshots are unchanged.: pass — None of those historical records are part of the attributed change; the decision table, CHANGELOG and audit snapshots still read as recorded.
- **AC-16**: Judged by the declared real-terminal run: under its existing declared name the scenario shows that asking the client to accept a finished task is not carried out, no acceptance outcome appears on the terminal, no acceptance is recorded, and the task keeps its status, finish moment and history.: pass — SCENARIOS still declares task_accept in its original position and environment.yaml still names it; the re-pointed scenario checks both the client command form and the slash request, asserts no acceptance outcome on the terminal, no acceptance in the result/events/approvals, and an unchanged status, finish moment, state history and result.
- **AC-17**: Judged by the declared real-terminal run: in the same run the engine's reported view of the task shows no acceptance action and no acceptance stage, and sending the same finished task back with a stated reason succeeds and leaves it waiting for implementation with that reason readable.: pass — The scenario inspects the engine task view and parser actions for absence of accept, then sends the same finished task back from the same prompt and asserts pending status with the stated reason readable; the declared task_send_back scenario is unchanged and still passes.
- **AC-18**: Judged by the declared real-terminal run: the re-pointed scenario starts from a fully reset state, gives the same outcome whatever the order of the scenarios, and fails when the behaviour regresses.: pass — The harness restores fixtures and opens a fresh session per scenario; the re-pointed checks fail if an acceptance succeeds (non-zero exit, ok/status shape, acceptance wording, recorded acceptance, changed task) and the environment e2e gate passed.
- **AC-19**: Judged by the repository's own checks: those checks are green and none outside the removed acceptance behaviour has been deleted, skipped or weakened.: pass — QA records the task test command and environment e2e as passing; every reported test replacement named in the justifications exists in the attributed change, no skips were added, and unrelated suites (proposal accept, reconciliation, release approval) keep their tests.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The returned verdict is a pass with all 19 acceptance criteria marked met, no blocking findings, and both recorded checks (task test command and environment e2e) passing at exit code 0, so it is consistent with the recorded evidence.
- Evidence relied on: {"checks": [{"command": "env FORGEL_E2E_SCENARIOS=task_accept,task_send_back python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py", "criterion": "environment e2e", "exit_code": 0, "verdict": "pass"}, {"command": "python3 -m unittest tests.test_agent_native tests.test_chat_router tests.test_client tests.test_client_terminal_decisions tests.test_command_forwarding tests.test_console tests.test_controller tests.test_controller_native tests.test_costs tests.test_daemon tests.test_daemon_api tests.test_doctor tests.test_escalation_routing tests.test_runtime_model tests.test_storage_sessions tests.test_task_review tests.test_tasks", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: Judged by the repository's own checks: a request to accept a task on each engine surface is refused as an action the engine does not have, and the task's status, finish moment, history and recorded result are unchanged afterwards.", "**AC-2**: Judged by the repository's own checks: sending a finished task back for rework with a stated reason still returns it to implementation with that reason recorded, on every surface that offered it.", "**AC-3**: Judged by the repository's own checks: a task whose review passes finishes with no acceptance decision recorded and no acceptance event, and no task history ever contains an acceptance stage.", "**AC-4**: Judged by the repository's own checks: no engine surface, report or view returns an acceptance decision or reports a task as accepted.", "**AC-5**: Judged by the repository's own checks: no runtime pass completes a task parked for an acceptance decision, reconciles a previously accepted task, resumes a task into an acceptance stage, or records an acceptance decision or acceptance event.", "**AC-6**: Judged by the repository's own checks: a project whose stored tasks already carry an old acceptance record is left untouched and yields no acceptance outcome, report, event or stage.", "**AC-7**: Judged by the repository's own checks: recovery, retry, rework, resume and completion of a task behave as before everywhere outside the removed acceptance handling.", "**AC-8**: Judged by the repository's own checks: the cost report carries no acceptance count, no per-decision lines and no promise of task acceptance, and still reports cost by stage and by generation.", "**AC-9**: Judged by the repository's own checks: diagnostic output reports the pipeline without an acceptance step and without an unfilled acceptance placeholder.", "**AC-10**: Judged by the repository's own checks: the local console reports a finished task as finished after its review and never as accepted, and its greeting, help and outcome wording contains no acceptance of a task.", "**AC-11**: Judged by the repository's own checks: the action set and instructions handed to the chat agent contain no accept action, no description and no example of accepting a task, describe a task's process as ending at review, and still declare and handle rework.", "**AC-12**: Judged by the repository's own checks: no allowed operation of the deciding agent at any stage is an accept operation, and rework still returns work to implementation.", "**AC-13**: Judged by the repository's own checks: the process description delivered to models states review as the last stage and contains no statement that a role accepts a task or that acceptance is a stage of a task.", "**AC-14**: Judged by reading the text: help, the command reference, the published API documentation and the current product documentation state review as the last stage, list no acceptance action, contain no acceptance command, step or wording for tasks, and name only commands that exist.", "**AC-15**: Judged by reading the text: recorded product decisions, past release records, changelog entries and past audit snapshots are unchanged.", "**AC-16**: Judged by the declared real-terminal run: under its existing declared name the scenario shows that asking the client to accept a finished task is not carried out, no acceptance outcome appears on the terminal, no acceptance is recorded, and the task keeps its status, finish moment and history.", "**AC-17**: Judged by the declared real-terminal run: in the same run the engine's reported view of the task shows no acceptance action and no acceptance stage, and sending the same finished task back with a stated reason succeeds and leaves it waiting for implementation with that reason readable.", "**AC-18**: Judged by the declared real-terminal run: the re-pointed scenario starts from a fully reset state, gives the same outcome whatever the order of the scenarios, and fails when the behaviour regresses.", "**AC-19**: Judged by the repository's own checks: those checks are green and none outside the removed acceptance behaviour has been deleted, skipped or weakened."], "qa_status": "pass"}

## Test Removals

- none

- test_task_accept_json_confirms_a_finished_task: replaced -> test_task_accept_json_is_refused_and_changes_nothing
- tests/test_client.py::test_task_accept_json_does_not_finish_unfinished_work: replaced -> tests/test_client.py::test_task_accept_json_leaves_unfinished_work_unchanged and tests/test_client.py::test_task_accept_json_is_refused_and_changes_nothing
- tests/test_client_terminal_decisions.py::test_a_wrapped_acceptance_report_is_recognised: replaced -> tests/test_client_terminal_decisions.py::test_a_terminal_reporting_an_accepted_task_is_caught_as_an_outcome and tests/test_client_terminal_decisions.py::test_a_wrapped_send_back_report_carries_the_stated_reason
- tests/test_client_terminal_decisions.py::test_the_engine_reports_the_acceptance_the_gate_reads: replaced -> tests/test_client_terminal_decisions.py::test_the_engine_refuses_accepting_a_task_and_changes_nothing and tests/test_client_terminal_decisions.py::test_the_engine_reports_the_send_back_the_gate_reads
- tests/test_console.py::test_an_accepted_task_reports_only_the_outcome: replaced -> tests/test_console.py::test_a_finished_task_reports_only_the_outcome
- tests/test_console.py::test_an_accepted_task_in_a_release_is_reported: replaced -> tests/test_console.py::test_a_finished_task_in_a_release_is_reported
- tests/test_costs.py::test_accepting_a_task_records_an_acceptance: replaced -> tests/test_costs.py::test_the_removed_acceptance_reporting_is_gone and tests/test_costs.py::test_an_old_acceptance_record_is_not_reported
- tests/test_costs.py::test_rejecting_a_task_records_the_reason: replaced -> tests/test_costs.py::test_the_removed_acceptance_reporting_is_gone and tests/test_costs.py::test_an_old_acceptance_record_is_not_reported
- tests/test_daemon.py::test_an_accepted_handover_does_not_start_its_paused_source: replaced -> tests/test_daemon.py::test_a_finished_handover_does_not_start_its_paused_source
- tests/test_task_review.py::test_an_escalated_task_is_not_accepted: replaced -> tests/test_task_review.py::test_an_escalated_task_still_finishes_on_its_green_review
- tests/test_task_review.py::test_a_task_parked_for_a_person_finishes_on_its_green_review: replaced -> tests/test_task_review.py::test_a_task_parked_for_an_acceptance_is_left_untouched
- tests/test_task_review.py::test_rejecting_a_review_fails_the_task: replaced -> tests/test_task_review.py::test_the_legacy_acceptance_handlers_are_gone (acceptance rejection handler removed); the failing-review path stays covered by tests/test_task_review.py::test_a_failed_review_leaves_the_task_unfinished
- tests/test_task_review.py::test_the_owner_confirmation_leaves_the_delivered_result_alone: replaced -> tests/test_task_review.py::test_an_old_acceptance_record_is_left_exactly_as_it_is and tests/test_task_review.py::test_the_legacy_acceptance_handlers_are_gone
- tests/test_task_review.py::test_a_legacy_acceptance_resume_finishes_the_task: replaced -> tests/test_task_review.py::test_a_legacy_acceptance_stage_is_not_resumed
- tests/test_tasks.py::test_an_accepted_task_left_in_review_settles_to_done: replaced -> tests/test_tasks.py::test_an_old_acceptance_record_left_in_review_is_not_settled
- tests/test_tasks.py::test_an_accepted_handover_does_not_lift_the_paused_source: replaced -> tests/test_tasks.py::test_a_finished_handover_does_not_lift_the_paused_source
