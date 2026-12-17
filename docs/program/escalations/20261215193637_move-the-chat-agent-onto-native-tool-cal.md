# Escalated changes

- Task: `20261215193637_move-the-chat-agent-onto-native-tool-cal`
- Title: Move the chat agent onto native tool calling

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `src/forgel/daemon.py` | The daemon SIGINT/SIGTERM signal-handling change is unrelated to the chat agent's native tool-calling requirements (FR-1..FR-14); it addresses a pre-existing daemon lifecycle defect exposed by an environment e2e run. Per D-097/D-105/D-114 it must not be attributed to this task and belongs in escalation so the planner can schedule or route it as separate work. |
| `tests/test_daemon_lock.py` | The new test covers the unrelated daemon SIGINT behaviour and must travel with the daemon work in escalation, not enter this task's change set. |

- Handed over to task `20261217171237_stop-the-daemon-reliably-on-an-operator-`.
