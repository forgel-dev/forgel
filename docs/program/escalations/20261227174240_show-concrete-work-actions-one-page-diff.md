# Escalated changes

- Task: `20261227174240_show-concrete-work-actions-one-page-diff`
- Title: Show concrete work actions, one-page diffs with a truncation marker and release history in the main area

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `forgel_code/markup.py` | Uncommitted change makes diff/code fences report whether they are still open, supporting streamed markdown rendering of an in-progress answer; this implements no requirement of this task (concrete work actions, one-page work diffs, release history) and belongs to other work. |
| `forgel_code/screen.py` | Uncommitted change adds arriving_lines/_unstable_rows for holding back unstable trailing rows of a still-streaming reply (fence border, table rows, paragraph); unrelated to this task's requirements for work actions, bounded work diffs and release history, so it belongs to other work. |
| `tests/test_work_history_and_diffs.py` | Uncommitted StreamedConstructTest exercises streamed code-block/table rendering added by the unrelated uncommitted screen/markup changes; it is not part of this task's change set. |
