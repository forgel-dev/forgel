# Task QA: Complete a remote daemon session in Forgel Code and keep the client repository's checks green

- Task: `20261229193413_complete-a-remote-daemon-session-in-forg`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-30T11:47:39+00:00

## Checks

- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ python3 -m unittest tests.test_live_work tests.test_release_audit_session tests.test_remote_target tests.test_install.SourceCheckToolsetTest
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_start"}
passed tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged (2.468s)
running tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs
FORGEL_TEST_EVENT {"duration": 2.467592, "status": "passed", "test": "tests.test_live_work.CapturedStreamTest.test_the_state_of_a_captured_stream_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_start"}
passed tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs (2.474s)
running tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing
FORGEL_TEST_EVENT {"duration": 2.473604, "status": "passed", "test": "tests.test_live_work.EndingRequestTest.test_the_last_state_is_composed_while_the_request_still_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing (2.472s)
FORGEL_TEST_EVENT {"duration": 2.472078, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_a_quiet_period_keeps_the_running_work_and_writes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown
passed tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown (1.271s)
FORGEL_TEST_EVENT {"duration": 1.271438, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_running_work_is_masked_before_it_is_shown", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves
passed tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves (2.478s)
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives
FORGEL_TEST_EVENT {"duration": 2.478059, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_follows_the_work_as_it_moves", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives (2.476s)
running tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it
FORGEL_TEST_EVENT {"duration": 2.475961, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_running_task_before_the_answer_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_start"}
passed tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it (2.479s)
FORGEL_TEST_EVENT {"duration": 2.479198, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_names_the_stage_a_release_reached_and_follows_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work
passed tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work (2.476s)
FORGEL_TEST_EVENT {"duration": 2.475652, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_of_a_session_with_no_project_shows_the_daemons_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_start"}
running tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached
passed tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached (2.473s)
running tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached
FORGEL_TEST_EVENT {"duration": 2.472698, "status": "passed", "test": "tests.test_live_work.RunningWorkTest.test_the_section_settles_on_the_work_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000139, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_start"}
passed tests.test_live_work.SectionShapeTest.test_a_failed_work_settles_on_what_it_reached (0.000s)
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000197, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_start"}
running tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display
passed tests.test_live_work.SectionShapeTest.test_a_long_running_work_is_shortened_to_the_display (0.000s)
running tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own
FORGEL_TEST_EVENT {"duration": 9.1e-05, "status": "passed", "test": "tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_a_read_of_the_retaken_task_shows_it_in_progress", "type": "test_start"}
passed tests.test_live_work.SectionShapeTest.test_a_release_stage_is_named_even_with_no_task_of_its_own (0.000s)
running tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached
passed tests.test_live_work.SectionShapeTest.test_an_interrupted_work_settles_on_what_it_reached (0.000s)
running tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated
passed tests.test_live_work.SectionShapeTest.test_an_outcome_with_no_work_named_is_still_stated (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it
passed tests.test_live_work.SectionShapeTest.test_the_running_task_is_named_and_the_stage_is_named_beside_it (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language
passed tests.test_live_work.SectionShapeTest.test_the_section_speaks_the_owners_language (0.000s)
running tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work
passed tests.test_live_work.SectionShapeTest.test_the_settled_outcome_takes_the_place_of_the_running_work (0.000s)
running tests.test_live_work.SettledOutcomeTest.test_a_read_of_the_retaken_task_shows_it_in_progress
passed tests.test_live_work.SettledOutcomeTest.test_a_read_of_the_retaken_task_shows_it_in_progress (0.058s)
running tests.test_live_work.SettledOutcomeTest.test_a_report_delivered_before_the_work_settled_keeps_the_outcome
FORGEL_TEST_EVENT {"duration": 0.057876, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_a_read_of_the_retaken_task_shows_it_in_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_a_report_delivered_before_the_work_settled_keeps_the_outcome", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_a_report_delivered_before_the_work_settled_keeps_the_outcome (0.057s)
running tests.test_live_work.SettledOutcomeTest.test_a_report_of_no_work_before_the_failure_keeps_the_failed_task_named
FORGEL_TEST_EVENT {"duration": 0.05704, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_a_report_delivered_before_the_work_settled_keeps_the_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_a_report_of_no_work_before_the_failure_keeps_the_failed_task_named", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_a_report_of_no_work_before_the_failure_keeps_the_failed_task_named (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057614, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_a_report_of_no_work_before_the_failure_keeps_the_failed_task_named", "type": "test_finish"}
running tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_start"}
passed tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it (2.490s)
FORGEL_TEST_EVENT {"duration": 2.490088, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_an_interrupt_before_the_request_starts_still_interrupts_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_new_work_of_another_task_replaces_the_settled_outcome", "type": "test_start"}
running tests.test_live_work.SettledOutcomeTest.test_new_work_of_another_task_replaces_the_settled_outcome
passed tests.test_live_work.SettledOutcomeTest.test_new_work_of_another_task_replaces_the_settled_outcome (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057436, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_new_work_of_another_task_replaces_the_settled_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_start"}
running tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome
passed tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome (3.693s)
FORGEL_TEST_EVENT {"duration": 3.69338, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_the_next_work_replaces_the_settled_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_taken_up_again_on_the_ended_task_is_shown_in_progress", "type": "test_start"}
running tests.test_live_work.SettledOutcomeTest.test_work_taken_up_again_on_the_ended_task_is_shown_in_progress
passed tests.test_live_work.SettledOutcomeTest.test_work_taken_up_again_on_the_ended_task_is_shown_in_progress (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058566, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_taken_up_again_on_the_ended_task_is_shown_in_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_start"}
running tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed
passed tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed (1.277s)
FORGEL_TEST_EVENT {"duration": 1.276609, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_fails_is_shown_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_start"}
running tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted
passed tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted (23.127s)
FORGEL_TEST_EVENT {"duration": 23.1265, "status": "passed", "test": "tests.test_live_work.SettledOutcomeTest.test_work_that_is_interrupted_is_shown_as_interrupted", "type": "test_finish"}
running tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_start"}
passed tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000198, "status": "passed", "test": "tests.test_live_work.TerminalGivenBackTest.test_nothing_is_written_after_the_terminal_is_given_back", "type": "test_finish"}
running tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_start"}
passed tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are (2.474s)
FORGEL_TEST_EVENT {"duration": 2.474427, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_progress_leaves_the_journal_and_the_typed_text_as_they_are", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_start"}
running tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing
passed tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing (2.472s)
FORGEL_TEST_EVENT {"duration": 2.471836, "status": "passed", "test": "tests.test_live_work.TerminalStaysUsableTest.test_scrolling_and_a_window_that_kept_its_size_write_nothing", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words (5.760s)
FORGEL_TEST_EVENT {"duration": 5.76008, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown (5.372s)
FORGEL_TEST_EVENT {"duration": 5.372048, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent (5.387s)
FORGEL_TEST_EVENT {"duration": 5.386882, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_start"}
forgel answer: no question with id q-next-release
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting (5.814s)
FORGEL_TEST_EVENT {"duration": 5.813537, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once (6.334s)
FORGEL_TEST_EVENT {"duration": 6.333777, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered (4.835s)
FORGEL_TEST_EVENT {"duration": 4.834609, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered (4.523s)
FORGEL_TEST_EVENT {"duration": 4.523271, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project (7.620s)
FORGEL_TEST_EVENT {"duration": 7.619657, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour (10.705s)
FORGEL_TEST_EVENT {"duration": 10.704693, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in (4.959s)
FORGEL_TEST_EVENT {"duration": 4.958944, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words (4.806s)
FORGEL_TEST_EVENT {"duration": 4.806293, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message (6.614s)
FORGEL_TEST_EVENT {"duration": 6.614201, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live (33.755s)
FORGEL_TEST_EVENT {"duration": 33.755036, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn (5.076s)
FORGEL_TEST_EVENT {"duration": 5.076458, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again (0.106s)
FORGEL_TEST_EVENT {"duration": 0.10577, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_connect_dials_the_remote_daemon_again", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104634, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_environment_settings_are_honoured_and_direct_option_wins", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation (0.156s)
FORGEL_TEST_EVENT {"duration": 0.156393, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_incompatible_interface_version_refuses_without_an_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon", "type": "test_start"}
running tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon
passed tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104692, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_one_shot_operations_use_the_remote_daemon", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token (0.157s)
FORGEL_TEST_EVENT {"duration": 0.156882, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_refusal_quotes_no_token", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly (0.155s)
FORGEL_TEST_EVENT {"duration": 0.155081, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_operation_version_mismatch_is_reported_clearly", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token (0.154s)
FORGEL_TEST_EVENT {"duration": 0.1545, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_refused_token_carries_the_daemons_reason_without_the_token", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged (0.328s)
FORGEL_TEST_EVENT {"duration": 0.32843, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_same_machine_start_is_unchanged", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named (0.209s)
FORGEL_TEST_EVENT {"duration": 0.208601, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unprotected_channel_and_disabled_remote_access_are_named", "type": "test_finish"}
running tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon (0.105s)
running tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent
FORGEL_TEST_EVENT {"duration": 0.104721, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unreachable_daemon_starts_no_local_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent", "type": "test_start"}
passed tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent (0.103s)
FORGEL_TEST_EVENT {"duration": 0.10348, "status": "passed", "test": "tests.test_remote_target.RemoteConnectionTest.test_unverified_peer_states_token_was_not_sent", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement (0.410s)
FORGEL_TEST_EVENT {"duration": 0.409911, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_interactive_failure_stays_open_and_repeats_the_statement", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target (0.409s)
FORGEL_TEST_EVENT {"duration": 0.408714, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_missing_or_unreadable_engine_does_not_block_a_remote_target", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target
passed tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target (0.406s)
FORGEL_TEST_EVENT {"duration": 0.406369, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_readable_engine_version_does_not_decide_the_remote_target", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message (0.764s)
FORGEL_TEST_EVENT {"duration": 0.764442, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_failure_removes_the_indicator_and_keeps_the_message", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message (0.156s)
FORGEL_TEST_EVENT {"duration": 0.156132, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_removes_the_indicator_and_keeps_the_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks (0.206s)
FORGEL_TEST_EVENT {"duration": 0.206455, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_interrupt_slash_command_projects_and_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind", "type": "test_start"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind (0.157s)
FORGEL_TEST_EVENT {"duration": 0.157355, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_prompt_questions_are_shown_and_answered_for_each_kind", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form (0.155s)
FORGEL_TEST_EVENT {"duration": 0.154761, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_question_shows_options_and_typed_form", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives (0.967s)
FORGEL_TEST_EVENT {"duration": 0.967499, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_request_shows_in_flight_and_answer_as_it_arrives", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost (0.255s)
FORGEL_TEST_EVENT {"duration": 0.255398, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_session_reconnects_after_the_connection_is_lost", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers (0.156s)
FORGEL_TEST_EVENT {"duration": 0.155598, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_single_multiple_and_typed_question_answers", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer (0.157s)
FORGEL_TEST_EVENT {"duration": 0.157287, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_remote_streamed_reply_and_question_answer", "type": "test_finish"}
running tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable", "type": "test_start"}
passed tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable (0.410s)
FORGEL_TEST_EVENT {"duration": 0.409609, "status": "passed", "test": "tests.test_remote_target.RemoteInteractiveTest.test_startup_identity_block_shows_the_local_engine_version_or_unavailable", "type": "test_finish"}
running tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused", "type": "test_start"}
passed tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused (0.000s)
running tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request
FORGEL_TEST_EVENT {"duration": 0.000498, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_incomplete_or_unusable_settings_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request", "type": "test_start"}
passed tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015601, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_interactive_refuses_bad_settings_and_repeats_on_a_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action", "type": "test_start"}
running tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action
passed tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action (0.004s)
running tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback
FORGEL_TEST_EVENT {"duration": 0.003985, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_one_shot_refuses_bad_settings_before_any_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback", "type": "test_start"}
passed tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000104, "status": "passed", "test": "tests.test_remote_target.RemoteSettingsTest.test_precedence_and_environment_fallback", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep (0.088s)
FORGEL_TEST_EVENT {"duration": 0.087705, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_a_foreign_tree_is_still_refused_without_grep", "type": "test_finish"}
running tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer", "type": "test_start"}
passed tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer (3.794s)
FORGEL_TEST_EVENT {"duration": 3.793987, "status": "passed", "test": "tests.test_install.SourceCheckToolsetTest.test_the_checkout_is_installed_when_grep_cannot_answer", "type": "test_finish"}

----------------------------------------------------------------------
Ran 73 tests in 178.788s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 73, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
