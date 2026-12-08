# Escalated changes

- Task: `20261207111152_prove-all-four-behaviours-in-a-real-term`
- Title: Prove all four behaviours in a real terminal session

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `docs/engine-behaviour.md` | Rewrites engine pause semantics (a pause holds only its own task) — unrelated to proving the client's four terminal behaviours in a real session; the planner decides the task that owns it. |
| `tests/test_daemon.py` | Updates a unit test to the unrelated pause-holds-only-its-own-task engine semantics; not part of this task's real-terminal proof. |
| `tests/test_tasks.py` | Updates a unit test to the unrelated pause-holds-only-its-own-task engine semantics; not part of this task's real-terminal proof. |
