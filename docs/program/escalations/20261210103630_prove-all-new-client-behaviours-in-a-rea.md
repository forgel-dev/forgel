# Escalated changes

- Task: `20261210103630_prove-all-new-client-behaviours-in-a-rea`
- Title: Prove all new client behaviours in a real terminal session

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `src/forgel/controller.py` | Uncommitted work on the controlling agent's prompt context (listing the stopped release tasks before the long task list) is controller/release-train recovery work unrelated to proving the client behaviours in a real terminal session; the specification's non-goals exclude changing release auditing and the controller's own note says it must stay out of this task's commit. |
| `src/forgel/release_train.py` | Uncommitted release-train change (naming the stopped task ids in the release decision context and carrying a historical failure only for stopped tasks) alters how a release is driven, which this task's non-goals exclude; it is unrelated to the real-terminal verification and belongs to its own task. |
| `tests/test_controller.py` | Unit test for the uncommitted controller prompt-context change above; it proves unrelated release-recovery behaviour, not the real-terminal client verification, so it stays with that escalated work. |
| `tests/test_release_train.py` | Unit test for the uncommitted release-train context change above; it covers release-recovery behaviour outside this task's real-terminal verification scope and must be planned as part of that unrelated work. |
