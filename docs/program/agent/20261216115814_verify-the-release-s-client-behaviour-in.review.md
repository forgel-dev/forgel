# Task Review: Verify the release's client behaviour in the real-terminal gate

- Task: `20261216115814_verify-the-release-s-client-behaviour-in`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-17T12:57:57+00:00

## Summary

The change is coherent and well-scoped: environment.yaml declares the release's real-terminal scenarios (enter_send, empty_task_list, free_text, session_exit) in the same order as the gate's SCENARIOS tuple, the gate restores the fixture projects per scenario and opens its own session so the set runs in any order, the scenario selection keeps the order it names and refuses unknown names, a third fixture project with an empty task list supports the empty-task-list case, and new unit tests cover the declaration, selection, state reset, the fixture and the missing-capability failure. QA's unit suite and the declared environment e2e command pass, and no existing no-project check or delivered engine work is touched. One defect remains in a file this task edits: tests/e2e/README.md still describes the gate run as preparing "two temporary projects with their git fixtures", while prepare() now creates three (the added empty-task project). The changed document therefore states the run environment incorrectly and, by naming it at all, carries the local-environment detail the repository's documentation rules say such a document must not carry.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/terminal_driver.py`
- `tests/test_client_terminal_gate.py`

## Requirements

- AC-1 (A0): The project's declared real-terminal client gate reports a successful run in which every scenario of the declared set is reported as passed; the outcome of that run is recorded in the task report.: pass — The declared e2e command in environment.yaml now names the full 46-scenario set and the environment e2e check exited 0; the gate treats an unexercised step as a failure, so a green run means every declared scenario passed.
- AC-2 (A1): With a required capability absent the gate fails and names the missing capability, and no scenario is reported as skipped or inconclusive.: pass — Missing Xvfb/xterm/clipboard handling raises a named GateError and never records a skip; the unit test file asserts the named-failure behaviour, and an unknown or unrunnable scenario raises GateError.
- AC-3 (A2): No scenario of the declared set has an unverifiable outcome: any scenario that could not be verified reliably is either restated with a verifiable criterion or removed with its justification recorded in the task report.: pass — The declared set is exactly the deterministic set; the unstable no-project scenarios are absent from both environment.yaml and SCENARIOS, and the emptied task list is given a dedicated fixture project so its expectation is stable.
- AC-4 (A3): The declared real-terminal scenario set contains no unstable no-project scenario.: pass — environment.yaml lists neither no_project nor project_unfiltered, and a unit test asserts both are absent from the declaration.
- AC-5 (B0): Two runs of the declared gate that execute the scenarios in different orders report the same outcome for every scenario.: pass — The selection runs the scenarios in the order it names (duplicates collapsed), and each scenario restores the fixture projects from a snapshot and opens its own terminal session, so ordering carries no state.
- AC-6 (B1): A scenario run on its own reports the same outcome as when it runs inside the full declared set.: pass — Every scenario begins from the restored snapshot with a fresh session, and the README now states that a step opens through the session's own interface any output it would otherwise rely on.
- AC-7 (B2): The declared gate run stays within its stated duration budget and the state reset is not the dominant cost of the run.: pass — The reset is a cheap file-tree snapshot/restore of the fixture projects rather than a full stack rebuild, and the gate carries a stated budget together with a limit on the reset's share of the run.
- AC-8 (C0): In the recorded real-terminal run a message typed in the input window is sent by a single Enter, the input window is cleared, and the engine's reply appears in the session.: pass — The enter_send scenario is declared, implemented as a Steps method and asserted by the declaration test; the declared e2e run passed.
- AC-9 (C1): In the recorded run, after a task list command whose result is empty the empty result says there is nothing to show, text typed afterwards is accepted in the input window and the first Enter sends it to the engine.: pass — The empty_task_list scenario runs against the new EMPTY_PROJECT fixture holding no task and a repository of its own; empty_task_list_stated judges the "nothing to show" statement.
- AC-10 (C2): In the recorded run, text containing task identifiers or command-like words that is neither a slash command nor an exit word reaches the engine as the owner's request, and no local answer about a named task without an action appears.: pass — The free_text scenario is declared and implemented, and local_task_refusal rejects any screen carrying a local task-without-an-action answer.
- AC-11 (D0): The recorded run shows ordinary input behaviour passing: prompt keystrokes, multi-line typing and editing, arrow movement at the ends of long wrapped lines, a paste that does not send, and an empty input that sends nothing.: pass — long_line, typing, edit_line, edit_multi_line, multi_line, paste and ordinary_input remain declared and are exercised in their own restored sessions.
- AC-12 (D1): The recorded run shows command entry passing: suggestion list navigation by arrows, acceptance with Enter, a hand-typed command running, and an Enter that still sends typed text.: pass — slash and hand_typed remain declared; the hand-typed command now carries its own slash so it is typed through rather than accepted from the suggestion list.
- AC-13 (D2): The recorded run shows a session-exit word ending the client session locally with no request to the engine, while a phrase merely containing that word reaches the engine.: pass — The session_exit scenario and its EXIT_PHRASE/EXIT_PHRASE_ANSWER fixtures were added and declared in environment.yaml.
- AC-14 (E0): The recorded run shows the project set by command and the project taken from the working folder as the only ones shown, everything the owner sends attributed to them, and another project's work neither replacing nor leaking into the shown state.: pass — project_command, folder_project, no_inheritance and other_project remain declared and each now runs in its own restored session.
- AC-15 (E1): The recorded run shows the screen and terminal behaviours passing: startup identity, coloured regions with bordered input, bounded history, work state, live progress and in-flight indicator, structured task list with detail view, Markdown and code display, diffs with confirmation, clean resize redraw, scroll, selection and copying, interruption and continuation.: pass — startup_identity, screen_regions, bounded_history, work_state, work_movement, live_progress, live_activity, in_flight_indicator, task_list, details, markup, diff, resize, resize_live, resize_cleanup, scrolling, select_and_copy, interrupt and continuing all remain declared and exercised.
- AC-16 (E2): The recorded run shows question answering passing — choose or type one answer, multi-select for several answers, a list of questions — and accepting or sending back a finished task from the client.: pass — question_pick, question_typed, question_multi, question_list, task_accept and task_send_back remain declared and each runs in its own session of the installed client.
- AC-17 (F0): The project's unit checks pass, and no existing check of the unfiltered no-project behaviour is removed, skipped or weakened.: pass — The task test command passed and the attributed diff deletes no test; the new tests/test_client_terminal_gate.py only adds checks, including that no unstable no-project scenario stays declared.
- AC-18 (F1): Review confirms the change set covers only the release's real-terminal gate and its declaration and leaves the legacy console removal, the auditor re-invocation and the native tool calling work unchanged.: fail — Scope is correct — only environment.yaml, the gate driver and its documentation and tests change, and no engine, auditor or legacy-console code is touched — but the gate documentation the change set edits (tests/e2e/README.md) now states the run's environment incorrectly: it still says two temporary projects are prepared while prepare() creates three, so review cannot confirm the delivered gate description as accurate.

## Blocking

- tests/e2e/README.md still describes the gate run as preparing "a private home, two temporary projects with their git fixtures", but this change adds a third fixture project (the empty-task project) to prepare(); the edited document states the run environment incorrectly and carries a local-environment detail the repository documentation rules forbid — remove the detail or state it correctly.

## Test Removals

- none


