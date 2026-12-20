# Escalated changes

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Title: Client installer creates and uses its own isolated dependency environment

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `tests/test_harness_isolation.py` | Unrelated to this task's client installer and isolated dependency environment change: adds tests observing empty or not-yet-written question-state files in the release audit session harness, which no requirement of this task touches. Belongs to the task that owns the release audit session harness. |
| `tests/test_release_audit_session.py` | Unrelated to this task's client installer and isolated dependency environment change: alters question-state polling in the release audit session harness (treating unreadable or empty state files as retryable), which no requirement of this task needs. Belongs to the task that owns the release audit session harness. |

- Handed over to task `20261219230839_make-the-client-s-question-state-wait-de`.
