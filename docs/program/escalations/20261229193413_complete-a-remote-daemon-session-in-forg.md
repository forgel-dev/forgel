# Escalated changes

- Task: `20261229193413_complete-a-remote-daemon-session-in-forg`
- Title: Complete a remote daemon session in Forgel Code and keep the client repository's checks green

These files stayed uncommitted because they are unrelated to the task. The planner decides: a separate task when the change is needed, or removal when it is unnecessary, partial or harmful.

| Path | Reason |
|---|---|
| `install.sh` | Unrelated to this task's requirements: replaces external grep lookups with a shell text scan in the installer so source validation works without a working grep on PATH. This is installer robustness work outside the remote-daemon session change set; the reviewed change set is already committed and the client repository's gate passed without it. |
| `tests/test_install.py` | Test for the unrelated installer change in install.sh (install without a working grep, foreign tree still refused). It does not cover the remote-daemon session behaviour this task delivers and belongs with the installer work for the planner to route. |

- Handed over to task `20261230054521_install-forgel-code-from-its-source-snap`.
