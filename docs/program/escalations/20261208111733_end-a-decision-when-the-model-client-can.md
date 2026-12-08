# Escalated changes

- Task: `20261208111733_end-a-decision-when-the-model-client-can`
- Title: End a decision when the model client cannot answer

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `docs/engine-behaviour.md` | Documents a change in pause semantics (a pause holds only its own task instead of its project queue), which is unrelated to ending a decision when the model client cannot answer; the planner should decide its own task. |
| `tests/test_daemon.py` | Rewrites the paused-task queue test to a different pause semantics unrelated to this task's model-client termination work; it changes existing behaviour and checks outside this task's scope, so the planner must decide it. |
| `tests/test_tasks.py` | Rewrites the paused-task eligibility test to a different pause semantics unrelated to this task; the change alters existing behaviour and assertions outside the scope of ending an unanswerable decision. |
