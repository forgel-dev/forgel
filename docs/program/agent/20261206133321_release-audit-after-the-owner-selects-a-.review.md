# Task Review: Release audit: After the owner selects a project, the client's resume command reports 'invalid

- Task: `20261206133321_release-audit-after-the-owner-selects-a-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-06T19:03:07+00:00

## Summary

The attributed change fixes the reported defect at its root: the client's project-scope table was reduced to the engine commands that actually declare `--project` (say, status, tasks, task, plan, session), so `resume`, `pause`, `history`, `projects` and `use` no longer receive a project key that the engine refuses as a usage error. Because the client intent is now scoped by the engine command it becomes (accept/rework/retry → `task`), the project-scoped actions stay scoped while resume stops being rejected. The single shared table is imported by both cli.py and the interactive session, removing the earlier duplication that let the two surfaces diverge. The engine contract and README record the new surface accurately, the CHANGELOG states the behavior, and the client's real-terminal proof (tests/test_release_audit_session.py driven on a real pty against the documented stand-in engine) now selects a project through the session's own interface, resumes inside it, checks that resumed state is that project's, checks no invalid-request rejection appears, and exercises an engine-refused resume that must be stated while the session stays usable and the terminal is restored. Stub engines were tightened to reject `--project` on installation commands, mirroring the contract, so the proof fails if the old wrong scoping returns. Documentation is text verified by reading and contains no volatile details. No unrelated, temporary or generated files are committed. QA's environment and repository test gates pass, and the one test removal is a genuine replacement present in the attributed test_cli.py.

## Requirements

- Resume asked for after a project has been selected is accepted, the session continues, and no invalid-request rejection is reported.: pass — resume is no longer in PROJECT_SCOPED, so the client sends no `--project` that the engine refuses; commands.build returns ['resume'] and cli.engine_arguments does the same.
- Resume and the client's other project-scoped operations act on the project the owner selected rather than another or none.: pass — The client scopes by the engine command a request becomes; `use` sets the engine-side active project and the client session, so resume/state reads act on the selected project.
- After a successful resume with a project selected, all resumed state belongs to that project; no foreign project's tasks appear.: pass — State reads (tasks/status) keep the selected key via _scoped; the pty proof asserts the resumed tasks are the selected project's ('acme') and not the no-project tasks.
- When resume cannot be honoured the client states the reason, keeps the interactive session usable, and leaves the terminal in a normal state.: pass — SESSION_STUB_REJECT_RESUME / DELIVERY_REFUSE_RESUME exercise an engine refusal; the interactive test drives the refusal through the real session and the pty proof checks the terminal is restored.
- Resume with no project selected keeps its current behaviour.: pass — With no project the scoping helper returns the same argv as before; no-project resume path is unchanged.
- The real-terminal verification runs its command step inside a session where a project was selected through the client's own interactive interface, against the real client in a real terminal.: pass — tests/test_release_audit_session.py drives the installed client on a real pty, selects 'acme' through the session interface, and resumes inside that session.
- The real-terminal verification fails when resume inside a project session is rejected as invalid or the session cannot be resumed.: pass — Delivery/stub engines now refuse `--project` on installation commands (usage error, exit 2, no answer), so the pre-fix client would fail the resume step and be caught.
- Interactive screen and terminal behaviour delivered in this release are unchanged.: pass — No rendering, screen or terminal code was modified; only the command-scope table, docs and tests changed.
- Deleted test is a justified replacement present in the attributed change.: pass — test_the_scope_table_names_exactly_the_engine_commands_that_take_one is replaced by test_the_scope_table_names_no_command_that_takes_no_project in the attributed test_cli.py; QA repository and environment gates pass.

## Blocking

- none

## Test Removals

- line:def test_the_scope_table_names_exactly_the_engine_commands_that_take_one(

- tests/test_cli.py::ProjectPropagationTest::test_the_scope_table_names_exactly_the_engine_commands_that_take_one: replaced -> tests/test_cli.py::ProjectPropagationTest::test_the_scope_table_names_no_command_that_takes_no_project
