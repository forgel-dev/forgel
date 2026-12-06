# Agent Run: Release audit: After the owner selects a project, the client's resume command reports 'invalid

- Task: `20261206133321_release-audit-after-the-owner-selects-a-`
- Status: `done`
- Repository: `code`
- Steps: 86
- Finished: 2026-12-06T18:45:42+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The name flagged by the review was introduced and folded back within this task's own commits, so the pre-existing test it replaced keeps its original name and gains the exact-set assertion; no pre-existing test is removed relative to the task base (dc5d825).
- No file edit was needed in this attempt: the tree is clean and the gate passes, so making further changes would be unrelated polish.

## Test Removals

- tests/test_cli.py::ProjectPropagationTest::test_the_scope_table_names_exactly_the_engine_commands_that_take_one: replaced -> tests/test_cli.py::ProjectPropagationTest::test_the_scope_table_names_no_command_that_takes_no_project

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 86
- Estimated input tokens (all calls): 3035927
- Provider input/output tokens: 3621141 / 42987
- Provider cache hit/miss tokens: 3470976 / 150165
- Estimated prompt at the end: 34192 tokens
- State: not needed

## Specification (`docs/program/specs/20261206133321_release-audit-after-the-owner-selects-a-.md`)

# Task Spec: Release audit: After the owner selects a project, the client's resume command reports 'invalid

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: After the owner selects a project, the client's resume command reports 'invalid |
| Project | — |
| Task | `20261206133321_release-audit-after-the-owner-selects-a-` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-06T13:34:21+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The owner selected a project in Forgel Code and then asked to resume the working session; the client reported that the request had invalid arguments and the session could not be resumed. Because resume fails as soon as a project is selected, the real-terminal verification of the client never exercised resume inside a project session — its command step only ever ran in a session with no project selected — so the defect stayed invisible to the gate meant to prove the interactive client works.

**Outcome:** In a real terminal, after the owner selects a project, resuming the session is accepted and the conversation continues for that project, with no invalid-arguments rejection. The real-terminal verification of the client now drives the command step inside a session where a project has been selected through the interactive interface, and it fails when resume is rejected or the session cannot be resumed. Everything already delivered in this release stays true: the first screen shows the ASCII logo with the engine version and the Forgel Code version, the compact project-scoped work-state section of at most two rows, distinct colours for the current project, task list, current work and input window, and a visible border around the input window; typed characters appear immediately, scrolling, selecting and resizing reprint no status, and a selection stays selected and copyable.

## Product Intent

Forgel Code is meant to behave like Claude Code over the engine rather than as a wrapper around line-based requests: the owner works inside a selected project and expects every project-scoped operation, resume included, to act on that project, and expects that behaviour to be proven by a real-terminal run rather than only in a session with no project.

## User Experience

The owner starts Forgel Code in a real terminal, sees the logo with both versions and the compact working state of the project being worked on, selects the project they want, and later resumes the session. Resume is accepted, the conversation continues in that same project, and the screen keeps behaving as before: typing lands immediately, scrolling and selecting do not reprint status, and copied text stays selected.

## Roadmap

—

## Goals

- Make resume work after a project has been selected, so the session continues for that project.
- Make every project-scoped operation the owner performs act on the selected project.
- Make the real-terminal verification exercise resume inside a project session and fail on the reported defect.
- Keep the interactive screen, typing responsiveness, scrolling, selection and copying exactly as delivered in this release.

## Non-Goals

