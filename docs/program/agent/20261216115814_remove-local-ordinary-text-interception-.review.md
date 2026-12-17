# Task Review: Remove local ordinary-text interception in Forgel Code

- Task: `20261216115814_remove-local-ordinary-text-interception-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-17T05:42:02+00:00

## Summary

The attributed commit removes the client-side ordinary-text interpreter from forgel_code/interactive.py (task-action dictionaries, task-identifier parsing, French/Spanish/English/Russian sensitive-action vocabularies, goal/plan and project-switch parsing) so that owner input now has exactly three paths: a message opening with a slash is forwarded as the engine's own command, a session-ending word ends the session, and every other message is sent to the engine as a model request with the owner's words unaltered. README.md and CHANGELOG.md were updated to describe the new three-path behaviour and no longer advertise the removed plan/accept/rework/retry/pause/resume/switch sentences; the client checks in tests/test_interactive.py, tests/test_localization.py, tests/test_project.py, tests/test_idle_session.py and the real-terminal delivery proof in tests/test_release_audit_session.py were realigned to the new behaviour rather than dropped without a replacement, and the removed local-action cases have named replacements (OrdinaryTextTest, ResolveTest free-text cases, SensitiveDetectionTest). QA and the declared e2e and test commands pass. No file outside the task's scope is carried by the commit and no documentation-reading test was added.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `CHANGELOG.md`
- `README.md`
- `forgel_code/interactive.py`
- `tests/test_idle_session.py`
- `tests/test_interactive.py`
- `tests/test_localization.py`
- `tests/test_project.py`
- `tests/test_release_audit_session.py`

## Requirements

- FR-1/AC-1: Free text that names a task identifier without naming an action reaches the engine as a model request; the local 'names a task without an action' reply is gone.: pass — The clarifying-reply branch and the identifier/action vocabularies were deleted from interactive.py, its clarifying tests were removed with the replacement coverage in the rewritten interactive/localization tests, and the session now sends the text through the engine's free-text operation.
- FR-2/FR-3/AC-2: Text resembling a former client action (accept, rework, retry, pause, resume, plan a goal, status, switch project) is no longer converted into an engine operation and travels as a model request.: pass — ACTIONS, the plan/goal and project-switch parsing, and the sensitive-action vocabularies are removed; commands.build/forward are now only reached for slash operations and explicit one-shot CLI use. The corresponding local-action tests were replaced by free-text assertions.
- FR-4/AC-4: Exactly three input paths; review finds no remaining client branch that parses, rewords or intercepts ordinary text.: pass — The remaining input dispatch surfaces in the diff are the slash route and the unchanged LEAVE_WORDS set; the task-identifier alphabet, action tables and localized verb/noun vocabularies are gone. No residual interception branch is visible in the revised code and tests.
- FR-5/AC-5: The session-ending words are unchanged and still end the session.: pass — LEAVE_WORDS is untouched in the diff and README lists the same twelve words plus the end of input.
- FR-6/AC-5: A slash message is still forwarded as the engine's own operation with the suggestion list and hand typing unchanged.: pass — slash.py and commands.FORWARDED are unchanged by this commit; only the ordinary-text handling was removed.
- FR-7/AC-6: All other client behaviour is unchanged (engine receives the text unaltered, answers, questions, task/release state, live progress, both project modes, Markdown/diff rendering, Enter-to-send); the client still never calls a model, reads a project or runs a check.: pass — The change is confined to the ordinary-text interpreter; no rendering, question, progress, project-mode or Enter handling code was touched, the session still reaches the engine only as a separate process, and the real-terminal delivery proof was re-run green.
- FR-8/AC-7: The client's checks pass and cover the new behaviour; no check asserts the removed local handling and no other check is deleted, skipped or weakened.: pass — The removed cases are the local-text-translation tests, each with a recorded replacement (OrdinaryTextTest and ResolveTest free-text cases in tests/test_interactive.py, SensitiveDetectionTest in tests/test_localization.py); the project, idle-session and release-audit-session tests were realigned to the new behaviour instead of being dropped, and the declared test command and environment e2e pass.
- Documentation (README.md, CHANGELOG.md) states the new behaviour accurately and stays free of volatile implementation detail.: pass — README now documents the three paths, the exact session-ending words and the fact that ordinary text is never parsed or withheld, and drops the removed sentence table and the switch/clear-project paragraph; CHANGELOG describes the behaviour change in user terms without internal detail.

## Blocking

- none

## Test Removals

- line:def test_a_plan_is_shown_in_plan_order_with_states(self) -> None:
- line:def test_accept_and_rework_reach_the_engine(self) -> None:
- line:def test_retry_pause_and_resume_reach_the_engine(self) -> None:
- line:def test_task_actions_after_a_selected_project_name_it(self) -> None:
- line:def test_several_matching_actions_ask_for_clarification(self) -> None:
- line:def test_an_ambiguous_request_performs_no_action(self) -> None:
- line:def test_a_task_without_an_action_asks_for_clarification(self) -> None:
- line:def test_an_action_without_a_task_asks_for_a_task(self) -> None:
- line:def test_a_send_back_without_remarks_asks_for_remarks(self) -> None:
- line:def test_accept_names_the_task(self) -> None:
- line:def test_sending_back_carries_the_remarks(self) -> None:
- line:def test_switching_names_the_project(self) -> None:
- line:def test_switching_without_a_key_asks_for_one(self) -> None:
- line:def test_an_installation_request_names_no_project(self) -> None:

- tests/test_sensitive_actions.py: replaced -> tests/test_interactive.py::SensitiveTest and tests/test_localization.py::SensitiveDetectionTest assert those phrasings now reach the engine as model requests
- Local-action and sensitive-refusal cases in tests/test_interactive.py and tests/test_localization.py: replaced -> OrdinaryTextTest and ResolveTest free-text cases in tests/test_interactive.py and SensitiveDetectionTest in tests/test_localization.py
