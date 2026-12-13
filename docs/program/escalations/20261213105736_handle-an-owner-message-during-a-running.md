# Escalated changes

- Task: `20261213105736_handle-an-owner-message-during-a-running`
- Title: Handle an owner message during a running release without interrupting the iteration

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `src/forgel/watchdog.py` | Unrelated to this task: it changes the process observer and the busy-process evidence used by the liveness judge so sampling never delays the watched call. This task is about keeping and taking up an owner message at the next working-cycle boundary; the watchdog sampling path is not part of it. Leave it for the planner. |
| `tests/test_progress.py` | Unrelated to this task: it re-scopes the progress/reader-independence test helpers so each run gets its own project because a project's conversation is one stream. That belongs to the conversation-continuation work in this release, not to keeping and taking up an owner message mid-cycle. Leave it for the planner. |