- Changing how the engine records, orders or counts tasks and projects, or changing the engine's own surface
- Adding new client operations or changing the meaning of existing ones
- Changing the scripted, non-interactive or redirected output of the client
- Redesigning the dialog, answers, diffs or markdown rendering, or re-cutting the screen layout already decided for this release
- Rewriting or moving a published release
- Returning to installation or packaging work of this release
- Repairing the owner's machine or configuration by hand instead of fixing the client

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin interface over the engine; model access, the sandbox, independent checks, review and release approval stay in the engine. | User decision log D-002 (user, 2026-11-16 18:31) |
| — | The client's working name is Forgel Code, and it imports nothing from the engine. | User decision log D-004 (user accepted the proposal, 2026-11-16 18:34) |
| — | Every client-facing operation is a parameterized engine entry; the active project is an engine-side session with the default key local. | User decision log D-007 (user accepted the proposal, 2026-11-16 18:34) |
| — | The client must be a full interactive agent environment like Claude Code; a console utility with one input-output stream is explicitly rejected. | User decision log D-008 (owner: 'должна быть полноценная интерактивная агентская среда по типу Claude Code') |
| — | The client must provide non-linear input and output, keyboard handling such as arrows, unlimited input length and Markdown highlighting. | User decision log D-010 (owner message, 2026-11-30) |
| — | The agent dialog must show tool calls and actions, diffs, Markdown-highlighted replies and context/history, and must not be a single-threaded input-output loop. | User decision log D-011 (owner message, 2026-11-30) |
| — | Repeated status output on scrolling or selection, a selection that disappears so text cannot be copied, and visible typing lag make the client unusable and must be fixed rather than worked around. | User decision log D-018 (owner message, 2026-12-02) |
| — | Verification must be a full end-to-end run in a real terminal covering the main usage scenarios: typing text, entering commands, scrolling, selection and copying, and the answer formats such as diffs and markdown. | User decision log D-019 (owner message, 2026-12-02) |
| — | Verification on stand-ins or simulated input does not count; the real client's terminal handling must be exercised. | User decision log D-020 (owner message, 2026-12-02) |
| — | Startup must not print the entire history of completed tasks as one continuous list; instead a dedicated section of at most two rows shows the current task, the last completed task with a completed count, and the next queued task with a remaining-queued count. | User decision log D-032 (owner message 'Замечания по Forgel Code', item 1) |
| — | The task section shows only tasks of the current project; when no project is selected it says so instead of showing tasks of other projects. | User decision log D-033 (owner message 'Замечания по Forgel Code', item 1) |
| — | On start the client shows an ASCII logo together with the engine version and the Forgel Code version. | User decision log D-034 (owner message 'Замечания по Forgel Code', item 2) |
| — | The screen's regions — current project, task list, input window and current work — are visibly distinct with different colours, and the input window has a border. | User decision log D-035 (owner message 'Замечания по Forgel Code', item 3) |
| — | Automatic checks that read documentation text are forbidden; correctness of documentation is judged by reading it. | User decision log D-023 (owner message about the documentation check making the process loop) |

## Functional Requirements

- **FR-1**: Resume asked for after a project has been selected is accepted, the session continues for that project, and an invalid-request rejection is never reported.
- **FR-2**: Resume, like the client's other project-scoped operations, acts on the project the owner selected rather than on another project or on no project.
- **FR-3**: After a successful resume with a project selected, everything the client shows as resumed state belongs to that project; tasks of another project never appear as resumed state.
- **FR-4**: When resume cannot be honoured — no project selected where one is required, an unknown project, or the engine refusing — the client states the reason in plain words, keeps the interactive session usable, and leaves the terminal in a normal state instead of exiting abruptly.
- **FR-5**: Resume in a session with no project selected keeps behaving as it does today.
- **FR-6**: The real-terminal verification of the client runs its command step inside a session in which the owner has selected a project through the client's own interactive interface, exercising the real client in a real terminal against the real engine.
- **FR-7**: The real-terminal verification of the client fails when resume inside a project session is rejected as an invalid request or the session cannot be resumed.
- **FR-8**: The interactive screen and terminal behaviour delivered in this release are unchanged: the first screen still shows the ASCII logo with the engine version and the Forgel Code version and the compact project-scoped work-state section of at most two rows; the current project, task list, current work and input window stay distinguishable by colour with a visible border around the input window; typed characters still appear immediately; scrolling, mouse selection and resizing still produce no repeated status output, and a selection stays selected and copyable.

## User Stories

- As the owner, I want resume to keep working after I select a project, so that I continue the conversation I was in instead of being told my request is invalid.
- As the owner, I want the resumed session to show the work of the project I selected, so that I am not misled by another project's work.
- As the owner, I want the real-terminal verification to resume a project session for real, so that this defect cannot ship unseen again.
- As the owner, I want typing, scrolling, selection and copying to keep behaving as before, so that fixing resume does not make the client unusable again.

## Acceptance Criteria

