# Escalated changes

- Task: `20261211103307_report-pending-agent-questions-to-an-idl`
- Title: Report pending agent questions to an idle session and hand the owner's recorded answer to the asking agent

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `CHANGELOG.md` | Changes describe client project-mode and terminal behaviour from other release tasks; the release train owns the changelog. |
| `environment.yaml` | The e2e scenario list changes belong to the client terminal, project-scope, paste and resize tasks of the release, not to this engine question task, which has no end-to-end scope. |
| `tests/e2e/README.md` | Describes client terminal scenarios from other release tasks, not the engine question mechanism. |
| `tests/e2e/run_client_terminal_e2e.py` | Client terminal e2e scenario changes (project modes, paste, resize, question rendering) belong to other tasks; this task specifies no end-to-end scope. |
| `tests/e2e/terminal_driver.py` | Terminal driver changes support the unrelated client e2e scenarios. |
| `tests/test_client_terminal_behaviours.py` | Client terminal behaviour tests are unrelated to reporting pending agent questions and handing answers to the asking agent. |
