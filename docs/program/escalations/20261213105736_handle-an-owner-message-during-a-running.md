# Escalated changes

- Task: `20261213105736_handle-an-owner-message-during-a-running`
- Title: Handle an owner message during a running release without interrupting the iteration

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `tests/e2e/run_release_session_e2e.py` | This change adds an unrelated third task to the release-session plan fixture; the task specification declares no end-to-end scope and the change is not needed to implement or test mid-cycle owner-message handling. |
