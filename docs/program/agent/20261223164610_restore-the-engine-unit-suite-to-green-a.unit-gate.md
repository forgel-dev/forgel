# Unit Gate Record: Restore the engine unit suite to green after this release

- Task: `20261223164610_restore-the-engine-unit-suite-to-green-a`
- Repository: `main`
- Delivered tree: commit `de84e71a` plus this record
- Status: **all checks passed**, no check failed, errored or was skipped; no
  product behaviour, existing check or gate setting was changed.

## What the task found and what it changed

The complete engine unit check run already passed on the delivered tree. Every
check of the declared unit gate ended as passed, with no failure, no error and
no skip. Because no check failed, there was no behaviour to correct and no
superseded check to rewrite: this task changed no product behaviour, no
existing check and no test, and added no new test. The only file added by this
task is this record.

## The declared unit gate

The repository's declared test environment (`environment.yaml`, `env:
PYTHONPATH: src`) runs the unit checks as a single complete `unittest`
discovery over `tests`, through the repository's own test wrapper (the
`Makefile` `test` target):

```
python3 -m unittest discover -s tests
```

run as

```
env PYTHONPATH=src python3 -m forgel.test_wrapper --adapter unittest -- python3 -m unittest discover -s tests
```

The gate definition, the `tests` tree and the wrapper were not modified by
this task. The complete discovered suite holds 2397 checks. No check was
deleted, skipped, recorded as an expected failure, excluded or relaxed, and no
exclusion or filter was added.

## Run 1 — complete unit gate, discovery order

- Command: `env PYTHONPATH=src python3 -m forgel.test_wrapper --adapter unittest -- python3 -m unittest discover -s tests`
- Exit code: `0`
- `unittest` summary: `Ran 2397 tests ... OK`
- Wrapper progress summary: `passed: 2397, failed: 0, skipped: 0, terminated: 0, status: passed`
- Every check emitted `status: passed`; no failure, no error, no skip.

## Run 2 — complete unit check set, reversed order

The same complete set was discovered from `tests` with
`unittest.defaultTestLoader.discover('tests')`, flattened, reversed and
executed in one process through the standard `unittest` runner, without
changing any check.

- Result: `discovered 2397`, `testsRun 2397`, `failures 0`, `errors 0`,
  `skipped 0`
- The same 2397 checks passed in an execution order different from Run 1; the
  all-passing result does not depend on execution order and no state carried
  between checks.

## Release-changed behaviours guarded by passing checks in the complete run

All of the following checks ran and passed in both complete runs:

### Complete command output with a reachable tail

- `tests/test_command_output.py`: `PagingTest.test_pages_together_are_the_complete_output`,
  `PagingTest.test_the_last_page_carries_the_tail`,
  `PagingTest.test_a_shortened_view_names_the_rest_of_the_output`,
  `PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output`,
  `PreservedArtifactTest.test_the_tail_is_reachable_page_by_page`,
  `PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it`
- `tests/test_coding_agent.py`: `test_a_command_output_is_delivered_whole`,
  `test_a_failed_command_keeps_its_complete_output_in_the_project`,
  `test_prompt_observation_is_delivered_in_full`
- `tests/test_watchdog.py`: `test_a_long_output_is_delivered_whole`,
  `test_a_failed_command_keeps_its_complete_output_as_an_artifact`,
  `test_the_judge_sees_the_output_the_command_produced`
- `tests/test_sandbox.py`: `test_a_failed_sandbox_command_preserves_its_complete_output`,
  `test_a_long_output_is_delivered_whole_and_the_same_on_every_call`,
  `test_a_failed_setup_command_delivers_its_complete_output`
- `tests/test_task_qa.py`: `test_a_failed_test_command_keeps_its_complete_output`,
  `test_a_long_failing_qa_output_reaches_the_failure_context_whole`
- `tests/test_task_review.py`: `test_review_materials_carry_a_long_failed_command_tail`,
  `test_reviewer_read_file_observation_is_delivered_whole`
- `tests/test_release_train.py`: `test_a_long_failing_check_tail_reaches_the_audit_evidence`
- `tests/test_controller.py`: `test_a_failed_controller_run_keeps_its_complete_output`,
  `test_a_failure_context_carries_all_three_long_texts_whole`

### Owner messages and client commands handled inside the daemon's main loop, with step-boundary uptake

- `tests/test_owner_message_interruption.py`:
  `test_a_question_is_handled_after_one_step_and_work_continues`,
  `test_a_tool_call_step_finishes_before_the_message_is_handled`,
  `test_a_command_agent_yields_after_its_step_and_continues`,
  `test_another_agent_yields_after_its_step_and_continues`,
  `test_a_message_sent_while_nothing_runs_is_handled_at_once`,
  `test_messages_are_handled_one_at_a_time_in_arrival_order`,
  `test_the_suspended_work_stays_suspended_while_the_chat_agent_handles`
- `tests/test_pending_messages.py`:
  `test_a_message_sent_while_a_task_runs_is_acted_on_inside_the_daemon`,
  `test_the_boundary_acts_while_the_engine_holds_the_runtime_lease`
- `tests/test_command_forwarding.py`:
  `test_every_non_lifecycle_operation_runs_inside_the_daemon_loop`,
  `test_forwarded_requests_are_served_between_background_steps`,
  `test_the_daemon_loop_serves_between_iterations_and_not_during_one`,
  `test_forwarded_operations_are_taken_one_after_another_in_order`
- `tests/test_daemon_event_stream.py`:
  `test_main_loop_messages_and_commands_appear_in_the_stream`
- `tests/test_daemon_api.py`:
  `test_a_message_and_a_client_operation_are_both_processed_once`,
  `test_a_message_reply_arrives_through_the_contract`

### Legacy built-in bot absent, with its configuration, health reporting and deployment wiring

- `tests/test_cli_entry.py`: `test_the_removed_bot_operation_fails_as_unknown`,
  `test_the_description_names_only_offered_operations`
- `tests/test_chat_router.py`: `test_former_bot_settings_have_no_effect`
- `tests/test_doctor.py`:
  `test_doctor_warns_without_model_and_ignores_former_bot_settings`
- `tests/test_deploy.py`:
  `test_deployment_definitions_launch_the_daemon_not_a_bot`,
  `test_container_arguments_are_forgel_subcommands`
- `tests/test_daemon_api_e2e.py`: `test_the_entry_relies_on_no_telegram_behaviour`

### Daemon start, stop and status direct; every other client operation served by the daemon

- `tests/test_command_forwarding.py`:
  `test_lifecycle_operations_stay_direct_and_never_start_a_daemon`,
  `test_exempt_operations_run_directly_while_the_daemon_loop_is_frozen`,
  `test_lifecycle_commands_with_no_daemon_start_nothing`,
  `test_an_operation_with_no_daemon_starts_one_and_completes_through_it`
- `tests/test_daemon_api.py`:
  `test_lifecycle_operations_stay_direct_engine_operations`,
  `test_a_client_operation_starts_a_daemon_and_reuses_it`
- `tests/test_daemon_lifecycle.py`:
  `test_all_three_lifecycle_operations_are_recognised`,
  `test_state_does_not_start_a_worker_when_none_runs`,
  `test_stop_with_no_worker_succeeds_repeats_and_starts_nothing`,
  `test_start_after_stop_starts_a_fresh_worker`

## Documentation

No automated check that reads documentation content was added, restored or
relied on; documentation correctness stays a matter of review of its text.