- **AC-1**: In a real terminal the owner selects a project and asks to resume; the session continues for that project and no invalid-request rejection appears anywhere in the session. Judged in a real terminal with the real client and the real engine.
- **AC-2**: In a real terminal, after resume with a project selected, the current project, task list, current work and history shown are that project's, and no foreign project's tasks are shown as resumed state. Judged in a real terminal with the real client and the real engine.
- **AC-3**: In a real terminal, when resume cannot be honoured the client shows a plain reason, the interactive session remains usable and the terminal is left in a normal state. Judged in a real terminal together with review of the shown reason.
- **AC-4**: In a real terminal, resume in a session with no project selected still behaves as it did before this change. Judged in a real terminal with the real client and the real engine.
- **AC-5**: The real-terminal verification of the client passes its command step with a project selected and fails when resume is rejected as an invalid request or the session cannot be resumed. Judged by that verification's own result.
- **AC-6**: In a real terminal the first screen still carries the ASCII logo with both versions, the two-row project-scoped work-state section, distinguishable region colours and a bordered input window; typed characters appear immediately; scrolling, selecting and resizing reprint no status; a selection stays selected and copyable. Judged in a real terminal with the real client and the real engine.

## Work Packages

### 1. Resuming a session inside the selected project
- Resume asked for after a project has been selected is accepted, the session continues for that project, and an invalid-request rejection is never reported.
- Resume, like the client's other project-scoped operations, acts on the project the owner selected rather than on another project or on no project.
- After a successful resume with a project selected, everything the client shows as resumed state belongs to that project; tasks of another project never appear as resumed state.
- In a real terminal the owner selects a project and asks to resume; the session continues for that project and no invalid-request rejection appears anywhere in the session. Judged in a real terminal with the real client and the real engine.
- In a real terminal, after resume with a project selected, the current project, task list, current work and history shown are that project's, and no foreign project's tasks are shown as resumed state. Judged in a real terminal with the real client and the real engine.

### 2. Honest reporting of a resume that cannot be honoured, and unchanged resume with no project
- When resume cannot be honoured — no project selected where one is required, an unknown project, or the engine refusing — the client states the reason in plain words, keeps the interactive session usable, and leaves the terminal in a normal state instead of exiting abruptly.
- Resume in a session with no project selected keeps behaving as it does today.
- In a real terminal, when resume cannot be honoured the client shows a plain reason, the interactive session remains usable and the terminal is left in a normal state. Judged in a real terminal together with review of the shown reason.
- In a real terminal, resume in a session with no project selected still behaves as it did before this change. Judged in a real terminal with the real client and the real engine.

### 3. Real-terminal verification exercised inside a project session
- The real-terminal verification of the client runs its command step inside a session in which the owner has selected a project through the client's own interactive interface, exercising the real client in a real terminal against the real engine.
- The real-terminal verification of the client fails when resume inside a project session is rejected as an invalid request or the session cannot be resumed.
- The real-terminal verification of the client passes its command step with a project selected and fails when resume is rejected as an invalid request or the session cannot be resumed. Judged by that verification's own result.

### 4. Interactive screen and terminal behaviour preserved
- The interactive screen and terminal behaviour delivered in this release are unchanged: the first screen still shows the ASCII logo with the engine version and the Forgel Code version and the compact project-scoped work-state section of at most two rows; the current project, task list, current work and input window stay distinguishable by colour with a visible border around the input window; typed characters still appear immediately; scrolling, mouse selection and resizing still produce no repeated status output, and a selection stays selected and copyable.
- In a real terminal the first screen still carries the ASCII logo with both versions, the two-row project-scoped work-state section, distinguishable region colours and a bordered input window; typed characters appear immediately; scrolling, selecting and resizing reprint no status; a selection stays selected and copyable. Judged in a real terminal with the real client and the real engine.

## End-to-end Scope

—

## Scope Boundaries

- Resuming the session after a project has been selected, so the session continues for that project instead of being reported as an invalid request
- Making every project-scoped operation the owner performs after selecting a project act on that project, so none of them is reported as malformed
- Reporting a resume that cannot be honoured in plain words inside the running interactive session, without ending it or leaving the terminal broken
- Keeping resume in a session with no project selected behaving as it does today
- Extending the real-terminal verification of the client so its command step exercises resume inside a project session and fails on the reported defect
- Preserving the interactive screen and terminal behaviours delivered in this release
- Changing how the engine records, orders or counts tasks and projects, or changing the engine's own surface
- Adding new client operations or changing the meaning of existing ones
- Changing the scripted, non-interactive or redirected output of the client
- Redesigning the dialog, answers, diffs or markdown rendering, or re-cutting the screen layout already decided for this release
- Rewriting or moving a published release
- Returning to installation or packaging work of this release
- Repairing the owner's machine or configuration by hand instead of fixing the client

