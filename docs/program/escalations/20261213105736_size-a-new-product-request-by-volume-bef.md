# Escalated changes

- Task: `20261213105736_size-a-new-product-request-by-volume-bef`
- Title: Size a new product request by volume before planning

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `src/forgel/task_review.py` | Unrelated review-stage change to how a task's net change is assembled when other commits land between its own; the specification excludes changes to the recorded review stage, and this file is not part of the volume-sizing change set. It belongs to separate work for the planner. |
| `tests/test_task_review.py` | The added test covers only the unrelated review-diff change in src/forgel/task_review.py, proves no volume-sizing requirement of this task, and must stay with that separate work for the planner. |

- Handed over to task `20261213181012_attribute-a-task-s-reviewed-change-to-it`.
