# Escalated changes

- Task: `20261210103630_prove-all-new-client-behaviours-in-a-rea`
- Title: Prove all new client behaviours in a real terminal session

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `docs/engine-behaviour.md` | Documents engine session question reporting, which belongs to the engine-side structured question mechanism and is outside this real-terminal verification task. |
| `src/forgel/client_cli.py` | Implements session question reporting in the engine client surface, which is an engine-side structured question mechanism change outside this verification task. |
| `tests/test_client.py` | Tests engine session question reporting, which belongs to the engine-side structured question mechanism rather than this real-terminal verification task. |

- Handed over to task `20261211134716_report-pending-agent-questions-in-the-en`.
