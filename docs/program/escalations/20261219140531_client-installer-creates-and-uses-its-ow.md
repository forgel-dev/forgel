# Escalated changes

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Title: Client installer creates and uses its own isolated dependency environment

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `tests/test_harness_isolation.py` | Unrelated to this task's installer and dependency-environment change: it adds tests for observing question-state files in the release audit session harness. |
| `tests/test_release_audit_session.py` | Unrelated to this task's installer and dependency-environment change: it changes question-state polling for the release audit session tests. |
