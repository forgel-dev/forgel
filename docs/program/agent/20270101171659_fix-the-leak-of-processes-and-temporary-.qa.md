# Task QA: Fix the leak of processes and temporary homes left behind by end-to-end and test runs

- Task: `20270101171659_fix-the-leak-of-processes-and-temporary-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2027-01-01T18:32:56+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_resource_cleanup
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_resource_cleanup.DaemonStopContainmentTest.test_an_engine_started_after_the_stop_takes_up_work_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.DaemonStopContainmentTest.test_an_engine_started_after_the_stop_takes_up_work_again", "type": "test_start"}
passed tests.test_resource_cleanup.DaemonStopContainmentTest.test_an_engine_started_after_the_stop_takes_up_work_again (3.809s)
FORGEL_TEST_EVENT {"duration": 3.808581, "status": "passed", "test": "tests.test_resource_cleanup.DaemonStopContainmentTest.test_an_engine_started_after_the_stop_takes_up_work_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.DaemonStopContainmentTest.test_stopping_the_daemon_ends_the_active_tasks_process_tree", "type": "test_start"}
running tests.test_resource_cleanup.DaemonStopContainmentTest.test_stopping_the_daemon_ends_the_active_tasks_process_tree
passed tests.test_resource_cleanup.DaemonStopContainmentTest.test_stopping_the_daemon_ends_the_active_tasks_process_tree (3.153s)
FORGEL_TEST_EVENT {"duration": 3.152935, "status": "passed", "test": "tests.test_resource_cleanup.DaemonStopContainmentTest.test_stopping_the_daemon_ends_the_active_tasks_process_tree", "type": "test_finish"}
running tests.test_resource_cleanup.ReapingTest.test_a_corrupt_record_never_fails_a_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.ReapingTest.test_a_corrupt_record_never_fails_a_run", "type": "test_start"}
passed tests.test_resource_cleanup.ReapingTest.test_a_corrupt_record_never_fails_a_run (0.470s)
FORGEL_TEST_EVENT {"duration": 0.470301, "status": "passed", "test": "tests.test_resource_cleanup.ReapingTest.test_a_corrupt_record_never_fails_a_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.ReapingTest.test_a_later_run_reaps_a_stale_home_and_its_orphaned_processes", "type": "test_start"}
running tests.test_resource_cleanup.ReapingTest.test_a_later_run_reaps_a_stale_home_and_its_orphaned_processes
passed tests.test_resource_cleanup.ReapingTest.test_a_later_run_reaps_a_stale_home_and_its_orphaned_processes (0.891s)
FORGEL_TEST_EVENT {"duration": 0.89057, "status": "passed", "test": "tests.test_resource_cleanup.ReapingTest.test_a_later_run_reaps_a_stale_home_and_its_orphaned_processes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.ReapingTest.test_reaping_is_repeatable", "type": "test_start"}
running tests.test_resource_cleanup.ReapingTest.test_reaping_is_repeatable
passed tests.test_resource_cleanup.ReapingTest.test_reaping_is_repeatable (0.420s)
FORGEL_TEST_EVENT {"duration": 0.42038, "status": "passed", "test": "tests.test_resource_cleanup.ReapingTest.test_reaping_is_repeatable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.ReapingTest.test_reaping_leaves_a_live_run_untouched", "type": "test_start"}
running tests.test_resource_cleanup.ReapingTest.test_reaping_leaves_a_live_run_untouched
passed tests.test_resource_cleanup.ReapingTest.test_reaping_leaves_a_live_run_untouched (0.496s)
FORGEL_TEST_EVENT {"duration": 0.495602, "status": "passed", "test": "tests.test_resource_cleanup.ReapingTest.test_reaping_leaves_a_live_run_untouched", "type": "test_finish"}
running tests.test_resource_cleanup.RunLeftoverCleanupTest.test_a_run_after_an_aborted_one_sees_the_same_starting_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.RunLeftoverCleanupTest.test_a_run_after_an_aborted_one_sees_the_same_starting_state", "type": "test_start"}
passed tests.test_resource_cleanup.RunLeftoverCleanupTest.test_a_run_after_an_aborted_one_sees_the_same_starting_state (1.934s)
FORGEL_TEST_EVENT {"duration": 1.933601, "status": "passed", "test": "tests.test_resource_cleanup.RunLeftoverCleanupTest.test_a_run_after_an_aborted_one_sees_the_same_starting_state", "type": "test_finish"}
running tests.test_resource_cleanup.RunLeftoverCleanupTest.test_a_run_that_completes_leaves_no_process_or_temp_home
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.RunLeftoverCleanupTest.test_a_run_that_completes_leaves_no_process_or_temp_home", "type": "test_start"}
passed tests.test_resource_cleanup.RunLeftoverCleanupTest.test_a_run_that_completes_leaves_no_process_or_temp_home (0.689s)
FORGEL_TEST_EVENT {"duration": 0.688949, "status": "passed", "test": "tests.test_resource_cleanup.RunLeftoverCleanupTest.test_a_run_that_completes_leaves_no_process_or_temp_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.RunLeftoverCleanupTest.test_an_interrupted_run_leaves_no_process_or_temp_home", "type": "test_start"}
running tests.test_resource_cleanup.RunLeftoverCleanupTest.test_an_interrupted_run_leaves_no_process_or_temp_home
passed tests.test_resource_cleanup.RunLeftoverCleanupTest.test_an_interrupted_run_leaves_no_process_or_temp_home (1.121s)
FORGEL_TEST_EVENT {"duration": 1.120895, "status": "passed", "test": "tests.test_resource_cleanup.RunLeftoverCleanupTest.test_an_interrupted_run_leaves_no_process_or_temp_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.RunLeftoverCleanupTest.test_repeated_runs_accumulate_nothing", "type": "test_start"}
running tests.test_resource_cleanup.RunLeftoverCleanupTest.test_repeated_runs_accumulate_nothing
passed tests.test_resource_cleanup.RunLeftoverCleanupTest.test_repeated_runs_accumulate_nothing (2.051s)
FORGEL_TEST_EVENT {"duration": 2.051083, "status": "passed", "test": "tests.test_resource_cleanup.RunLeftoverCleanupTest.test_repeated_runs_accumulate_nothing", "type": "test_finish"}
running tests.test_resource_cleanup.SupervisedRunContainmentTest.test_a_supervised_command_ends_its_detached_descendants
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.SupervisedRunContainmentTest.test_a_supervised_command_ends_its_detached_descendants", "type": "test_start"}
passed tests.test_resource_cleanup.SupervisedRunContainmentTest.test_a_supervised_command_ends_its_detached_descendants (1.414s)
FORGEL_TEST_EVENT {"duration": 1.413696, "status": "passed", "test": "tests.test_resource_cleanup.SupervisedRunContainmentTest.test_a_supervised_command_ends_its_detached_descendants", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.SupervisedRunContainmentTest.test_interrupted_supervision_ends_descendants_and_removes_temp_dirs", "type": "test_start"}
running tests.test_resource_cleanup.SupervisedRunContainmentTest.test_interrupted_supervision_ends_descendants_and_removes_temp_dirs
passed tests.test_resource_cleanup.SupervisedRunContainmentTest.test_interrupted_supervision_ends_descendants_and_removes_temp_dirs (1.566s)
FORGEL_TEST_EVENT {"duration": 1.566334, "status": "passed", "test": "tests.test_resource_cleanup.SupervisedRunContainmentTest.test_interrupted_supervision_ends_descendants_and_removes_temp_dirs", "type": "test_finish"}
running tests.test_resource_cleanup.WatchdogContainmentTest.test_the_watchdog_ends_a_stopped_commands_detached_and_stubborn_tree
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_resource_cleanup.WatchdogContainmentTest.test_the_watchdog_ends_a_stopped_commands_detached_and_stubborn_tree", "type": "test_start"}
passed tests.test_resource_cleanup.WatchdogContainmentTest.test_the_watchdog_ends_a_stopped_commands_detached_and_stubborn_tree (1.345s)
FORGEL_TEST_EVENT {"duration": 1.34501, "status": "passed", "test": "tests.test_resource_cleanup.WatchdogContainmentTest.test_the_watchdog_ends_a_stopped_commands_detached_and_stubborn_tree", "type": "test_finish"}

----------------------------------------------------------------------
Ran 13 tests in 19.360s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 13, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
