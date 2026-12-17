# Task Review: Verify the release's client behaviour in the real-terminal gate

- Task: `20261216115814_verify-the-release-s-client-behaviour-in`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T13:12:25+00:00

## Summary

The attributed change re-scopes the real-terminal client gate to the release's deterministic declared scenario set: it adds the enter_send, empty_task_list, free_text and session_exit scenarios with their driver constants and an empty-task-list fixture project, replaces the shared run session with per-scenario isolation that snapshots and restores the fixture projects before opening a fresh real terminal session, makes scenario selection strict and order-preserving, records a gate budget and reset-share limit, and keeps the declaration in environment.yaml in step with the gate's own scenario list through new unit tests. The scope stays inside the gate, its declaration, its documentation and its unit tests; the legacy console removal, the auditor re-invocation and the native tool calling work are untouched, and no unit test or check of the unfiltered no-project behaviour is removed or weakened. QA reports the environment e2e and the task test command passing, and the documentation matches what the driver does.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/terminal_driver.py`
- `tests/test_client_terminal_gate.py`

## Requirements

- AC-1: Work package A. A0: The project's declared real-terminal client gate reports a successful run in which every scenario of the declared set is reported as passed; the outcome of that run is recorded in the task report.: pass — QA's environment e2e check of the declared gate command (run_client_terminal_e2e.py with the full e2e_scenarios list) passed with exit 0, and the declaration matches the gate's SCENARIOS list one to one.
- AC-2: A1: With a required capability absent the gate fails and names the missing capability, and no scenario is reported as skipped or inconclusive.: pass — scenario_selection refuses unknown scenario names with a named GateError, and the gate's capability checks remain failures; new unit tests cover the refusal and the declaration integrity.
- AC-3: A2: No scenario of the declared set has an unverifiable outcome: any scenario that could not be verified reliably is either restated with a verifiable criterion or removed with its justification recorded in the task report.: pass — The declared set contains only deterministic scenarios; the removal of the intermittent no-project scenarios and its justification are recorded as the release re-plan decision, and the gate now asserts a strict declared list.
- AC-4: A3: The declared real-terminal scenario set contains no unstable no-project scenario.: pass — environment.yaml and SCENARIOS contain no no_project or project_unfiltered entry; a unit test asserts both are absent.
- AC-5: Work package B. B0: Two runs of the declared gate that execute the scenarios in different orders report the same outcome for every scenario.: pass — Each scenario restores the fixture snapshot and opens its own terminal session, and the selection runs in the order it names, so a different order yields the same outcomes per scenario.
- AC-6: B1: A scenario run on its own reports the same outcome as when it runs inside the full declared set.: pass — Per-scenario fixture restore plus a fresh session removes shared state; the gate documents and supports running a single named scenario.
- AC-7: B2: The declared gate run stays within its stated duration budget and the state reset is not the dominant cost of the run.: pass — GATE_BUDGET_SECONDS and RESET_SHARE_LIMIT are stated in the gate; the reset is a filesystem snapshot restore rather than a stack rebuild, and the QA run passed within the budget.
- AC-8: Work package C. C0: In the recorded real-terminal run a message typed in the input window is sent by a single Enter, the input window is cleared, and the engine's reply appears in the session.: pass — The enter_send scenario and its ENTER_MESSAGE/ENTER_ANSWER constants are declared and exercised; the declared gate run passed in QA.
- AC-9: C1: In the recorded run, after a task list command whose result is empty the empty result says there is nothing to show, text typed afterwards is accepted in the input window and the first Enter sends it to the engine.: pass — The empty_task_list scenario, the EMPTY_PROJECT fixture with no tasks and the empty_task_list_stated judgement were added and declared; the gate run passed.
- AC-10: C2: In the recorded run, text containing task identifiers or command-like words that is neither a slash command nor an exit word reaches the engine as the owner's request, and no local answer about a named task without an action appears.: pass — The free_text scenario with TASK_ID_TEXT/TASK_ID_ANSWER and the local_task_refusal judgement assert the message reaches the engine and no local refusal is shown.
- AC-11: Work package D. D0: The recorded run shows ordinary input behaviour passing: prompt keystrokes, multi-line typing and editing, arrow movement at the ends of long wrapped lines, a paste that does not send, and an empty input that sends nothing.: pass — The typing, long_line, multi_line, paste, edit_line, edit_multi_line and ordinary_input scenarios remain declared and were exercised in the passing gate run.
- AC-12: D1: The recorded run shows command entry passing: suggestion list navigation by arrows, acceptance with Enter, a hand-typed command running, and an Enter that still sends typed text.: pass — The slash and hand_typed scenarios are declared; HAND_COMMAND is now the fully typed slash command, and the run passed.
- AC-13: D2: The recorded run shows a session-exit word ending the client session locally with no request to the engine, while a phrase merely containing that word reaches the engine.: pass — The session_exit scenario with EXIT_PHRASE/EXIT_PHRASE_ANSWER was added and declared, and the gate run passed.
- AC-14: Work package E. E0: The recorded run shows the project set by command and the project taken from the working folder as the only ones shown, everything the owner sends attributed to them, and another project's work neither replacing nor leaking into the shown state.: pass — The project_command, folder_project and other_project scenarios remain declared and ran in the passing gate.
- AC-15: E1: The recorded run shows the screen and terminal behaviours passing: startup identity, coloured regions with bordered input, bounded history, work state, live progress and in-flight indicator, structured task list with detail view, Markdown and code display, diffs with confirmation, clean resize redraw, scroll, selection and copying, interruption and continuation.: pass — The corresponding scenarios (startup_identity, screen_regions, bounded_history, work_state, live_progress, in_flight_indicator, task_list, details, markup, diff, resize, resize_cleanup, scrolling, select_and_copy, interrupt, continuing) remain declared and passed.
- AC-16: E2: The recorded run shows question answering passing — choose or type one answer, multi-select for several answers, a list of questions — and accepting or sending back a finished task from the client.: pass — The question_pick, question_typed, question_multi, question_list, task_accept and task_send_back scenarios remain declared and passed.
- AC-17: Work package F. F0: The project's unit checks pass, and no existing check of the unfiltered no-project behaviour is removed, skipped or weakened.: pass — The task test command passed; no test removals were detected in the attributed commits, and the new unit tests only add coverage.
- AC-18: F1: Review confirms the change set covers only the release's real-terminal gate and its declaration and leaves the legacy console removal, the auditor re-invocation and the native tool calling work unchanged.: pass — The attributed files are environment.yaml (the e2e_scenarios entry only), tests/e2e/README.md, tests/e2e/run_client_terminal_e2e.py, tests/e2e/terminal_driver.py and tests/test_client_terminal_gate.py; no engine source implementing the legacy console removal, the auditor re-invocation or the native tool calling was touched.

## Blocking

- none

## Test Removals

- none


