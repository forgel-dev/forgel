# Requirement coverage 20261214184720470682_deliver-live-uninterrupted-visibility-of-release

- Updated by release audit round 2
- At: 2026-12-15T15:59:30+00:00

## Coverage

| Owner requirement | Tasks | Acceptance | Evidence |
|---|---|---|---|
| FR-1 / D-066: continuous live visibility of model and runtime actions at every stage, plus task status changes and release stage transitions, from request submission to release completion, without the owner asking | — | Client shows live model/runtime actions, tool calls, task status changes and release stage transitions while a release runs, without the owner asking | src/forgel/activity.py journal, src/forgel/progress.py and live.py followers, src/forgel/release_train.py stage reporting; tests/test_activity_stream.py; e2e scenario 'live_activity' in environment.yaml, run_client_terminal_e2e.py exited 0 |
| FR-2 / D-067: window resize leaves no stray frame fragments or duplicated input borders; input area redrawn cleanly at any size | — | Resizing mid-session, including while the input area is drawn, leaves no stray fragments or duplicated borders | forgel_code/screen.py redraw changes; e2e scenarios 'resize_live', 'resize', 'resize_cleanup' in run_client_terminal_e2e.py exited 0 |
| FR-3 / D-068: visible history on start is bounded and does not fill the terminal | — | Startup screen opens with a limited, readable history | tests/test_startup_history.py (631 lines added); e2e scenario 'bounded_history' in run_client_terminal_e2e.py exited 0 |
| FR-4 / D-069: task list shows a structured, colour-coded list of the current release's tasks with the active task marked | — | Task list renders the current release's tasks coloured by status with the active task marked | forgel_code/interactive.py task list view and messages; tests/test_task_list_view.py; e2e scenario 'task_list' exited 0 |
| FR-5 / D-069: detailed task information (name, status, requirements document) shown structured only for a selected task | — | Selecting one task opens its detail with name, status and requirements document; no task dumps the full document into the list | forgel_code/interactive.py task_document/structured detail view; tests/test_task_list_view.py; e2e scenario 'task_list' exited 0 |
| FR-6 / D-070: persistent, live-updating indicator of the current action while a request is in flight | — | A persistent indicator names the current action and updates live between sending a request and receiving the answer | forgel_code/screen.py and interactive.py indicator changes; e2e scenario 'in_flight_indicator' in run_client_terminal_e2e.py exited 0 |
| D-071: real-terminal end-to-end verification, no stub or simulated input as evidence | — | All new behaviours verified through the real terminal on the full stack | tests/e2e/run_client_terminal_e2e.py (+1527 lines) and tests/e2e/terminal_driver.py with the new scenarios; program e2e run exited 0 |
| No regression in existing client/engine behaviour and no leaked secrets or destructive migrations | — | Existing suites stay green; journal writes are fire-and-forget and never reach the work | python3 -m unittest discover -s tests: Ran 1638 tests, OK, exit 0; self-hosting, client, client-terminal and session e2e exited 0; src/forgel/activity.py writes are guarded and non-raising |
