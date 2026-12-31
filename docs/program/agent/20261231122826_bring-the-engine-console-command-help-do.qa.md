# Task QA: Bring the engine console, command help, doctor output and command documentation in line with the commands that exist

- Task: `20261231122826_bring-the-engine-console-command-help-do`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-31T14:37:03+00:00

## Checks

- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ python3 -m unittest tests.test_command_surface tests.test_doctor tests.test_console tests.test_chat_router
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_command_surface.CommandSurfaceTest.test_console_quit_commands_are_recognised
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_console_quit_commands_are_recognised", "type": "test_start"}
passed tests.test_command_surface.CommandSurfaceTest.test_console_quit_commands_are_recognised (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008369, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_console_quit_commands_are_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_every_help_command_is_accepted", "type": "test_start"}
running tests.test_command_surface.CommandSurfaceTest.test_every_help_command_is_accepted
passed tests.test_command_surface.CommandSurfaceTest.test_every_help_command_is_accepted (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008836, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_every_help_command_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_help_lists_every_handled_command_in_every_language", "type": "test_start"}
running tests.test_command_surface.CommandSurfaceTest.test_help_lists_every_handled_command_in_every_language
passed tests.test_command_surface.CommandSurfaceTest.test_help_lists_every_handled_command_in_every_language (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008598, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_help_lists_every_handled_command_in_every_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_invalid_arguments_are_refused_without_model_or_state_change", "type": "test_start"}
running tests.test_command_surface.CommandSurfaceTest.test_invalid_arguments_are_refused_without_model_or_state_change
passed tests.test_command_surface.CommandSurfaceTest.test_invalid_arguments_are_refused_without_model_or_state_change (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019287, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_invalid_arguments_are_refused_without_model_or_state_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_offered_commands_match_handled_commands", "type": "test_start"}
running tests.test_command_surface.CommandSurfaceTest.test_offered_commands_match_handled_commands
passed tests.test_command_surface.CommandSurfaceTest.test_offered_commands_match_handled_commands (0.009s)
running tests.test_command_surface.CommandSurfaceTest.test_suggested_commands_match_offered_commands
FORGEL_TEST_EVENT {"duration": 0.0088, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_offered_commands_match_handled_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_suggested_commands_match_offered_commands", "type": "test_start"}
passed tests.test_command_surface.CommandSurfaceTest.test_suggested_commands_match_offered_commands (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008406, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_suggested_commands_match_offered_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_surface.CommandSurfaceTest.test_unknown_command_is_refused_without_model_or_state_change", "type": "test_start"}
running tests.test_command_surface.CommandSurfaceTest.test_unknown_command_is_refused_without_model_or_state_change
passed tests.test_command_surface.CommandSurfaceTest.test_unknown_command_is_refused_without_model_or_state_change (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011732, "status": "passed", "test": "tests.test_command_surface.CommandSurfaceTest.test_unknown_command_is_refused_without_model_or_state_change", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012157, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_description_names_local_installation_not_deployment", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled
passed tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled (0.185s)
FORGEL_TEST_EVENT {"duration": 0.18467, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_report_includes_sandbox_checks_when_enabled", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values (0.029s)
FORGEL_TEST_EVENT {"duration": 0.029178, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_report_names_only_performed_checks_with_values", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_start"}
running tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation
passed tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation (0.033s)
FORGEL_TEST_EVENT {"duration": 0.033361, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024273, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000398, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_wording_mentions_no_removed_capability", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008608, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_continued_entry_keeps_every_character", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported
passed tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007371, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_release_task_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported
passed tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027317, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_task_in_a_release_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome
passed tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023203, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_finished_task_reports_only_the_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole
passed tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015672, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_failure_context_reaches_the_explainer_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked
passed tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked (0.010s)
FORGEL_TEST_EVENT {"duration": 0.00965, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_long_wait_is_sliced_and_rechecked", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006966, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_missing_model_is_reported_with_the_setup_command", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057853, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_model_configured_after_start_enables_free_text", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059082, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_pasted_block_reaches_the_work_whole", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007655, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_fallback_mentions_retry_only_when_scheduled", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks (0.022s)
FORGEL_TEST_EVENT {"duration": 0.022459, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_release_is_reported_instead_of_its_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported
passed tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016275, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_review_stage_in_a_release_is_not_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line
passed tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line (0.015s)
running tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner
FORGEL_TEST_EVENT {"duration": 0.01515, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_running_task_has_a_visible_work_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner (0.073s)
FORGEL_TEST_EVENT {"duration": 0.073124, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_russian_free_text_request_reaches_the_planner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open
passed tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open (0.076s)
FORGEL_TEST_EVENT {"duration": 0.07564, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_script_gets_the_same_result_while_the_console_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_start"}
running tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer
passed tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer (0.049s)
FORGEL_TEST_EVENT {"duration": 0.04906, "status": "passed", "test": "tests.test_console.ConsoleTest.test_a_text_request_without_a_report_gets_a_final_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_start"}
running tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged
passed tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged (0.016s)
running tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output
FORGEL_TEST_EVENT {"duration": 0.016026, "status": "passed", "test": "tests.test_console.ConsoleTest.test_an_ordinary_failure_context_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00755, "status": "passed", "test": "tests.test_console.ConsoleTest.test_banner_stays_out_of_captured_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance", "type": "test_start"}
running tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance
passed tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008783, "status": "passed", "test": "tests.test_console.ConsoleTest.test_console_wording_contains_no_task_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_start"}
running tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do
passed tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008366, "status": "passed", "test": "tests.test_console.ConsoleTest.test_daemon_mode_returns_when_there_is_nothing_to_do", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_start"}
running tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open
passed tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open (0.298s)
FORGEL_TEST_EVENT {"duration": 0.297508, "status": "passed", "test": "tests.test_console.ConsoleTest.test_each_kind_of_failure_keeps_the_console_open", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner (0.075s)
FORGEL_TEST_EVENT {"duration": 0.075106, "status": "passed", "test": "tests.test_console.ConsoleTest.test_free_text_hands_a_product_request_to_the_planner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_start"}
running tests.test_console.ConsoleTest.test_help_puts_plain_language_first
passed tests.test_console.ConsoleTest.test_help_puts_plain_language_first (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007987, "status": "passed", "test": "tests.test_console.ConsoleTest.test_help_puts_plain_language_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_start"}
running tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console
passed tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012807, "status": "passed", "test": "tests.test_console.ConsoleTest.test_new_project_and_selection_work_in_the_console", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request (0.025s)
FORGEL_TEST_EVENT {"duration": 0.025314, "status": "passed", "test": "tests.test_console.ConsoleTest.test_outcome_explanation_uses_the_model_and_the_request", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010922, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_deferral_waits_instead_of_returning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work
passed tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work (0.015s)
running tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work
FORGEL_TEST_EVENT {"duration": 0.01462, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_finds_deferred_pending_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014464, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_start"}
running tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work
passed tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010283, "status": "passed", "test": "tests.test_console.ConsoleTest.test_peak_wait_is_none_without_pending_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_start"}
running tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console
passed tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006398, "status": "passed", "test": "tests.test_console.ConsoleTest.test_quit_and_eof_end_the_console", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_starts_with_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_starts_with_a_selected_project (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012441, "status": "passed", "test": "tests.test_console.ConsoleTest.test_starts_with_a_selected_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_start"}
running tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause
passed tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014721, "status": "passed", "test": "tests.test_console.ConsoleTest.test_task_observation_contains_the_real_cause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request
passed tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015294, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_console_refuses_a_task_accept_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag
passed tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013262, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_e2e_command_toggles_the_project_flag", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered
passed tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered (0.060s)
FORGEL_TEST_EVENT {"duration": 0.060148, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_entered_text_reaches_the_work_unaltered", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013103, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_sizing_statement_is_shown_before_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_start"}
running tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens
passed tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009352, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_is_reported_in_the_order_it_happens", "type": "test_finish"}
running tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_start"}
passed tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015497, "status": "passed", "test": "tests.test_console.ConsoleTest.test_the_work_line_is_one_line_of_its_own_and_cleared", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories (1.197s)
FORGEL_TEST_EVENT {"duration": 1.197081, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adopt_selects_and_adds_related_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created (0.380s)
FORGEL_TEST_EVENT {"duration": 0.379881, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_adoption_states_why_no_remote_was_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories
passed tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories (0.448s)
FORGEL_TEST_EVENT {"duration": 0.448071, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_github_status_reports_the_project_repositories", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project (0.090s)
FORGEL_TEST_EVENT {"duration": 0.090143, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_add_requires_a_selected_project", "type": "test_finish"}
running tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_start"}
passed tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014735, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_repo_create_and_publish_are_chat_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_start"}
running tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled
passed tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled (0.552s)
FORGEL_TEST_EVENT {"duration": 0.552485, "status": "passed", "test": "tests.test_chat_router.AdoptCommandsTest.test_tasks_can_be_listed_and_cancelled", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009556, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_former_bot_settings_have_no_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_help
passed tests.test_chat_router.RouterTest.test_help (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008331, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_help", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_list_and_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_list_and_status (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013395, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_list_and_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_new_creates_a_project
passed tests.test_chat_router.RouterTest.test_new_creates_a_project (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011323, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_creates_a_project", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_new_without_name_derives_one
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_new_without_name_derives_one (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012929, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_new_without_name_derives_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_pause_and_resume
passed tests.test_chat_router.RouterTest.test_pause_and_resume (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009001, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_pause_and_resume", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016298, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_is_blocked_before_the_release_closes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement
passed tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019491, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_production_requires_the_disclaimer_acknowledgement", "type": "test_finish"}
running tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_start"}
passed tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01424, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_reject_stays_at_the_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon
passed tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011822, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_run_reports_a_disabled_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_staging_approval_through_chat
passed tests.test_chat_router.RouterTest.test_staging_approval_through_chat (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016433, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_staging_approval_through_chat", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace
passed tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014365, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_sync_and_proposals_on_a_fresh_workspace", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_start"}
running tests.test_chat_router.RouterTest.test_unknown_project_is_reported
passed tests.test_chat_router.RouterTest.test_unknown_project_is_reported (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007607, "status": "passed", "test": "tests.test_chat_router.RouterTest.test_unknown_project_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release
passed tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072897, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_release_change_is_routed_to_replanning_that_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan
passed tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072556, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_single_task_change_is_not_routed_to_a_release_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work
passed tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065578, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_a_status_question_changes_no_running_work", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108227, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_agent_prompts_are_isolated_between_projects", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068931, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_error_keeps_earlier_results", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out
passed tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070888, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_action_that_cannot_run_is_reported_as_not_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure
passed tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure (0.077s)
FORGEL_TEST_EVENT {"duration": 0.076958, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_implicit_task_is_the_current_one_not_an_older_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing
passed tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016819, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_an_unoffered_chat_action_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints
passed tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00755, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_supports_daemon_keys_and_secret_hints", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set
passed tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set (0.046s)
FORGEL_TEST_EVENT {"duration": 0.045527, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_config_view_and_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language
passed tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017095, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_fixed_replies_follow_the_user_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause
passed tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause (0.081s)
FORGEL_TEST_EVENT {"duration": 0.081241, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010092, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_missing_selection_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message
passed tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070125, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_multiple_actions_run_in_one_message", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013335, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_new_selects_the_created_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action
passed tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action (0.074s)
FORGEL_TEST_EVENT {"duration": 0.074415, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_one_message_carries_out_every_requested_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019352, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_command_shows_and_sets_the_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text
passed tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text (0.012s)
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action
FORGEL_TEST_EVENT {"duration": 0.012267, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_peak_hours_hold_free_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action (0.076s)
FORGEL_TEST_EVENT {"duration": 0.076347, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_control_extract_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action (0.092s)
FORGEL_TEST_EVENT {"duration": 0.092108, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_direct_release_stop_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action (0.092s)
FORGEL_TEST_EVENT {"duration": 0.092173, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_plan_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action (0.072s)
FORGEL_TEST_EVENT {"duration": 0.072153, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_resume_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066779, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_release_stop_action", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072727, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_review_action_reruns_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066813, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_language_runtime_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent
passed tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent (0.065s)
FORGEL_TEST_EVENT {"duration": 0.06495, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plain_message_goes_to_the_selected_agent", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013411, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_command_queues_a_backlog", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating
passed tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating (0.013s)
running tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent
FORGEL_TEST_EVENT {"duration": 0.012784, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_plan_dry_run_previews_without_creating", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012707, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_like_message_is_not_sent_to_the_agent", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007632, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_secret_set_never_echoes_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language
passed tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language (0.097s)
FORGEL_TEST_EVENT {"duration": 0.097249, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_status_question_is_answered_in_natural_language", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017613, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_task_accept_is_refused_and_rework_still_returns_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues
passed tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues (12.206s)
FORGEL_TEST_EVENT {"duration": 12.205738, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_agent_decides_whether_the_runtime_continues", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_start"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework
passed tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework (0.129s)
FORGEL_TEST_EVENT {"duration": 0.128558, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_chat_agent_refuses_accept_and_keeps_rework", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat (0.077s)
FORGEL_TEST_EVENT {"duration": 0.077186, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_owner_can_disable_e2e_in_chat", "type": "test_finish"}
running tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan (0.016s)
running tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project
FORGEL_TEST_EVENT {"duration": 0.015984, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_the_sizing_statement_precedes_the_plan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_start"}
passed tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019089, "status": "passed", "test": "tests.test_chat_router.SelectionAndAgentTest.test_use_switches_the_selected_project", "type": "test_finish"}

----------------------------------------------------------------------
Ran 107 tests in 18.478s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 107, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
