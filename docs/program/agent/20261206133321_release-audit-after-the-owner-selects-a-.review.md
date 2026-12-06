# Task Review: Release audit: After the owner selects a project, the client's resume command reports 'invalid

- Task: `20261206133321_release-audit-after-the-owner-selects-a-`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-06T15:24:44+00:00

## Summary

The change fixes the reported case in a straightforward way: the client stops attaching the selected project's key to `resume`, `pause`, `history` and `projects`, which the engine contract recorded in the same change declares as installation-level commands that take no project key and refuse one as a usage error, and both stand-in engines now model that refusal, so an invalid-request rejection for resume disappears while resume with no project keeps its old request shape. The screen work of the release is untouched, the delivery stand-in can select a project through the session's own `use` path and answer `tasks` per project, and resume refusal is modelled with a plain reason. However, the change is not internally consistent: the client's project-key table kept `accept`, `rework` and `retry`, and the same change documents and models (in both stand-ins) that only `say`, `status`, `tasks`, `task`, `plan` and `session` take the project key. Those three operations therefore still carry an option the recorded contract says the engine refuses, so the very usage-error refusal this task exists to remove stays reachable for them, and the new documentation statement that the client 'sends a project key only to the commands that take one' is false for them. The spec's own risk list names exactly this failure mode (a narrow fix that leaves other project-scoped operations malformed).

## Requirements

- Resume asked for after a project has been selected is accepted, the session continues for that project, and an invalid-request rejection is never reported.: pass — `resume` is no longer in the shared project-key table, so no `--project` is sent and the standalone usage-error refusal cannot fire; the delivery stand-in answers a successful resume.
- Resume, like the client's other project-scoped operations, acts on the project the owner selected rather than on another project or on no project.: pass — The engine's active project is set by `use`, so resume without a key acts on the selected project; the stand-in selects `acme` through the session's own `use` and scopes `tasks` to it.
- After a successful resume with a project selected, everything the client shows as resumed state belongs to that project; tasks of another project never appear as resumed state.: pass — Per-project task answers are modelled (`TASKS_OF`) so a foreign project's tasks would be observable; nothing in the diff introduces another project's state on the resume path.
- When resume cannot be honoured the client states a plain reason, keeps the interactive session usable and leaves the terminal in a normal state.: pass — The delivery stand-in can refuse resume with a plain-worded error (`DELIVERY_REFUSE_RESUME`), giving the case a proof path; wording is not prescribed by the spec.
- Resume in a session with no project selected keeps behaving as it does today.: pass — With no project selected the client never sent a project key before either, so the request shape and the engine's answer are unchanged.
- The real-terminal verification of the client runs its command step inside a session in which the owner has selected a project through the client's own interactive interface, against the real engine.: pass — The delivery stand-in supports the session's own `use` typing path and per-project task answers, which is what a project-selected command step needs; the attributed session test file is present.
- The real-terminal verification fails when resume inside a project session is rejected as an invalid request or the session cannot be resumed.: pass — Both stand-ins now refuse a project key on a command that does not declare it, so a regression to the old request shape fails the run instead of passing silently.
- The interactive screen and terminal behaviour delivered in this release are unchanged (logo with both versions, two-row work-state section, region colours, bordered input window, immediate echo, no reprinted status, selection stays selected).: pass — The diff touches no rendering or terminal-handling code; only the project-key table, documentation and tests change.
- The change is internally consistent: the documented engine contract, the client's project-key table and the stand-in engines state the same project-key surface, so no client operation is still refused as malformed.: fail — `forgel_code/commands.py` still lists `accept`, `rework` and `retry` as taking the project key, while `docs/engine-contract.md` in the same commit states the engine accepts it only for `say`, `status`, `tasks`, `task`, `plan` and `session`, and both `tests/stub_engine.py` and `tests/delivery_engine.py` refuse it for those three as a usage error.
- Documentation states the behaviour accurately: the client sends a project key only to the commands that take one.: fail — README and the contract chapter claim the client sends no project key where the engine declares none, but the client still sends it for `accept`, `rework` and `retry`, which the same documents and both stand-ins say declare no such option.

## Blocking

- The client's shared project-key table (`forgel_code/commands.py`, also used by `forgel_code/cli.py`) still attaches `--project` to `accept`, `rework` and `retry`, while the engine contract recorded in this same change limits the option to `say`, `status`, `tasks`, `task`, `plan` and `session` and both stand-in engines (`tests/stub_engine.py`, `tests/delivery_engine.py`) refuse it as a usage error for the other commands. Those operations keep producing the usage-error refusal this task exists to eliminate, and the new documentation statement that the client sends a project key only to commands that take one is false.

## Test Removals

- none


