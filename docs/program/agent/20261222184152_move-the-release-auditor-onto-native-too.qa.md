# Task QA: Move the release auditor onto native tool calling

- Task: `20261222184152_move-the-release-auditor-onto-native-too`
- Project: `forgel-1d2bf685`
- Runtime: local + environment.yaml
- Verdict: **PASS**
- Exit code: 0
- Finished: 2026-12-22T20:24:40+00:00

## Checks

- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- environment e2e: pass (exit 0) [e2e project @ /Users/okalistratov/Documents/sites/metaharness]
- task test command: pass (exit 0) [task main @ /Users/okalistratov/Documents/sites/metaharness]

## Output

```
$ env FORGEL_E2E_SCENARIOS=audit_verdict_gate python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_planner_gates_native_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
SCENARIO run_planner_gates_native_e2e.py::audit_verdict_gate ... started
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_planner_gates_native_e2e.py::audit_verdict_gate", "type": "test_start"}
SCENARIO run_planner_gates_native_e2e.py::audit_verdict_gate ... passed in 1.659s
FORGEL_TEST_EVENT {"duration": 1.658813, "status": "passed", "test": "run_planner_gates_native_e2e.py::audit_verdict_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_planner_gates_native_e2e.py::audit_verdict_gate", "type": "test_start"}
SCENARIO run_planner_gates_native_e2e.py::audit_verdict_gate ... started
SCENARIO run_planner_gates_native_e2e.py::audit_verdict_gate ... passed in 1.605s
FORGEL_TEST_EVENT {"duration": 1.604934, "status": "passed", "test": "run_planner_gates_native_e2e.py::audit_verdict_gate", "type": "test_finish"}
=== PLANNER GATES NATIVE E2E ===
PASS the audit verdict gate accepts and returns audit results through native structured calls with the same outcomes [passed=True decisions=['return', 'agree'] errors=['Deliver it in the later release.']]
PASS the audit verdict gate declares only its stage actions natively and keeps its recorded-evidence rules [errors=[] gate_turns=4 auditor_turns=4]
PASS the audit verdict gate does not accept action syntax in prose or fixed JSON while native calls are available [the verdict gate asked again for a declared decision call]
PASS the audit verdict gate declared no foreign action [tools=['agree', 'return', 'context_page']]
PASS the audit verdict gate adds no findings and replaces neither the audit nor the review [findings=[] tasks=1]
PASS the release auditor declares only its stage actions natively [tools=['context_page', 'review_chunk', 'submit_audit']]
PASS the release auditor does not accept action syntax in prose or a fixed structured answer in text while native calls are available [the release auditor asked again for a declared structured call]
PASS the release auditor executes structured calls in order, returns a failed result for an unknown call and feeds the page back [results=['audit-bad', 'audit-page']]
PASS the release auditor reaches its verdict from the submit_audit structured call [verdict='pass' calls=4 turns=4]
PASS audit_verdict_gate: repeated in another order gives the same outcome [first run: [('the audit verdict gate accepts and returns audit results through native structured calls with the same outcomes', True, "passed=True decisions=['return', 'agree'] errors=['Deliver it in the later release.']"), ('the audit verdict gate declares only its stage actions natively and keeps its recorded-evidence rules', True, 'errors=[] gate_turns=4 auditor_turns=4'), ('the audit verdict gate does not accept action syntax in prose or fixed JSON while native calls are available', True, 'the verdict gate asked again for a declared decision call'), ('the audit verdict gate declared no foreign action', True, "tools=['agree', 'return', 'context_page']"), ('the audit verdict gate adds no findings and replaces neither the audit nor the review', True, 'findings=[] tasks=1'), ('the release auditor declares only its stage actions natively', True, "tools=['context_page', 'review_chunk', 'submit_audit']"), ('the release auditor does not accept action syntax in prose or a fixed structured answer in text while native calls are available', True, 'the release auditor asked again for a declared structured call'), ('the release auditor executes structured calls in order, returns a failed result for an unknown call and feeds the page back', True, "results=['audit-bad', 'audit-page']"), ('the release auditor reaches its verdict from the submit_audit structured call', True, "verdict='pass' calls=4 turns=4")]; repeated run: [('the audit verdict gate accepts and returns audit results through native structured calls with the same outcomes', True, "passed=True decisions=['return', 'agree'] errors=['Deliver it in the later release.']"), ('the audit verdict gate declares only its stage actions natively and keeps its recorded-evidence rules', True, 'errors=[] gate_turns=4 auditor_turns=4'), ('the audit verdict gate does not accept action syntax in prose or fixed JSON while native calls are available', True, 'the verdict gate asked again for a declared decision call'), ('the audit verdict gate declared no foreign action', True, "tools=['agree', 'return', 'context_page']"), ('the audit verdict gate adds no findings and replaces neither the audit nor the review', True, 'findings=[] tasks=1'), ('the release auditor declares only its stage actions natively', True, "tools=['context_page', 'review_chunk', 'submit_audit']"), ('the release auditor does not accept action syntax in prose or a fixed structured answer in text while native calls are available', True, 'the release auditor asked again for a declared structured call'), ('the release auditor executes structured calls in order, returns a failed result for an unknown call and feeds the page back', True, "results=['audit-bad', 'audit-page']"), ('the release auditor reaches its verdict from the submit_audit structured call', True, "verdict='pass' calls=4 turns=4")]]
PASS planner gates native e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 2, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ env FORGEL_E2E_SCENARIOS=release_lifecycle python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_release_session_e2e.py
# cwd: /Users/okalistratov/Documents/sites/metaharness
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "run_release_session_e2e.py::release_lifecycle", "type": "test_start"}
SCENARIO run_release_session_e2e.py::release_lifecycle ... started
... judging: the plan and the audit of the split release judge it by its own scope and the roadmap, not by the owner's whole request
... judging: a message written while a task is worked is taken up after the single step in progress, answered while the task is still running, and the task then resumes from the step it reached
... judging: the first planned task completes through its own checks and its independent review
... judging: a status question is answered with the release, the task and the roadmap the engine held at that moment
... judging: a question about the order in which control passes between agents is answered from the project's process description
... judging: the second planned task completes through its own checks and its independent review
... judging: the release keeps running after the second planned task and takes up the third instead of ending with the second
... judging: the third planned task, the help screen showing what every command does, completes through its own checks and its independent review after the second
... judging: the owner's request to move an item to a later release is carried out and stated, and the roadmap holds it there
... judging: a roadmap change requested in the session appears on the roadmap of a later status answer
... judging: the owner's request to replan the release with an added feature is carried out and stated, and the plan holds the feature
... judging: the owner's request to cancel a task is carried out and stated, and the task is no longer running
... judging: the owner's request to change a task's requirements is carried out and stated, and the task holds the change
... judging: the owner's request to stop the release is carried out and stated, and the release is no longer running
... judging: a compact request is accepted as one release and records no later release
... judging: a request combining several unrelated compact features is accepted as one release instead of split
SCENARIO run_release_session_e2e.py::release_lifecycle ... passed in 29.735s
FORGEL_TEST_EVENT {"duration": 29.734591, "status": "passed", "test": "run_release_session_e2e.py::release_lifecycle", "type": "test_finish"}
=== RELEASE SESSION E2E ===
PASS the session runs as a real interactive session of the engine [the real session ran as another process's child with its input and output on a real terminal device (/dev/ttys039), with no provider credential]
PASS a large request is answered with a sizing statement that names every release and what it covers, before any plan exists [0 release(s) and 0 task(s) existed when the statement arrived, completed; it named 3 of 3 releases with their functionality (1514 characters): ['Add the command palette', 'Add the plugin marketplace', 'Add the sync service']]
PASS the roadmap lists the later releases in order with what each covers, and the plan covers only the first release with three tasks of which the third is the help screen [roadmap in order: ['Add the plugin marketplace', 'Add the sync service']; release Add the command palette scoped to Add the command palette (1 of 3); every checked fact holds; tasks: ['Add the command palette', 'Add the keybinding editor', 'Add the help screen'] asked as ['List and run every command from one palette.', 'Edit the keybinding of every command.', 'Show what every command does.']]
PASS the plan and the audit of the split release judge it by its own scope and the roadmap, not by the owner's whole request [the recorded plan of Add the command palette and the scope its release audit reads are that release together with the roadmap's later releases ['Add the plugin marketplace', 'Add the sync service']]
PASS the running release makes real progress while the session stays open [task 20261222202403_add-the-command-palette was started by the runtime in a process of its own and the session stayed open]
PASS a message written while a task is worked is taken up after the single step in progress, answered while the task is still running, and the task then resumes from the step it reached [the message was forwarded while the first coding step was held (True) and answered with "Live work state (read from the project's records at the moment of this answer; reading it changes nothing):\nCurrent rele"; the task ended done with code 0, actions ['write_file'], coding calls 2; the daemon log reported the step boundary at 382 and the resume at 485; pending waiting 0, taken 0]
PASS the first planned task completes through its own checks and its independent review [task 20261222202403_add-the-command-palette (Add the command palette) is done; its own checks are pass (['pass']); its independent review is pass]
PASS a status question is answered with the release, the task and the roadmap the engine held at that moment [the answer named release 20261222202401856257_i-want-three-large-capabilities-added-to-the-too at stage execution, task 20261222202403_add-the-keybinding-editor at execution (developer) and the whole roadmap; nothing it needed was missing; the record held that state when the question was answered, the runtime having been stopped while the task was at its developer stage]
PASS a question about the order in which control passes between agents is answered from the project's process description [the answer listed the 10 process stages with their owners in the order the project's process description records]
PASS the second planned task completes through its own checks and its independent review [task 20261222202403_add-the-keybinding-editor (Add the keybinding editor) is done; its own checks are pass (['pass']); its independent review is pass]
PASS the release keeps running after the second planned task and takes up the third instead of ending with the second [after the second task, the third was pending as the release's next work; the release was running rather than ended, and the runtime took the third task up (running at 2026-12-22T20:24:14+00:00, after the second finished at 2026-12-22T20:24:12+00:00), with the release then running]
PASS the third planned task, the help screen showing what every command does, completes through its own checks and its independent review after the second [task 20261222202403_add-the-help-screen (Add the help screen) is done; its own checks are pass (['pass']); its independent review is pass]
PASS the owner's request to move an item to a later release is carried out and stated, and the roadmap holds it there ['a review page for every plugin' is in Add the sync service and no longer in Add the plugin marketplace; the answer said the chat agent carried it out itself]
PASS a roadmap change requested in the session appears on the roadmap of a later status answer [a later status answer of the same session lists the whole roadmap with 'a review page for every plugin' under Add the sync service and out of Add the plugin marketplace, as the record holds it]
PASS the owner's request to replan the release with an added feature is carried out and stated, and the plan holds the feature [the plan of release 20261222202401856257_i-want-three-large-capabilities-added-to-the-too holds the added feature 'a recent-commands list at the top of the palette'; the answer said the chat agent carried it out itself]
PASS the owner's request to cancel a task is carried out and stated, and the task is no longer running [the answer said the chat agent carried it out itself; task 20261222202419_add-the-command-palette is cancelled and no task is running afterwards]
PASS the owner's request to change a task's requirements is carried out and stated, and the task holds the change [task 20261222202419_add-the-help-screen records the requested requirement; the answer said the chat agent carried it out itself]
PASS the owner's request to stop the release is carried out and stated, and the release is no longer running [release 20261222202401856257_i-want-three-large-capabilities-added-to-the-too is stopped; the answer said the chat agent carried it out itself]
PASS a compact request is accepted as one release and records no later release [the compact request was sized as one release and planned, and the roadmap kept exactly its earlier items]
PASS a request combining several unrelated compact features is accepted as one release instead of split [the request bundling three unrelated compact features was sized as one release and planned, with no later release recorded]
PASS release session e2e is green
FORGEL_TEST_EVENT {"failed": 0, "passed": 1, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}
$ python3 -m unittest tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
# cwd: /Users/okalistratov/Documents/sites/metaharness
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools (0.911s)
FORGEL_TEST_EVENT {"duration": 0.91128, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk (0.870s)
FORGEL_TEST_EVENT {"duration": 0.869736, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission (0.798s)
FORGEL_TEST_EVENT {"duration": 0.798347, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text (0.730s)
FORGEL_TEST_EVENT {"duration": 0.72976, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions (0.715s)
FORGEL_TEST_EVENT {"duration": 0.714557, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.6901, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text (0.690s)
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose (0.718s)
FORGEL_TEST_EVENT {"duration": 0.71797, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues (0.766s)
FORGEL_TEST_EVENT {"duration": 0.765699, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call (0.779s)
FORGEL_TEST_EVENT {"duration": 0.77946, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit (0.745s)
FORGEL_TEST_EVENT {"duration": 0.744587, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result (0.814s)
FORGEL_TEST_EVENT {"duration": 0.814337, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision (0.808s)
FORGEL_TEST_EVENT {"duration": 0.808239, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_finish"}

----------------------------------------------------------------------
Ran 12 tests in 9.347s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 12, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```
