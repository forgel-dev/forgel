# Escalated changes

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Title: Size a new product request by volume before planning

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `src/forgel/task_review.py` | Unrelated review-stage change to how a task's net change is assembled when other commits land between its own; review-stage behavior is excluded by this task's non-goals and has no bearing on volume sizing. |
| `tests/test_task_review.py` | The added test covers only the unrelated review-diff change, so it belongs with that work for the planner and proves no sizing requirement of this task. |
