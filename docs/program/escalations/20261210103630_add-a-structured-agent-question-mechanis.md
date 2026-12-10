# Escalated changes

- Task: `20261210103630_add-a-structured-agent-question-mechanis`
- Title: Add a structured agent question mechanism to the engine

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `src/forgel/release_train.py` | Unrelated to the structured question mechanism: it touches the release train and release auditing, which the task's non-goals exclude, and no release-train agent is granted the question capability by the specification. |
