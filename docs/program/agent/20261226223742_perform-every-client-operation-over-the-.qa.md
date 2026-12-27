# Task QA: Perform every client operation over the daemon HTTP API through the SDK

- Task: `20261226223742_perform-every-client-operation-over-the-`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-27T11:22:51+00:00

## Checks

- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ python3 -m unittest tests.test_no_daemon tests.test_paste tests.test_release_audit_session
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_no_daemon.CommandOperationContractTest.test_a_failed_command_reports_its_structured_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_no_daemon.CommandOperationContractTest.test_a_failed_command_reports_its_structured_failure", "type": "test_start"}
passed tests.test_no_daemon.CommandOperationContractTest.test_a_failed_command_reports_its_structured_failure (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056462, "status": "passed", "test": "tests.test_no_daemon.CommandOperationContractTest.test_a_failed_command_reports_its_structured_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_no_daemon.CommandOperationContractTest.test_result_text_is_not_taken_for_the_answer", "type": "test_start"}
running tests.test_no_daemon.CommandOperationContractTest.test_result_text_is_not_taken_for_the_answer
FORGEL_TEST_EVENT {"duration": 0.054918, "status": "passed", "test": "tests.test_no_daemon.CommandOperationContractTest.test_result_text_is_not_taken_for_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_no_daemon.CommandOperationContractTest.test_the_answer_comes_from_the_streamed_output", "type": "test_start"}
passed tests.test_no_daemon.CommandOperationContractTest.test_result_text_is_not_taken_for_the_answer (0.055s)
running tests.test_no_daemon.CommandOperationContractTest.test_the_answer_comes_from_the_streamed_output
passed tests.test_no_daemon.CommandOperationContractTest.test_the_answer_comes_from_the_streamed_output (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055257, "status": "passed", "test": "tests.test_no_daemon.CommandOperationContractTest.test_the_answer_comes_from_the_streamed_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle", "type": "test_start"}
running tests.test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle
passed tests.test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle (0.305s)
FORGEL_TEST_EVENT {"duration": 0.304551, "status": "passed", "test": "tests.test_no_daemon.LocalDaemonLifecycleTest.test_client_operations_use_the_engine_only_for_version_and_lifecycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly", "type": "test_start"}
running tests.test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly
passed tests.test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly (0.001s)
running tests.test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds
FORGEL_TEST_EVENT {"duration": 0.001215, "status": "passed", "test": "tests.test_no_daemon.LocalDaemonLifecycleTest.test_no_daemon_and_none_makeable_available_fails_promptly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds", "type": "test_start"}
passed tests.test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055078, "status": "passed", "test": "tests.test_no_daemon.LocalDaemonLifecycleTest.test_no_running_daemon_is_brought_up_and_the_operation_succeeds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call", "type": "test_start"}
running tests.test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call
passed tests.test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call (0.001s)
running tests.test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked
FORGEL_TEST_EVENT {"duration": 0.001033, "status": "passed", "test": "tests.test_no_daemon.NoDaemonTest.test_the_opt_out_skips_the_engine_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked", "type": "test_start"}
passed tests.test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000589, "status": "passed", "test": "tests.test_no_daemon.NoDaemonTest.test_without_the_opt_out_the_engine_is_asked", "type": "test_finish"}
running tests.test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal", "type": "test_start"}
passed tests.test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal (0.000s)
running tests.test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes
FORGEL_TEST_EVENT {"duration": 0.000251, "status": "passed", "test": "tests.test_paste.AskedToMarkPastesTest.test_a_terminal_that_does_not_know_it_gives_no_paste_signal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes", "type": "test_start"}
passed tests.test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000178, "status": "passed", "test": "tests.test_paste.AskedToMarkPastesTest.test_a_terminal_that_knows_the_marking_marks_its_pastes", "type": "test_finish"}
running tests.test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key", "type": "test_start"}
passed tests.test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000195, "status": "passed", "test": "tests.test_paste.AskedToMarkPastesTest.test_an_answer_split_over_reads_is_understood_and_carries_no_key", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes", "type": "test_start"}
running tests.test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes
passed tests.test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_paste.AskedToMarkPastesTest.test_an_unanswered_terminal_is_not_taken_to_mark_pastes", "type": "test_finish"}
running tests.test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 10.002098, "status": "passed", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send", "type": "test_start"}
passed tests.test_paste.PasteFillsTheInputWindowTest.test_a_block_handed_over_in_pieces_arrives_whole_and_sends_nothing (10.002s)
running tests.test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send
passed tests.test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send (0.068s)
running tests.test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send
FORGEL_TEST_EVENT {"duration": 0.0681, "status": "passed", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_a_piece_of_a_paste_is_the_owners_send", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send", "type": "test_start"}
passed tests.test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067119, "status": "passed", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_break_that_ends_the_pasted_text_is_the_owners_send", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_start"}
running tests.test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete
passed tests.test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053056, "status": "passed", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes", "type": "test_start"}
running tests.test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes
passed tests.test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes (0.064s)
running tests.test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries
FORGEL_TEST_EVENT {"duration": 0.064105, "status": "passed", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_marked_block_shows_an_unanswered_terminal_marks_pastes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries", "type": "test_start"}
passed tests.test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries (0.053s)
running tests.test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing
FORGEL_TEST_EVENT {"duration": 0.052689, "status": "passed", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_paste_never_sends_whatever_breaks_it_carries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing", "type": "test_start"}
passed tests.test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053401, "status": "passed", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_pasted_block_appears_whole_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing", "type": "test_start"}
running tests.test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing
passed tests.test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053362, "status": "passed", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_single_very_long_line_fills_the_window_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_start"}
running tests.test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content
passed tests.test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content (0.067s)
FORGEL_TEST_EVENT {"duration": 0.066713, "status": "passed", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing", "type": "test_start"}
running tests.test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing
passed tests.test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053507, "status": "passed", "test": "tests.test_paste.PasteFillsTheInputWindowTest.test_breaks_inside_what_arrived_are_content_and_send_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange", "type": "test_start"}
running tests.test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange
passed tests.test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange (1.288s)
FORGEL_TEST_EVENT {"duration": 1.288438, "status": "passed", "test": "tests.test_paste.PasteWhileAReplyArrivesTest.test_a_paste_during_a_reply_is_not_sent_with_that_exchange", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once", "type": "test_start"}
running tests.test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once
passed tests.test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000121, "status": "passed", "test": "tests.test_paste.PastedKeysTest.test_a_block_of_line_breaks_alone_keeps_its_breaks_and_sends_once", "type": "test_finish"}
running tests.test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000119, "status": "passed", "test": "tests.test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "tests.test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "tests.test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks", "type": "test_finish"}
passed tests.test_paste.PastedKeysTest.test_a_block_whose_breaks_arrive_as_keystrokes_is_a_pasted_block (0.000s)
running tests.test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send
passed tests.test_paste.PastedKeysTest.test_a_line_break_that_arrives_alone_stays_the_owners_send (0.000s)
running tests.test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks
passed tests.test_paste.PastedKeysTest.test_a_marked_paste_keeps_its_line_breaks (0.000s)
running tests.test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block
passed tests.test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block (0.000s)
running tests.test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000122, "status": "passed", "test": "tests.test_paste.PastedKeysTest.test_a_two_line_paste_carrying_one_break_is_a_pasted_block", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.1e-05, "status": "passed", "test": "tests.test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.9e-05, "status": "passed", "test": "tests.test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_start"}
passed tests.test_paste.PastedKeysTest.test_line_breaks_the_terminal_sends_as_returns_become_lines (0.000s)
running tests.test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content
passed tests.test_paste.PastedKeysTest.test_only_the_breaks_inside_what_arrived_become_content (0.000s)
running tests.test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner
passed tests.test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner (1.796s)
FORGEL_TEST_EVENT {"duration": 1.796251, "status": "passed", "test": "tests.test_paste.RealEngineTerminalTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_start"}
running tests.test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete
passed tests.test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete (1.762s)
FORGEL_TEST_EVENT {"duration": 1.761638, "status": "passed", "test": "tests.test_paste.RealEngineTerminalTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_finish"}
running tests.test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it", "type": "test_start"}
passed tests.test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it (1.761s)
FORGEL_TEST_EVENT {"duration": 1.761412, "status": "passed", "test": "tests.test_paste.RealEngineTerminalTest.test_a_pasted_block_waits_and_goes_out_once_the_owner_sends_it", "type": "test_finish"}
running tests.test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_start"}
passed tests.test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent (1.747s)
FORGEL_TEST_EVENT {"duration": 1.747026, "status": "passed", "test": "tests.test_paste.RealEngineTerminalTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_finish"}
running tests.test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_start"}
passed tests.test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before (1.743s)
FORGEL_TEST_EVENT {"duration": 1.742623, "status": "passed", "test": "tests.test_paste.RealEngineTerminalTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_finish"}
running tests.test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_start"}
passed tests.test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner (0.528s)
FORGEL_TEST_EVENT {"duration": 0.527634, "status": "passed", "test": "tests.test_paste.RealTerminalPasteTest.test_a_block_that_ends_with_a_break_waits_for_the_owner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_start"}
running tests.test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete
passed tests.test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete (0.555s)
FORGEL_TEST_EVENT {"duration": 0.555111, "status": "passed", "test": "tests.test_paste.RealTerminalPasteTest.test_a_large_block_of_long_lines_arrives_complete", "type": "test_finish"}
running tests.test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner", "type": "test_start"}
passed tests.test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner (0.528s)
FORGEL_TEST_EVENT {"duration": 0.528211, "status": "passed", "test": "tests.test_paste.RealTerminalPasteTest.test_a_pasted_block_fills_the_window_and_waits_for_the_owner", "type": "test_finish"}
running tests.test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_start"}
passed tests.test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent (0.532s)
FORGEL_TEST_EVENT {"duration": 0.532327, "status": "passed", "test": "tests.test_paste.RealTerminalPasteTest.test_a_pasted_line_is_edited_before_it_is_sent", "type": "test_finish"}
running tests.test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_start"}
passed tests.test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content (0.543s)
FORGEL_TEST_EVENT {"duration": 0.542757, "status": "passed", "test": "tests.test_paste.RealTerminalPasteTest.test_a_terminal_that_never_answers_gets_the_lines_as_content", "type": "test_finish"}
running tests.test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_start"}
passed tests.test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends (0.550s)
FORGEL_TEST_EVENT {"duration": 0.549957, "status": "passed", "test": "tests.test_paste.RealTerminalPasteTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_finish"}
running tests.test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_start"}
passed tests.test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before (0.534s)
FORGEL_TEST_EVENT {"duration": 0.534401, "status": "passed", "test": "tests.test_paste.RealTerminalPasteTest.test_nothing_pasted_still_moves_and_sends_as_before", "type": "test_finish"}
running tests.test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window", "type": "test_start"}
passed tests.test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window (0.536s)
FORGEL_TEST_EVENT {"duration": 0.53577, "status": "passed", "test": "tests.test_paste.RealTerminalPasteTest.test_without_a_paste_signal_the_lines_fill_the_window", "type": "test_finish"}
running tests.test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message", "type": "test_start"}
passed tests.test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message (0.065s)
FORGEL_TEST_EVENT {"duration": 0.064954, "status": "passed", "test": "tests.test_paste.SendByTheOwnerTest.test_a_block_that_ends_with_a_break_is_still_one_message", "type": "test_finish"}
running tests.test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text", "type": "test_start"}
passed tests.test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053613, "status": "passed", "test": "tests.test_paste.SendByTheOwnerTest.test_a_pasted_block_is_edited_like_typed_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once", "type": "test_start"}
running tests.test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once
passed tests.test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once (0.067s)
FORGEL_TEST_EVENT {"duration": 0.067461, "status": "passed", "test": "tests.test_paste.SendByTheOwnerTest.test_the_send_after_the_paste_carries_the_block_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message", "type": "test_start"}
running tests.test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message
passed tests.test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064027, "status": "passed", "test": "tests.test_paste.SendByTheOwnerTest.test_the_send_delivers_the_pasted_block_as_one_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send", "type": "test_start"}
running tests.test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send
passed tests.test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send (0.064s)
running tests.test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing
FORGEL_TEST_EVENT {"duration": 0.063682, "status": "passed", "test": "tests.test_paste.SendByTheOwnerTest.test_the_send_right_after_a_marked_paste_is_the_owners_send", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing", "type": "test_start"}
passed tests.test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053224, "status": "passed", "test": "tests.test_paste.SendByTheOwnerTest.test_the_send_with_an_empty_window_sends_nothing", "type": "test_finish"}
running tests.test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000125, "status": "passed", "test": "tests.test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back", "type": "test_start"}
passed tests.test_paste.TerminalPasteModeTest.test_a_stream_that_is_not_a_terminal_is_asked_for_nothing (0.000s)
running tests.test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back
passed tests.test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back (0.000s)
running tests.test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "tests.test_paste.TerminalPasteModeTest.test_a_terminal_is_asked_to_mark_a_paste_and_given_it_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out", "type": "test_start"}
passed tests.test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out (0.065s)
running tests.test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends
FORGEL_TEST_EVENT {"duration": 0.065014, "status": "passed", "test": "tests.test_paste.TypingStaysAsItWasTest.test_a_line_break_that_arrives_alone_carries_the_typed_text_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends", "type": "test_start"}
passed tests.test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends (0.066s)
running tests.test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends
FORGEL_TEST_EVENT {"duration": 0.065573, "status": "passed", "test": "tests.test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_an_editing_key_still_sends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_start"}
passed tests.test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065355, "status": "passed", "test": "tests.test_paste.TypingStaysAsItWasTest.test_an_enter_followed_by_more_typing_still_sends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged", "type": "test_start"}
running tests.test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged
passed tests.test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054029, "status": "passed", "test": "tests.test_paste.TypingStaysAsItWasTest.test_moving_between_lines_and_editing_inside_one_is_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work", "type": "test_start"}
running tests.test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work
passed tests.test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work (0.063s)
FORGEL_TEST_EVENT {"duration": 0.062698, "status": "passed", "test": "tests.test_paste.TypingStaysAsItWasTest.test_typed_characters_and_the_send_still_work", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words (5.208s)
FORGEL_TEST_EVENT {"duration": 5.20833, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_multi_answer_question_marks_entries_together_with_typed_words", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown (4.834s)
FORGEL_TEST_EVENT {"duration": 4.833808, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_already_waiting_when_the_session_opens_is_shown", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent (5.031s)
FORGEL_TEST_EVENT {"duration": 5.03125, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_is_shown_and_its_answer_reaches_the_agent", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_start"}
forgel answer: no question with id q-next-release
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting (4.777s)
FORGEL_TEST_EVENT {"duration": 4.777443, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_left_by_a_finished_request_keeps_waiting", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once (6.047s)
FORGEL_TEST_EVENT {"duration": 6.046842, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_that_arrives_while_the_owner_waits_is_drawn_at_once", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered (4.831s)
FORGEL_TEST_EVENT {"duration": 4.831413, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_keeps_is_shown_at_rest_and_answered", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered (4.878s)
FORGEL_TEST_EVENT {"duration": 4.87805, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_question_the_engine_still_waits_for_is_answered", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project (8.063s)
FORGEL_TEST_EVENT {"duration": 8.063133, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour (10.050s)
FORGEL_TEST_EVENT {"duration": 10.050397, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_one_session_shows_every_owner_visible_behaviour", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in (5.134s)
FORGEL_TEST_EVENT {"duration": 5.13416, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_caret_walks_the_rows_a_long_message_is_drawn_in", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words (5.089s)
FORGEL_TEST_EVENT {"duration": 5.08878, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_checks_the_engine_keeps_are_marked_together_with_typed_words", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message (7.125s)
FORGEL_TEST_EVENT {"duration": 7.125423, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_project_modes_show_one_projects_messages_or_every_message", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live (34.114s)
FORGEL_TEST_EVENT {"duration": 34.113969, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_the_running_work_and_its_progress_are_shown_live", "type": "test_finish"}
running tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_start"}
passed tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn (4.881s)
FORGEL_TEST_EVENT {"duration": 4.881238, "status": "passed", "test": "tests.test_release_audit_session.WholeSessionProofTest.test_two_waiting_questions_are_one_list_each_answered_in_turn", "type": "test_finish"}

----------------------------------------------------------------------
Ran 70 tests in 136.225s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 70, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