## Risks

- A narrow fix aimed only at the reported action can leave other project-scoped operations acting on the wrong project, so the same defect stays reachable.
- Resume can silently fall back to another project's session, which would look fixed in a session with no project and mislead the owner in a real one.
- Changing the resume path can break resume with no project selected or the client's other project-scoped operations.
- The real-terminal command step can stay effectively without a project if the project is not actually selected first, so the check would pass without ever exercising the defect.
- A real-terminal run can be unreliable, and a check that passes only sometimes is never a pass.
- Screen work already in flight in this release can regress while the resume path is changed, reprinting status or dropping the owner's selection.
- Pressure to obtain a green result can lead to weakening existing checks instead of fixing the product.

## Open Questions

- None.

## Assumptions

- Resume in a session with no project selected keeps its current behaviour, because the owner reported the defect only for a session with a project selected.
- A resume that cannot be honoured is reported inside the running interactive session rather than ending it, because ending it would lose the conversation the owner was trying to resume.
- The real-terminal command step selects the project through the interactive interface, because that is how the owner met the defect.
- The screen behaviours of this release — logo with both versions, two-row work-state section, region colours, input border, immediate echo, stable selection — are already delivered and only have to remain correct.
- The exact wording of a resume failure message is not prescribed.

## Related Documents

- docs/engine-contract.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the release audit gap: resume rejected after a project is selected, and the real-terminal command step never running in a project session.
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages; removed implementation-level wording from requirements, acceptance, constraints and risks.
- 1.2.0 — work packages now carry titles.


## Summary

This attempt made no new file edits: the task's implementation from earlier attempts is already committed at HEAD (0c61bea) and both remaining failures are resolved there, which I verified rather than reworked.

Remaining failure 1 — QA "repository still has uncommitted files after the completion step": the working tree is now clean (`git status --porcelain` empty, before and after running the tests), so the completion step has nothing left to decide and QA can run.

Remaining failure 2 — review "unjustified test removal of test_the_scope_table_names_exactly_the_engine_commands_that_take_one": that name existed only inside this task's own commits. The last task commit folded it back into the pre-existing test, which is present at the tip under its original name `test_the_scope_table_names_no_command_that_takes_no_project` (tests/test_cli.py:492) with the assertions extended — the installation-scoped names (`resume`, `pause`, `history`, `projects`, `daemon`, `use`) are still excluded and the scoped set is still pinned exactly. `git diff dc5d825..HEAD -- tests` contains no removed test function anywhere in the suite, so no pre-existing test is lost.

Delivered behaviour of the change set (unchanged this attempt, verified): the client now sends the project key only to the engine commands that declare it (`say`, `status`, `tasks`, `task`, `plan`, `session`), with client intents `accept`/`rework`/`retry` scoped through the engine's `task` command, and sends none for `resume`, `pause`, `history` or `projects`, which the engine refuses a project key for. The client's real-terminal proof selects a project through the session's own interface and resumes inside it, asserting the resumed state is that project's, no rejection text appears, a refused resume is stated in plain words while the session stays usable and the terminal is restored, and resume with no project selected is unchanged.

Verification: repository gate `python3 -m unittest discover -s tests` — 732 tests, OK. The real-terminal proof ran rather than skipped: `tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project` — 1 test, OK (real pseudo-terminal, the install.sh-installed client started by name, engine run as a child process).

## Files Changed

