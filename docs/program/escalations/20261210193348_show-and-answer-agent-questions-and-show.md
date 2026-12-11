# Escalated changes

- Task: `20261210193348_show-and-answer-agent-questions-and-show`
- Title: Show and answer agent questions, and show every daemon message when no project is set

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `CHANGELOG.md` | The uncommitted entry documents a separate fix — a session ending at once when the owner leaves while an engine command still runs — which is outside this task's agent-question and unfiltered no-project requirements; it is unrelated new work for the planner, not part of this change set. |
| `README.md` | The uncommitted paragraph changes the documented leaving behaviour (the session stops without waiting for running engine work), a feature outside this task's questions and project-mode scope. |
| `forgel_code/interactive.py` | The uncommitted change adds a bounded leaving grace, clears the running mark when a request ends inside itself and reworks the session's leaving path; it serves the separate leaving-while-the-engine-works behaviour, not question display, answer routing or the two project modes. |
| `tests/delivery_engine.py` | The uncommitted stand-in support (a command that does not answer until a file appears) exists only for the leaving-session scenario; the question and project-mode verification does not use it. |
| `tests/test_idle_session.py` | The uncommitted stub stall/refuse support and LeavingSessionTest exercise leaving a session while engine work runs, which is unrelated to this task's question and project-mode requirements. |
| `tests/test_release_audit_session.py` | The uncommitted real-terminal scenario for leaving while an engine command runs, together with a robustness adjustment to the refused-resume wait, belongs to the separate leaving behaviour rather than to this task's question and project-mode proof. |
