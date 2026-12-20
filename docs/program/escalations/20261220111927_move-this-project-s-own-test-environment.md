# Escalated changes

- Task: `20261220111927_move-this-project-s-own-test-environment`
- Title: Move this project's own test environment onto the wrapper adapter

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `tests/e2e/run_release_session_e2e.py` | Unrelated to the test-progress wrapper move: it changes the daemon command-surface e2e scenario's offline dependency installation, which belongs to another task. |
| `tests/test_project_test_environment.py` | Unrelated to the test-progress wrapper move: the uncommitted addition tests the offline dependency-installation change in the daemon command-surface scenario, so it belongs with that work. |
