# Escalated changes

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Title: Client installer creates and uses its own isolated dependency environment

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `tests/test_harness_isolation.py` | Unrelated to this task's installer and dependency-environment change: adds tests observing question-state files in the release audit session harness, which this task's requirements do not touch. Leave uncommitted for the planner to route to the task that owns the release audit session harness. |
| `tests/test_release_audit_session.py` | Unrelated to this task's installer and dependency-environment change: alters question-state polling in the release audit session harness. Not needed by any requirement of this task, so it stays uncommitted for the planner to route to the owning task. |
