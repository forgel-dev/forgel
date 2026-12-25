# Task QA: Run each project in its own synchronous worker thread inside one daemon

- Task: `20261225151842_run-each-project-in-its-own-synchronous-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-25T16:19:54+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=owner_message_step_boundary python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 4.850s
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... started
FORGEL_TEST_EVENT {"duration": 4.850187, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_start"}
SCENARIO run_release_session_e2e.py::owner_message_step_boundary ... passed in 4.706s
FORGEL_TEST_EVENT {"duration": 4.706268, "status": "passed", "test": "run_release_session_e2e.py::owner_message_step_boundary", "type": "test_finish"}
=== RELEASE SESSION E2E ===
PASS with the real daemon working on a task, two owner messages are taken up in order after the single step in progress, answered while the task still runs and the task then resumes from the step it reached [every checked fact holds; roles ['coding', 'classify', 'agent', 'classify', 'agent', 'coding', 'completion', 'review', 'verdict_gate']; actions ['write_file']; missing []; daemon exit 0]
PASS owner_message_step_boundary: repeated in another order gives the same outcome [first run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1}; repeated run: {'facts': {'both messages reached the running daemon': True, 'the daemon took them up in order after one step and before the next': True, 'both answers are distinct, in order and neither was merged': True, 'the question is answered from the roadmap, release, task and control flow': True, 'the daemon reported the step boundary and the resumption': True, 'the task resumed from the step it reached and completed': True, 'no message waited for a later iteration': True}, 'coding_calls': 2, 'agent_calls': 2, 'actions': ['write_file'], 'first_answer_has_state': True, 'second_answer': 'The next stage follows the recorded release order.', 'step_boundary_logged': True, 'resume_logged': True, 'task_status': 'done', 'release_count': 1}]
PASS state reset: every scenario starts from a fresh project state and the reset stays proportionate [the scenarios ran 1 time(s) in two orders taking 9.6s and their fresh-state reset took 0.76s (limit 7.17s)]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 2, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_parallel_projects
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019527, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_crashing_project_iteration_does_not_stop_the_daemon", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working (0.039s)
FORGEL_TEST_EVENT {"duration": 0.038999, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_failing_project_leaves_the_daemon_and_other_projects_working", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019876, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_held_step_in_one_project_does_not_delay_another", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time (0.523s)
running tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside
FORGEL_TEST_EVENT {"duration": 0.523246, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_limit_of_one_works_on_one_project_at_a_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside (0.031s)
FORGEL_TEST_EVENT {"duration": 0.030557, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_project_records_the_same_outcome_alone_and_alongside", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order (0.020s)
FORGEL_TEST_EVENT {"duration": 0.019637, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_a_projects_own_steps_never_overlap_and_keep_their_order", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060693, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_an_owner_message_is_taken_up_for_its_project_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched
passed tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched (0.020s)
FORGEL_TEST_EVENT {"duration": 0.02011, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_interrupting_one_projects_request_leaves_another_untouched", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025744, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_one_daemon_serves_both_projects_in_worker_threads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project
passed tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project (0.022s)
FORGEL_TEST_EVENT {"duration": 0.021682, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_question_answers_stay_with_their_own_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit", "type": "test_start"}
running tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit
passed tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008654, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_daemon_refuses_an_unusable_configured_limit", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004525, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_default_limit_is_more_than_one_and_bad_values_are_refused", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes (0.048s)
FORGEL_TEST_EVENT {"duration": 0.048385, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_the_limit_bounds_projects_in_progress_and_every_one_finishes", "type": "test_finish"}
running tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back", "type": "test_start"}
passed tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back (0.035s)
FORGEL_TEST_EVENT {"duration": 0.034845, "status": "passed", "test": "tests.test_parallel_projects.ParallelProjectsTest.test_waiting_projects_hold_no_other_project_back", "type": "test_finish"}

----------------------------------------------------------------------
Ran 14 tests in 0.877s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 14, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
