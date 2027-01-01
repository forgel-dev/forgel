# Task QA: Keep Forgel Code typing responsive in every session condition

- Task: `20270101171659_keep-forgel-code-typing-responsive-in-ev`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2027-01-01T20:29:48+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task code @ /Users/okalistratov/Documents/sites/code]

## Output

```
$ env FORGEL_E2E_SCENARIOS=typing python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
=== CLIENT TERMINAL E2E ===
PASS provisioning: the installed client and the real client library are built from the project's repositories in the run's own environment [ts/sites/code; the library /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-zvivw0xi/forgel-client-terminal-8t6ezmt_/client/lib/python3.14/site-packages/sdk/__init__.py reports 0.3.0a1 and came from file:///Users/okalistratov/Documents/sites/sdk; both live inside the run's own environment /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-zvivw0xi/forgel-client-terminal-8t6ezmt_/client]
PASS installed copy: the launched client is an installed, versioned copy [launched /var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-zvivw0xi/forgel-client-terminal-8t6ezmt_/client/bin/forgel-code, which reports forgel-code 0.18.0-alpha.4 minimum supported engine version: 0.1.0]
PASS identity source: the installed client and the running engine report their own versions [the installed client reports '0.18.0-alpha.4' and the engine running in this stack reports '0.27.0-alpha.9']
PASS project pick: the project is picked through the client's own interface and is the engine's session [the client reported '{"command": "use", "project": "terminal-e2e-c4f339c8", "ok": true, "result": {"ok": true, "kind": "use", "text": "Selected terminal e2e (terminal-e2e-c4f339c8) for session local.", "error": "", "session": "local", "project": {"id": "terminal-e2e-c4f339c8", "name": "terminal e2e"}}}'; the engine's session holds 'terminal-e2e-c4f339c8', expected 'terminal-e2e-c4f339c8']
PASS client path: the installed client's operations use the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; forbidden: none]
PASS daemon lifecycle: the client's first operation started exactly one local daemon through the engine's own life-cycle operation [, 'text': 'Daemon is running (pid 28880, engine 0.27.0-alpha.9). Network access is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 28880, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 28880, 'started': True, 'running': True, 'parsed': True, 'exit': 0},)]
PASS same-machine access: the client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS client path: the run's own inspections of engine state are kept apart from the client's recorded invocations [expected the run's own session inspection taken between two records of the client's invocations not to add a record; the client's recorded invocations went from 2 to 2]
SCENARIO run_client_terminal_e2e.py::typing ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_client_terminal_e2e.py::typing", "type": "test_start"}
PASS typing: the scenario begins with no daemon serving the run's home [r/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/fr-zvivw0xi/forgel-client-terminal-8t6ezmt_ before the scenario's first client operation; observed daemon pids: none; engine status: {'ok': True, 'kind': 'daemon', 'text': 'No daemon is running. Network access is disabled.', 'error': '', 'operation': 'status', 'running': False, 'pid': 0, 'host': '', 'version': '', 'engine': '', 'network_access': False}]
PASS session: the installed client draws its prompt on the terminal [60101000104_tern-task tern completed 3, last: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing: the whole message is echoed and nothing above it is rewritten [prompt rows show '0103_wren-task wren · queued 3, next: 20260101000105_kite-task kite ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingLatencyProbe │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘'; the rows above the input line are the same as the ones the terminal already had]
PASS typing: a typed character is on the screen at once [the first keystroke 'T' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing: the character typed last is not delayed [the last keystroke 'e' was measured at 0.0 ms (bound 100.0 ms)]
PASS typing latency: the scripted answer starts arriving progressively on the terminal [ast: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: the answer kept arriving progressively on the terminal while the message was typed [k wren · queued 3, next: 20260101000105_kite-task kite … current action: answer the owner terminal e2e ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingWhileStreaming │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: the live work condition runs with a populated session on screen [ast: 20260101000103_wren-task wren · queued 3, next: 20260101000105_kite-task kite … current action: working on the request ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: live work events arrived on the terminal while the message was typed [ction: read_file app/fixture_notes/for_the_owner/written_for_the_activity_view/and_kept_… ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐ │ forgel> TypingWhileWorkRunsDuringLiveWork │ └──────────────────────────────────────────────────────────────────────────────────────────────────┘ project: terminal e2e · no release under way no task under way]
PASS typing latency: every keystroke typed in the idle and settled condition appears within 100 ms [0.0 ms (observation 2.0 ms), #4 'w' 0.0 ms (observation 2.3 ms), #5 'L' 0.0 ms (observation 2.3 ms), #6 'i' 0.0 ms (observation 2.0 ms), #7 'v' 0.0 ms (observation 2.0 ms), #8 'e' 0.0 ms (observation 3.2 ms), #9 'W' 0.0 ms (observation 1.7 ms), #10 'o' 0.0 ms (observation 1.9 ms), #11 'r' 0.0 ms (observation 2.5 ms), #12 'k' 0.0 ms (observation 2.3 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: every keystroke typed in the answer arriving progressively condition appears within 100 ms [ (observation 2.6 ms), #12 'S' 0.0 ms (observation 1.5 ms), #13 't' 0.0 ms (observation 1.6 ms), #14 'r' 1.6 ms (observation 1.4 ms), #15 'e' 0.0 ms (observation 1.5 ms), #16 'a' 0.0 ms (observation 1.4 ms), #17 'm' 0.0 ms (observation 1.7 ms), #18 'i' 0.0 ms (observation 3.2 ms), #19 'n' 2.2 ms (observation 1.4 ms), #20 'g' 1.4 ms (observation 1.4 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: every keystroke typed in the live work events with a populated session condition appears within 100 ms [ (observation 2.7 ms), #25 'g' 3.1 ms (observation 3.2 ms), #26 'L' 0.0 ms (observation 2.7 ms), #27 'i' 3.2 ms (observation 2.9 ms), #28 'v' 2.4 ms (observation 2.2 ms), #29 'e' 2.0 ms (observation 2.1 ms), #30 'W' 1.5 ms (observation 1.5 ms), #31 'o' 1.5 ms (observation 1.5 ms), #32 'r' 1.5 ms (observation 1.7 ms), #33 'k' 1.6 ms (observation 1.6 ms); every keystroke is within the 100.0 ms bound]
PASS typing latency: the slowest measured keystroke of the run is reported and within 100 ms [the slowest measured keystroke of the run is 's' (#19) at 4.9 ms in the live work events with a populated session condition (bound 100.0 ms)]
PASS typing: the client used the engine executable only for the local daemon's life cycle and the engine's own version report [expected only the local daemon's life cycle (starting it, stopping it and reporting its state) and the engine's own version report; recorded engine invocations: version --json; daemon --ensure --json; daemon --ensure --json; forbidden: none]
PASS typing: the client's first operation started exactly one local daemon through the engine's own life-cycle operation and that daemon served the whole scenario [ss is disabled.', 'error': '', 'operation': 'status', 'running': True, 'pid': 28936, 'host': 'Mac-mini.local', 'version': '0.27.0-alpha.9', 'engine': '/Users/okalistratov/Documents/sites/metaharness', 'network_access': False}, lifecycle results ({'pid': 28936, 'started': True, 'running': True, 'parsed': True, 'exit': 0}, {'pid': 28936, 'started': False, 'running': True, 'parsed': True, 'exit': 0})]
PASS typing: the same-machine client reached the daemon with nothing configured for access [expected no address or token supplied by the run and the daemon's automatic same-machine access files present; configured access variables: none; daemon endpoint present: True; daemon token present: True]
PASS typing: the scenario's terminal sessions and displays are stopped and gone before the next scenario [expected no terminal or display process of the scenario to remain; closed displays: :18949; still running: none]
SCENARIO run_client_terminal_e2e.py::typing ... passed in 37.153s
FORGEL_TEST_EVENT {"duration": 37.152615, "status": "passed", "test": "run_client_terminal_e2e.py::typing", "type": "test_finish"}
PASS scenario progress: every scenario reported its start and its finished outcome while the run proceeded [started 1 of 1 scenario(s) and reported the finished outcome of 1; missing: none]
INFO state reset: the 1 scenario(s) ran in 37.2s and the state reset between them took 1.81s (observation only)
PASS cleanup: no terminal, display or engine process started by the run remains afterwards [every terminal, display and engine process started by the run has ended]
PASS client terminal e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_typing_stream_render tests.test_answer_while_typing tests.test_typing_delay
# cwd: /Users/okalistratov/Documents/sites/code
running tests.test_typing_stream_render.BoundedWorkTest.test_a_growing_answer_keeps_its_rows_and_adds_the_new_ones
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_stream_render.BoundedWorkTest.test_a_growing_answer_keeps_its_rows_and_adds_the_new_ones", "type": "test_start"}
passed tests.test_typing_stream_render.BoundedWorkTest.test_a_growing_answer_keeps_its_rows_and_adds_the_new_ones (0.116s)
FORGEL_TEST_EVENT {"duration": 0.115819, "status": "passed", "test": "tests.test_typing_stream_render.BoundedWorkTest.test_a_growing_answer_keeps_its_rows_and_adds_the_new_ones", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_stream_render.BoundedWorkTest.test_a_piece_joining_a_long_answer_renders_only_that_piece", "type": "test_start"}
running tests.test_typing_stream_render.BoundedWorkTest.test_a_piece_joining_a_long_answer_renders_only_that_piece
passed tests.test_typing_stream_render.BoundedWorkTest.test_a_piece_joining_a_long_answer_renders_only_that_piece (0.200s)
FORGEL_TEST_EVENT {"duration": 0.199989, "status": "passed", "test": "tests.test_typing_stream_render.BoundedWorkTest.test_a_piece_joining_a_long_answer_renders_only_that_piece", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_stream_render.MatchingRowsTest.test_every_prefix_of_marked_up_answers_matches", "type": "test_start"}
running tests.test_typing_stream_render.MatchingRowsTest.test_every_prefix_of_marked_up_answers_matches
passed tests.test_typing_stream_render.MatchingRowsTest.test_every_prefix_of_marked_up_answers_matches (0.283s)
FORGEL_TEST_EVENT {"duration": 0.283473, "status": "passed", "test": "tests.test_typing_stream_render.MatchingRowsTest.test_every_prefix_of_marked_up_answers_matches", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_stream_render.MatchingRowsTest.test_random_documents_grown_by_pieces_match", "type": "test_start"}
running tests.test_typing_stream_render.MatchingRowsTest.test_random_documents_grown_by_pieces_match
passed tests.test_typing_stream_render.MatchingRowsTest.test_random_documents_grown_by_pieces_match (0.595s)
FORGEL_TEST_EVENT {"duration": 0.595405, "status": "passed", "test": "tests.test_typing_stream_render.MatchingRowsTest.test_random_documents_grown_by_pieces_match", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_full_screen_arriving_answer_keeps_coming_while_typing", "type": "test_start"}
running tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_full_screen_arriving_answer_keeps_coming_while_typing
passed tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_full_screen_arriving_answer_keeps_coming_while_typing (2.067s)
running tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_long_fast_stream_keeps_both_typing_and_the_answer_moving
FORGEL_TEST_EVENT {"duration": 2.067494, "status": "passed", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_full_screen_arriving_answer_keeps_coming_while_typing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_long_fast_stream_keeps_both_typing_and_the_answer_moving", "type": "test_start"}
passed tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_long_fast_stream_keeps_both_typing_and_the_answer_moving (2.096s)
running tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_one_piece_answer_arrives_while_the_owner_types
FORGEL_TEST_EVENT {"duration": 2.096283, "status": "passed", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_long_fast_stream_keeps_both_typing_and_the_answer_moving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_one_piece_answer_arrives_while_the_owner_types", "type": "test_start"}
passed tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_one_piece_answer_arrives_while_the_owner_types (1.161s)
FORGEL_TEST_EVENT {"duration": 1.160805, "status": "passed", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_a_one_piece_answer_arrives_while_the_owner_types", "type": "test_finish"}
running tests.test_answer_while_typing.AnswerWhileTypingCase.test_arriving_rows_above_the_input_window_are_not_rewritten
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_arriving_rows_above_the_input_window_are_not_rewritten", "type": "test_start"}
passed tests.test_answer_while_typing.AnswerWhileTypingCase.test_arriving_rows_above_the_input_window_are_not_rewritten (1.825s)
FORGEL_TEST_EVENT {"duration": 1.824894, "status": "passed", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_arriving_rows_above_the_input_window_are_not_rewritten", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_continuous_fast_typing_never_holds_the_answer_back", "type": "test_start"}
running tests.test_answer_while_typing.AnswerWhileTypingCase.test_continuous_fast_typing_never_holds_the_answer_back
passed tests.test_answer_while_typing.AnswerWhileTypingCase.test_continuous_fast_typing_never_holds_the_answer_back (1.460s)
FORGEL_TEST_EVENT {"duration": 1.459707, "status": "passed", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_continuous_fast_typing_never_holds_the_answer_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_editing_and_pasting_while_the_answer_arrives", "type": "test_start"}
running tests.test_answer_while_typing.AnswerWhileTypingCase.test_editing_and_pasting_while_the_answer_arrives
passed tests.test_answer_while_typing.AnswerWhileTypingCase.test_editing_and_pasting_while_the_answer_arrives (2.124s)
running tests.test_answer_while_typing.AnswerWhileTypingCase.test_the_answer_keeps_arriving_while_the_owner_keeps_typing
FORGEL_TEST_EVENT {"duration": 2.124039, "status": "passed", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_editing_and_pasting_while_the_answer_arrives", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_the_answer_keeps_arriving_while_the_owner_keeps_typing", "type": "test_start"}
passed tests.test_answer_while_typing.AnswerWhileTypingCase.test_the_answer_keeps_arriving_while_the_owner_keeps_typing (3.377s)
FORGEL_TEST_EVENT {"duration": 3.37666, "status": "passed", "test": "tests.test_answer_while_typing.AnswerWhileTypingCase.test_the_answer_keeps_arriving_while_the_owner_keeps_typing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_answer_while_typing.ColourAnswerWhileTypingCase.test_a_marked_up_answer_keeps_arriving_while_the_owner_types", "type": "test_start"}
running tests.test_answer_while_typing.ColourAnswerWhileTypingCase.test_a_marked_up_answer_keeps_arriving_while_the_owner_types
passed tests.test_answer_while_typing.ColourAnswerWhileTypingCase.test_a_marked_up_answer_keeps_arriving_while_the_owner_types (2.305s)
FORGEL_TEST_EVENT {"duration": 2.304955, "status": "passed", "test": "tests.test_answer_while_typing.ColourAnswerWhileTypingCase.test_a_marked_up_answer_keeps_arriving_while_the_owner_types", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_answer_while_typing.ColourAnswerWhileTypingCase.test_typing_beside_a_long_answer_that_keeps_arriving_meets_the_bound", "type": "test_start"}
running tests.test_answer_while_typing.ColourAnswerWhileTypingCase.test_typing_beside_a_long_answer_that_keeps_arriving_meets_the_bound
passed tests.test_answer_while_typing.ColourAnswerWhileTypingCase.test_typing_beside_a_long_answer_that_keeps_arriving_meets_the_bound (2.611s)
FORGEL_TEST_EVENT {"duration": 2.610942, "status": "passed", "test": "tests.test_answer_while_typing.ColourAnswerWhileTypingCase.test_typing_beside_a_long_answer_that_keeps_arriving_meets_the_bound", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_delay.BackgroundRepaintTest.test_typing_is_displayed_while_a_background_repaint_is_held_open", "type": "test_start"}
running tests.test_typing_delay.BackgroundRepaintTest.test_typing_is_displayed_while_a_background_repaint_is_held_open
passed tests.test_typing_delay.BackgroundRepaintTest.test_typing_is_displayed_while_a_background_repaint_is_held_open (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060883, "status": "passed", "test": "tests.test_typing_delay.BackgroundRepaintTest.test_typing_is_displayed_while_a_background_repaint_is_held_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_delay.BackgroundRepaintTest.test_typing_is_displayed_while_a_background_state_update_is_held", "type": "test_start"}
running tests.test_typing_delay.BackgroundRepaintTest.test_typing_is_displayed_while_a_background_state_update_is_held
passed tests.test_typing_delay.BackgroundRepaintTest.test_typing_is_displayed_while_a_background_state_update_is_held (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059094, "status": "passed", "test": "tests.test_typing_delay.BackgroundRepaintTest.test_typing_is_displayed_while_a_background_state_update_is_held", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_delay.BackgroundStateReadTest.test_typing_is_displayed_while_a_state_read_is_held_open", "type": "test_start"}
running tests.test_typing_delay.BackgroundStateReadTest.test_typing_is_displayed_while_a_state_read_is_held_open
passed tests.test_typing_delay.BackgroundStateReadTest.test_typing_is_displayed_while_a_state_read_is_held_open (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079526, "status": "passed", "test": "tests.test_typing_delay.BackgroundStateReadTest.test_typing_is_displayed_while_a_state_read_is_held_open", "type": "test_finish"}
running tests.test_typing_delay.IdleTypingTest.test_a_keystroke_in_an_idle_session_is_displayed_under_the_bound
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_delay.IdleTypingTest.test_a_keystroke_in_an_idle_session_is_displayed_under_the_bound", "type": "test_start"}
passed tests.test_typing_delay.IdleTypingTest.test_a_keystroke_in_an_idle_session_is_displayed_under_the_bound (0.060s)
running tests.test_typing_delay.IdleTypingTest.test_a_sentence_typed_quickly_is_echoed_whole_and_in_order
FORGEL_TEST_EVENT {"duration": 0.059674, "status": "passed", "test": "tests.test_typing_delay.IdleTypingTest.test_a_keystroke_in_an_idle_session_is_displayed_under_the_bound", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_delay.IdleTypingTest.test_a_sentence_typed_quickly_is_echoed_whole_and_in_order", "type": "test_start"}
passed tests.test_typing_delay.IdleTypingTest.test_a_sentence_typed_quickly_is_echoed_whole_and_in_order (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057225, "status": "passed", "test": "tests.test_typing_delay.IdleTypingTest.test_a_sentence_typed_quickly_is_echoed_whole_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_delay.LongTranscriptTest.test_typing_beside_a_long_live_answer_meets_the_bound", "type": "test_start"}
running tests.test_typing_delay.LongTranscriptTest.test_typing_beside_a_long_live_answer_meets_the_bound
passed tests.test_typing_delay.LongTranscriptTest.test_typing_beside_a_long_live_answer_meets_the_bound (0.764s)
FORGEL_TEST_EVENT {"duration": 0.76376, "status": "passed", "test": "tests.test_typing_delay.LongTranscriptTest.test_typing_beside_a_long_live_answer_meets_the_bound", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_delay.LongTranscriptTest.test_typing_on_a_full_screen_does_not_grow_with_the_rows", "type": "test_start"}
running tests.test_typing_delay.LongTranscriptTest.test_typing_on_a_full_screen_does_not_grow_with_the_rows
passed tests.test_typing_delay.LongTranscriptTest.test_typing_on_a_full_screen_does_not_grow_with_the_rows (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066432, "status": "passed", "test": "tests.test_typing_delay.LongTranscriptTest.test_typing_on_a_full_screen_does_not_grow_with_the_rows", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_typing_delay.StreamingAndLiveWorkTest.test_typing_during_a_streaming_reply_and_live_events_meets_the_bound", "type": "test_start"}
running tests.test_typing_delay.StreamingAndLiveWorkTest.test_typing_during_a_streaming_reply_and_live_events_meets_the_bound
passed tests.test_typing_delay.StreamingAndLiveWorkTest.test_typing_during_a_streaming_reply_and_live_events_meets_the_bound (0.488s)
FORGEL_TEST_EVENT {"duration": 0.487787, "status": "passed", "test": "tests.test_typing_delay.StreamingAndLiveWorkTest.test_typing_during_a_streaming_reply_and_live_events_meets_the_bound", "type": "test_finish"}

----------------------------------------------------------------------
Ran 21 tests in 21.857s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 21, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
