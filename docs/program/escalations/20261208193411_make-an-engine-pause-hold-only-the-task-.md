# Escalated changes

- Task: `20261208193411_make-an-engine-pause-hold-only-the-task-`
- Title: Make an engine pause hold only the task it pauses

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `README.md` | Installer fresh-login-shell documentation belonging to the paused installer task; it states nothing about pause semantics and is unrelated to this change. |
| `docs/install.md` | Installer session wait/drain documentation belonging to the paused installer task; unrelated to making a pause hold only its own task. |
| `install.sh` | Installer session wait/drain implementation belonging to the paused installer task; it changes no pause behaviour and must not be attributed to this task. |
| `tests/test_install.py` | Installer session tests belonging to the paused installer task; they exercise installer sessions, not engine pause semantics. |
