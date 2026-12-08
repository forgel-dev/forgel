# Task Review: Prove all four behaviours in a real terminal session

- Task: `20261207111152_prove-all-four-behaviours-in-a-real-term`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-08T15:09:31+00:00

## Summary

The repository already carries the real-terminal run with the named outcomes the specification asks for, and the deterministic gates (unit suite plus the declared environment e2e, including the terminal run) passed under QA, so the automatic-project, live-progress and long-line proof exists and is exercised on the real terminal against the real engine. The attributed change, however, does not strengthen that proof and instead loosens it: the multi-line input step now composes the message up to two times and only reports the last attempt, with a docstring stating that "a key that lands while it draws may be lost", and it compares what the input window holds only after stripping every whitespace character. Losing a keystroke while the session redraws is the client's own terminal handling dropping input — the defect family the release must keep failing on — so a client that intermittently drops or delays typed characters can now pass a step the previous version failed, weakening a previously passing assertion without an allowed justification. The documentation edits are consistent and the escalated unrelated files were correctly left uncommitted; there is no secret, debug or unrelated file in the commit.

## Requirements

- AC-1: Starting the real client inside a repository attached to a project shows that project as the active project with no manual action; judged through the real-terminal run by the repository test gate.: pass — The run reports the named `folder_project` step for exactly this observation, it is part of the declared terminal scenario, and the environment e2e gate passed.
- AC-2: Starting the real client where no attached repository exists shows the engine's current project as the active project; judged through the real-terminal run by the repository test gate.: pass — The named `engine_project` step covers the inherited-project case in the run's step list, and the environment e2e gate passed.
- AC-3: Where neither rule yields a project, the screen plainly states that no project is active and shows no task of another project; judged through the real-terminal run together with review of the rendered screen.: pass — The named `no_project` step exercises the empty case and the `other_project` step covers the project scoping; the run judges the rendered screen rather than client internals, and the change keeps the step list and its documentation consistent.
- AC-4: Sending a task through the real client makes progress of that work visible and keeps it updating until the work ends, and the client then settles into its normal state; judged through the real-terminal run by the repository test gate.: pass — The `live_progress` step is present and declared in the terminal scenario, and the environment e2e gate passed; the modified `multi_line` step still awaits the real answer on the screen and does not bypass the client.
- AC-5: The visible progress names the current task and, during a release, the current release stage, and the screen does not reprint itself on scroll, selection or idle while progress updates; judged through the real-terminal run by the repository test gate, whose existing outcome on repeated status output remains in force.: pass — The `work_state`, `work_movement`, `scrolling` and `idle` steps remain in the run and none of them is touched or relaxed by this change; the environment e2e gate passed.
- AC-6: In a long message that wraps over several rows, Down reaches the end of the text and Up reaches the beginning, and every row of the message can be reached and edited; judged through the real-terminal run by the repository test gate.: pass — The `long_line` step is present and declared, the run's README describes navigation judged from what the input window draws, and the environment e2e gate passed.
- AC-7: Multiline editing and input history still behave as before in the same real-terminal run, and no previously passing behaviour is dropped or weakened; judged through the real-terminal run together with review of the outcomes it reports.: fail — The `multi_line` step was weakened: `_compose_lines` rewrites the whole message up to two attempts when the input window does not hold it, reporting only the last attempt, and its docstring records that the session may lose a key that lands while it draws; the drawn text is also compared with `"".join(text.split())`, so lost whitespace is invisible to that check. A previously passing single-pass assertion that every typed character arrives now tolerates a dropped keystroke.
- AC-8: The real-terminal run names which of the four behaviours regressed instead of failing anonymously, and it still fails on repeated status output, a vanishing selection and a delayed keystroke using the real client's own terminal handling; judged by review of the outcomes it reports and of a deliberate regression exercised while reviewing it.: fail — The named outcomes are reported per behaviour, but the input-handling guard is no longer strict: the `multi_line` step retries a composition whose characters the real client lost instead of turning red, so a client that intermittently drops or delays typed input can still pass. The whitespace-insensitive read-back compounds the loosening in the same assertion.

## Blocking

- tests/e2e/run_client_terminal_e2e.py: the multi-line input step now composes the message up to two attempts and reports only the last one, with a docstring stating a keystroke may be lost while the session redraws, and compares the drawn text only after stripping all whitespace. A lost or delayed keystroke in the real client therefore no longer turns the step red, weakening a previously passing assertion against the input-handling defect family the run must keep failing on (AC-7, AC-8, FR-12) without an allowed justification.

## Test Removals

- none


