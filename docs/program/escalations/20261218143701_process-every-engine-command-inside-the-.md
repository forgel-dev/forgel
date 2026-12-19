# Escalated changes

- Task: `20261218143701_process-every-engine-command-inside-the-`
- Title: Process every engine command inside the daemon main loop with the CLI forwarding it

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `src/forgel/cli.py` | Uncommitted daemon worker shutdown change (os._exit after the loop) is daemon lifecycle control, which this task explicitly treats as direct, unchanged lifecycle behavior. It is useful unrelated work for the daemon lifecycle task, not part of command forwarding. |
| `src/forgel/daemon.py` | Uncommitted hunks add process-detection retries, ps -ww argument handling, and stop-endpoint cleanup. These are daemon worker stop/lifecycle changes outside this task's forwarding scope; they should be handed to the daemon lifecycle task, while the committed forwarding changes stay in this task. |
| `tests/test_daemon_lifecycle.py` | Uncommitted tests cover the new stop-endpoint cleanup and slow-cleanup behavior of the daemon worker lifecycle work. They belong with the escalated lifecycle change, not this task's command-forwarding change set. |
