# Escalated changes

- Task: `20261223163325_stop-cutting-command-output-by-character`
- Title: Stop cutting command output by character limit and keep full output of a failed command

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `src/forgel/watchdog.py` | Unrelated timing change to the liveness judge's check scheduling; it does not implement the command-output requirements and should be routed by the planner as separate work. |
| `tests/test_watchdog.py` | Test synchronization change paired with the unrelated watchdog scheduling change, not part of this task's command-output change set. |
