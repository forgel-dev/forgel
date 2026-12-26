# Task QA: Run each project in its own synchronous worker thread inside one daemon

- Task: `20261225151842_run-each-project-in-its-own-synchronous-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-26T06:06:38+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=owner_message_step_boundary python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 16.981s
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
FORGEL_TEST_EVENT {"duration": 16.981052, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 16.653s
FORGEL_TEST_EVENT {"duration": 16.653275, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
=== RELEASE SESSION E2E ===
PASS with the real daemon working on a task, two owner messages are taken up in order after the single step in progress, answered while the task still runs and the task then resumes from the step it reached [every checked fact holds; roles ['coding', 'classify', 'agent', 'classify', 'agent', 'coding', 'completion', 'review', 'verdict_gate']; actions ['write_file']; missing []; daemon exit 0]
PASS owner_message_step_boundary: repeated in another order gives the same outcome [first run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1}; repeated run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1}]
PASS state reset: every scenario starts from a fresh project state and the reset stays proportionate [the scenarios ran 1 time(s) in two orders taking 33.6s and their fresh-state reset took 3.69s (limit 25.23s)]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 2, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_parallel_projects
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon (0.104s)
FORGEL_TEST_EVENT {"duration": 0.103718, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_drive_request_served_in_a_cycle_does_not_rerun_projects", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_drive_request_served_in_a_cycle_does_not_rerun_projects
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_drive_request_served_in_a_cycle_does_not_rerun_projects (0.319s)
FORGEL_TEST_EVENT {"duration": 0.318728, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_drive_request_served_in_a_cycle_does_not_rerun_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working (0.202s)
FORGEL_TEST_EVENT {"duration": 0.202298, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another (0.151s)
FORGEL_TEST_EVENT {"duration": 0.15069, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time (0.637s)
FORGEL_TEST_EVENT {"duration": 0.636994, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside (0.174s)
FORGEL_TEST_EVENT {"duration": 0.173558, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_project_request_accepted_before_closing_is_answered", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_project_request_accepted_before_closing_is_answered
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_project_request_accepted_before_closing_is_answered (0.394s)
FORGEL_TEST_EVENT {"duration": 0.393554, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_project_request_accepted_before_closing_is_answered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order (0.108s)
FORGEL_TEST_EVENT {"duration": 0.107655, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated (0.552s)
PROJECT-OUTPUT-request-alpha-0c536313
FORGEL_TEST_EVENT {"duration": 0.551756, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_request_served_while_a_project_steps_stays_isolated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_restart_from_a_served_request_leaves_the_task_queued", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_restart_from_a_served_request_leaves_the_task_queued
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_restart_from_a_served_request_leaves_the_task_queued (0.075s)
FORGEL_TEST_EVENT {"duration": 0.074554, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_restart_from_a_served_request_leaves_the_task_queued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_served_request_never_runs_another_projects_work", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_served_request_never_runs_another_projects_work
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_served_request_never_runs_another_projects_work (0.045s)
FORGEL_TEST_EVENT {"duration": 0.04472, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_served_request_never_runs_another_projects_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only
passed tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only (0.255s)
FORGEL_TEST_EVENT {"duration": 0.255017, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched
passed tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched (0.114s)
FORGEL_TEST_EVENT {"duration": 0.113921, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads
passed tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads (0.132s)
FORGEL_TEST_EVENT {"duration": 0.132189, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project
passed tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project (0.115s)
FORGEL_TEST_EVENT {"duration": 0.115295, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit
passed tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042087, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused (0.021s)
FORGEL_TEST_EVENT {"duration": 0.020961, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes
passed tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes (0.257s)
FORGEL_TEST_EVENT {"duration": 0.257033, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back
passed tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back (0.206s)
FORGEL_TEST_EVENT {"duration": 0.205587, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back", "type": "test_finish"}

----------------------------------------------------------------------
Ran 19 tests in 3.907s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 19, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
