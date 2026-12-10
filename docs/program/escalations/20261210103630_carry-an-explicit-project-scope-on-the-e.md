# Escalated changes

- Task: `20261210103630_carry-an-explicit-project-scope-on-the-e`
- Title: Carry an explicit project scope on the engine message stream

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `src/forgel/release_train.py` | Release-train finding/question handling is outside this task's message-stream scope; the spec forbids changing how releases are advanced. |
