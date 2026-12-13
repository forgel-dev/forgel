# Escalated changes

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Title: Size a new product request by volume before planning

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `src/forgel/task_review.py` | Alters how the independent review assembles a task's net change when other commits land between the task's own commits. That changes the review stage's evidence, which this task's non-goals explicitly exclude, and has no bearing on sizing a new product request by volume; it is unrelated work for the planner to schedule on its own. |
| `tests/test_task_review.py` | The added test covers only the unrelated review-diff change, so it belongs with that change and is escalated together with it; it proves no sizing requirement of this task. |
