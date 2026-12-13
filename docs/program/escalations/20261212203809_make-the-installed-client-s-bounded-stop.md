# Escalated changes

- Task: `20261212203809_make-the-installed-client-s-bounded-stop`
- Title: Make the installed client's bounded stop reliable

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `tests/test_release_audit_session.py` | This change alters how the release-audit session test waits for the engine's question state. That is question-surface behavior, an explicit non-goal of this bounded-stop task, and the file is not in the developer's reported change set. It belongs to the separate question-surface work, so it stays uncommitted for that owning task. |
| `tests/test_slash.py` | This change adds session teardown to the slash-command session harness. That is command-entry work, an explicit non-goal of this bounded-stop task, and the file is not in the developer's reported change set. It belongs to the separate command-entry task, so it stays uncommitted for that owning task. |

- Handed over to task `20261213000211_land-the-escalated-test-harness-edits-fr`.