- `CHANGELOG.md`
- `README.md`
- `docs/engine-contract.md`
- `forgel_code/cli.py`
- `forgel_code/commands.py`
- `tests/delivery_engine.py`
- `tests/stub_engine.py`
- `tests/test_cli.py`
- `tests/test_interactive.py`
- `tests/test_release_audit_session.py`
- `tests/test_stub_contract.py`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-c", "import forgel.client_cli as c, inspect; print(inspect.getsource(c.use))"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_interactive", "tests.test_cli"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "show", "HEAD:tests/test_stub_contract.py"]` → exit 0
- `["git", "log", "--oneline", "-12"]` → exit 0
- `["git", "log", "--oneline", "-S", "test_the_scope_table_names_no_command_that_takes_no_project", "--all"]` → exit 0
- `["git", "show", "--stat", "a99480e"]` → exit 0
- `["git", "show", "--stat", "a522ac5"]` → exit 0
- `["git", "show", "dc5d825", "--stat"]` → exit 0
- `["git", "show", "dc5d825:tests/test_stub_contract.py"]` → exit 0
- `["git", "show", "dc5d825:tests/test_cli.py"]` → exit 0
- `["git", "grep", "-n", "-A", "45", "test_the_scope_table_names_no_command_that_takes_no_project", "dc5d825", "--", "tests/test_cli.py"]` → exit 1
- `["git", "diff", "dc5d825..HEAD", "--", "tests/test_cli.py"]` → exit 0
- `["git", "show", "a522ac5", "--", "tests/test_cli.py"]` → exit 0
- `["git", "show", "a99480e", "--", "tests/test_cli.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli.ProjectPropagationTest"]` → exit 0
- `["git", "diff", "a522ac5", "--", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["git", "log", "--oneline", "--all", "-S", "test_the_scope_table_names_exactly_the_engine_commands_that_take_one"]` → exit 0
- `["git", "diff", "--stat", "dc5d825..HEAD"]` → exit 0
- `["git", "show", "a99480e", "--", "tests/test_cli.py"]` → exit 0
- `["git", "show", "0c61bea", "--", "tests/test_cli.py"]` → exit 0
- `["git", "diff", "dc5d825..HEAD", "--", "tests/test_cli.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "dc5d825..HEAD", "--", "forgel_code/"]` → exit 0
- `["git", "diff", "dc5d825..HEAD", "--", "tests/test_release_audit_session.py"]` → exit 0
- `["git", "diff", "dc5d825..HEAD", "--", "tests"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project"]` → exit 0
- `["git", "show", "--stat", "0c61bea"]` → exit 0
- `["git", "diff", "dc5d825..HEAD", "--", "CHANGELOG.md", "README.md", "docs/engine-contract.md"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
............................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 732 tests in 468.725s

OK

```

## Actions

- bash: git status --porcelain; echo ---; git log --oneline -6 — Understand which files the previous attempt changed and the current commit state.
- search_files: def test_the_scope_table_names @ tests — Locate the scope-table tests the reviewer flagged as an unjustified removal.
- run: ['git', 'status', '--porcelain'] — See which files are currently modified.
- run: ['git', 'log', '--oneline', '-8'] — See recent commits to know what is already committed.
- search_files: test_the_scope_table_names_exactly_the_engine_commands_that_take_one @ . — Check if the flagged test still exists anywhere in the tree.
- run: ['git', 'log', '--oneline', '--all', '-S', 'test_the_scope_table_names_exactly_the_engine_commands_that_take_one'] — Find when the flagged test was added or removed.
- run: ['git', 'diff', '--stat', 'dc5d825..HEAD'] — See the total change set of the previous attempts.
- run: ['git', 'show', 'a99480e', '--', 'tests/test_cli.py'] — See how the flagged test was introduced.
- run: ['git', 'show', '0c61bea', '--', 'tests/test_cli.py'] — See how the flagged test was removed in the last commit.
- run: ['git', 'diff', 'dc5d825..HEAD', '--', 'tests/test_cli.py'] — Check whether the net change set still removes or renames the existing test.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository gate to see the current result.
- run: ['git', 'diff', 'dc5d825..HEAD', '--', 'forgel_code/'] — Confirm the client change that fixes resume under a selected project.
- run: ['git', 'diff', 'dc5d825..HEAD', '--', 'tests/test_release_audit_session.py'] — Check the real-terminal verification change.
- run: ['git', 'diff', 'dc5d825..HEAD', '--', 'tests'] — Scan the whole task test diff for any removed test or assertion before deciding what remains to fix.
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_release_audit_session.WholeSessionProofTest.test_a_session_in_a_selected_project_resumes_for_that_project'] — Confirm the real-terminal resume proof runs against the real client and engine rather than skipping.
- read_file: tests/test_release_audit_session.py — Confirm the proof uses a real terminal, the installed client and the real engine path.
- run: ['git', 'show', '--stat', '0c61bea'] — Confirm the last commit only restores the pre-existing test and adds nothing stray.
- run: ['git', 'diff', 'dc5d825..HEAD', '--', 'CHANGELOG.md', 'README.md', 'docs/engine-contract.md'] — Check the documentation part of the change set for coherence with the fix.
- run: ['git', 'status', '--porcelain'] — Confirm the tree is still clean after running the tests, so the completion step has nothing stray to decide.
- read_file: tests/test_cli.py — Read the final form of the flagged test to cite it as the replacement evidence.
