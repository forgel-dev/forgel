# Task Review: Release audit: the program e2e command 'env PYTHONPATH=src python tests/e2e/run_client_terminal

- Task: `20261209161049_release-audit-the-program-e2e-command-en`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-09T17:19:50+00:00

## Summary

The attributed change adds three focused unit tests to tests/test_project_resolution.py and a clean local helper (_task_in, _second_project) with no production-code change, no test removals, no secrets, and no unrelated files. The engine-side behavior the requirements describe already exists in the repository (src/forgel/project_resolution.py reports the engine's own project from a running/review task or a running/ready/finalizing release, re-reads on each call so movement is honest, and returns None when nothing is worked on; src/forgel/client_cli.py exposes the distinct active vs session answers), and the new tests exercise AC-1 (engine work reported over an explicit owner choice, with a distinct source kind), AC-5 (moving work moves the answer and drops the previous project id), and AC-6 (a request naming another project does not move the active answer). AC-2 and AC-4 remain covered by the existing release-running and no-active-work tests, AC-3 by the session-kind assertions, and AC-7/AC-8 by the real-terminal program check, whose QA run over environment.yaml passed. The diff is internally consistent and coherent with the audit requirement.

## Requirements

- FR-1/AC-1: With a task of a project running, the engine reports that project as the one it works on, with the source stated as its own current work rather than a folder or the owner's choice.: pass — test_the_active_answer_states_the_engine_own_work_as_its_source sets a running task, has the owner explicitly choose another project, and asserts the active answer reports the running project and a kind distinct from the session answer.
- FR-3/AC-2: A running release alone, with no running task, makes its project the one the engine works on.: pass — ACTIVE_RELEASE_STATES includes running/ready/finalizing and the existing test_a_running_release_names_its_project_without_a_running_task covers it.
- FR-2/AC-3: An explicitly chosen project is reported as the explicit choice and never as inherited from the engine.: pass — The session answer carries kind 'session' and the active answer a distinct kind; the new test asserts the chosen project is reported as its session kind while the active answer stays the engine project.
- FR-4/AC-4: With nothing worked on, the answer plainly states no project is current and names none.: pass — active_project returns None and the existing test_no_active_work_is_a_successful_plain_answer asserts a null project and the plain 'No project is active.' text.
- FR-5/AC-5: When work moves to another project, the answer names the new project and no longer presents the previous one.: pass — test_work_moving_to_another_project_moves_the_answer finishes the first project's task, starts one in the second, and asserts the answer moves and the previous project id is not in the text.
- FR-6/AC-6: A request naming another project is still served for that project and does not move the engine's own current project.: pass — test_a_request_naming_another_project_does_not_move_the_active_one serves a status request for the other project and asserts the active answer stays on the running project.
- FR-7/AC-7: In a real interactive terminal, a session started where no attached repository exists shows the engine's project as active and states it was inherited from the engine.: pass — Judged by the engine_project step of the real-terminal program check; QA ran environment.yaml (which declares run_client_terminal_e2e.py with that step) and reported pass, which is authoritative.
- AC-8: In the same terminal session set, a session where neither folder nor engine yields a project states plainly that no project is active.: pass — Judged by the no_project step of the real-terminal program check; the environment-gate QA run passed.
- Change set: one coherent change, every needed file present, no unrelated/temporary/debug/generated files, no secrets, no weakened or deleted tests.: pass — The diff only extends tests/test_project_resolution.py with three tests and a local helper refactor; no test removals, no secrets, and the process/QA artifacts in the worktree are not part of the committed diff.

## Blocking

- none

## Test Removals

- none


