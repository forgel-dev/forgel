# Task Review: Make the test suite terminate and the real-terminal run able to drive a terminal

- Task: `20261207235245_make-the-test-suite-terminate-and-the-re`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-08T10:26:25+00:00

## Summary

The attributed change meets the task's requirements as a whole. The controller's decision loop now ends on any unreadable model answer (a raised ModelError, a reply with no JSON object, or a reply naming no usable operation) by raising a ControllerError stating that 'no answer could be obtained', instead of re-asking the same decision without end; the readable-answer path (including context-page paging) is preserved. The daemon gains a dedicated ControllerError branch that stops the affected work with that failure recorded rather than looping. Controller and daemon tests were replaced, not removed, by equivalent cases that assert a single request and the reported failure, plus the answered path; existing assertions were not weakened. Separately the real-terminal gate's isolated environment now carries the X11 client library and its input extension (libx11-6, libxtst6) alongside xvfb/xterm, with the terminal driver loading the machine's library through ctypes and refusing to run (naming the missing program/library) when a capability is absent; the select-and-copy and scrolling steps provision their own session output through the real client so each named outcome is exercised. Documentation (engine-behaviour.md, tests/e2e/README.md) is updated consistently and is review-only. QA reports the test gate and the environment e2e both pass, which resolves the one point that could not be re-derived by inspection here (that the environment test's assertions match the final Dockerfile). No secrets, generated artifacts or unrelated files are committed.

## Requirements

- FR-1: An unanswerable controller decision ends and the same request is not sent to the model service again.: pass — controller.decide now raises ControllerError on ModelError, on a non-dict reply, and on an unknown/empty operation instead of `continue`; the loop can only leave via the valid-decision break. Tests assert one request.
- FR-2: The ending is reported as a failure stating that no answer could be obtained, visible in the recorded result.: pass — ControllerError message begins 'no answer could be obtained from the model service'; the daemon test asserts it appears in result.summary and result.failure.message.
- FR-3: The failure reaches the caller and the daemon stops the affected work, recording the failure, without repeating the decision.: pass — daemon.handle_failure has a dedicated `except controller.ControllerError` branch that calls _controller_stopped and returns; test_the_controller_stops_when_no_answer_can_be_obtained verifies status failed and the recorded message.
- FR-4: A readable answer still yields the same operation; the successful path is unchanged.: pass — The valid-decision break and the context_page paging remain; existing successful-path tests (test_a_decision_is_parsed, release-train controller tests) are kept.
- FR-5: The repository's own test suite always completes; no controller/daemon test waits without end on the model service.: pass — The unbounded re-ask loop was the hang source and is removed; QA reports the repository test gate completes and passes (exit 0).
- FR-6 / AC-6: Daemon and controller tests cover both answered and unanswered cases and assert the ending rather than a repeated request.: pass — Added test_an_unanswered_decision_ends_without_asking_again and test_the_controller_stops_when_no_answer_can_be_obtained; replaced retry tests assert ControllerError with a single request. Replacements are present in the attributed change; no test removed.
- FR-7 / AC-7: The isolated real-terminal environment supplies the graphics client library its terminal driver needs, alongside the display and terminal window.: pass — environment/Dockerfile installs xvfb, xterm, libx11-6 and libxtst6; terminal_driver loads the machine's X11 library via ctypes; the environment test gate passes per QA.
- FR-8 / AC-8: The real-terminal run drives the installed client in a real terminal and reports its named outcomes including typing, selection+copy and scrolling.: pass — The driver refuses to proceed without the library/display/emulator; select_and_copy and scrolling self-provision output through the real client so each outcome is exercised; QA reports the environment e2e passes (exit 0).
- FR-9 / AC-9: A missing needed capability fails the run and names what is missing; no outcome is skipped or substituted.: pass — Terminal.__init__ raises GateError naming the missing program (Xvfb/xterm) and reports a missing X11 library before starting a display; the run uses real terminal events, not simulated input.
- Constraint: Previously delivered checks are not removed, skipped or weakened to finish the suite.: pass — Retry tests were replaced by stricter failing-decision tests; no assertion loosened; test-removal list is empty and replacements exist.
- Constraint: No check that reads documentation text is added.: pass — The added environment check reads environment/Dockerfile (a build definition, not documentation text); no test reads the changed .md files.
- Constraint: The change stays within this product's own behaviour and verification capability; interface, operations, layout and non-goals are not altered.: pass — Changes are confined to controller, daemon, the environment build, the terminal driver/e2e and their tests; the client interface, operation set, screen layout and release process are untouched.

## Blocking

- none

## Test Removals

- none

- tests/test_controller.py::test_an_unknown_operation_is_retried: replaced -> test_an_unknown_operation_ends_the_decision (same scenario, asserts the decision ends with the reported failure after one request)
- tests/test_controller.py::test_an_empty_decision_is_retried: replaced -> test_an_empty_decision_ends_the_decision
- tests/test_controller.py::test_invalid_decisions_do_not_hit_a_retry_cap: replaced -> test_invalid_decisions_do_not_repeat_the_request
- tests/test_controller.py::test_a_non_json_answer_is_asked_again: replaced -> test_a_non_json_answer_ends_the_decision
- tests/test_controller.py::test_xml_markup_is_asked_again: replaced -> test_xml_markup_ends_the_decision
- tests/test_controller.py::test_an_unknown_operation_is_asked_again: replaced -> test_an_unknown_operation_is_not_asked_again
- tests/test_controller.py::test_tool_markup_is_retried_with_a_json_correction: replaced -> test_tool_markup_ends_the_decision
- tests/test_controller.py::test_a_non_json_answer_is_asked_again_with_the_contract: replaced -> test_a_non_json_answer_is_never_asked_again
- tests/test_release_train.py::test_a_malformed_controller_answer_is_asked_again: replaced -> test_a_malformed_controller_answer_ends_the_decision
