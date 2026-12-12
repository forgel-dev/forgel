# Escalated changes

- Task: `20261212203809_make-the-installed-client-s-bounded-stop`
- Title: Make the installed client's bounded stop reliable

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `tests/test_release_audit_session.py` | Unrelated to the installed client's bounded stop; it changes question-state waiting in the release-audit session test and belongs to the client question-surface work. |
| `tests/test_slash.py` | Unrelated to the installed client's bounded stop; it changes slash-command tests and belongs to a separate command-entry task. |
