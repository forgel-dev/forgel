# Escalated changes

- Task: `20261212203809_make-the-installed-client-s-bounded-stop`
- Title: Make the installed client's bounded stop reliable

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `tests/test_release_audit_session.py` | Changes how the release-audit session test waits for the engine's question state, which belongs to the client question-surface work — an explicit non-goal of this bounded-stop task — so it stays uncommitted for its owning task. |
| `tests/test_slash.py` | Changes slash-command session tests and adds session teardown to that harness, which belongs to the separate command-entry work — an explicit non-goal of this bounded-stop task — so it stays uncommitted for its owning task. |
