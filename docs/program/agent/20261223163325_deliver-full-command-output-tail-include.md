# Agent Run: Deliver full command output, tail included, to every role that reads it

- Task: `20261223163325_deliver-full-command-output-tail-include`
- Status: `done`
- Repository: `main`
- Steps: 99
- Finished: 2026-12-23T18:00:46+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- No new pagination parameter was added to read_file, list_files or search_files; their complete text is delivered directly so every character stays reachable.
- The reviewer's context_page action reuses the existing paged-material pattern of the engine and is declared on the review declaration for both native and text paths.
- Documentation describing character truncation was not changed; that correction belongs to the separate documentation task named in the non-goals.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 99
- Estimated input tokens (all calls): 18781431
- Provider input/output tokens: 22379593 / 68046
- Provider cache hit/miss tokens: 21960448 / 419145
- Estimated prompt at the end: 403177 tokens
- State: not needed

## Specification (`docs/program/specs/20261223163325_deliver-full-command-output-tail-include.md`)

# Task Spec: Deliver full command output, tail included, to every role that reads it

## Document Information

| Field | Value |
|-------|-------|
| Feature | Deliver full command output, tail included, to every role that reads it |
| Project | — |
| Task | `20261223163325_deliver-full-command-output-tail-include` |
| Plan | `20261223162001_user-messages-handled-inside-the-daemon-` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-23T16:33:25+00:00 |
| Source | Plan `20261223162001_user-messages-handled-inside-the-daemon-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Long command output is cut at a fixed character limit. For example, a full unit-test run keeps only its leading characters, the tail holding the failure summary is lost, and the complete log is discarded. Independent QA and the release auditor therefore cannot see why a command failed, the coding agent is handed an incomplete failure context, and the reviewer judges on incomplete evidence. The same kind of fixed character cut exists in several other places where command output or an observation reaches a role, so the discarded part is unreachable even page by page.

**Outcome:** Every role that reads command output — independent QA, the release auditor, the reviewer, the coding agent and the builders of failure context — receives that output in full or as pages through which any part, including the tail with the failure summary, can be reached. The complete output of a failed command is preserved and stays readable by those roles, and its closing failure summary reaches the failure context built for the coding agent. No fixed character limit removes any part of command output or of the observations a role receives. Tests demonstrate that the tail of a long command output reaches independent QA, the release audit evidence and the failure context, and no test asserts truncation as expected behaviour.

## Product Intent

Forgel must never hide from its own quality, audit and development roles why a command failed. The release keeps its whole existing scope and adds one owner requirement: command output is delivered completely, or paginated with every part reachable including the tail, and a failed command's full output is preserved.

## User Experience

When a long test run fails inside a task, in independent QA or in the release audit, the owner and the engine's roles see the end of the output — the failure summary — rather than only its opening lines. Nothing has to be re-run to find out why a check failed: the complete output of the failed command is kept and can be read from start to end through pages, and the reader always knows how much more output exists.

## Roadmap

—

## Goals

- No fixed character-based truncation remains in command output or in observations delivered to any role.
- The complete output of every command is reachable in full or by pages, including its tail, by independent QA, the release auditor, the reviewer, the coding agent and the failure-context builders.
- The complete output of a failed command is preserved and stays readable by those roles.
- The failure context built for the coding agent carries the closing failure summary of a failed command.
- Tests prove the tail reaches independent QA, the release audit evidence and the failure context, and no test locks in truncation.

## Non-Goals

- Rewriting the daemon API, the client or any client surface: this task changes how command output is delivered inside the engine.
- Changing release, planning, review or audit process rules beyond removing the hard cuts in command output and observations.
- Correcting project documentation that describes character truncation of command output as normal behaviour: that correction is owned by a separate task of this release and is not part of this task's scope, requirements, acceptance or goals.
- Carrying the declared real-run proof that the tail of a long command output reaches the QA report and the release audit evidence: that proof is owned by a separate task of this release.
- Declaring any end-to-end command or scenario as this task's verification: this task is proven by the repository unit tests that cover its own change.
- Replacing the removed cut by another, smaller hidden cut, a summarisation or a model-based budget.
- Changing test-progress reporting, liveness supervision logic or other engine work belonging to other tasks of this release.
- Adding new external services, storage back-ends or third-party runtime libraries for delivering, paging or preserving command output.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current release is replanned in place keeping every existing requirement and task unchanged; exactly one new requirement is added — remove hard character-based truncation of command output. | D-154 in the user decision log; owner message «Перепланируй текущий релиз. Все существующие требования и задачи релиза оставь без изменений — только добавь новое требование…» |
| — | Hard character-based cuts of command output are removed: the complete output reaches every reading role in full or paginated with the tail reachable, the full output of a failed command is preserved as an artifact, tests prove the tail reaches audit, QA and failure context while never locking in truncation, documentation does not describe truncation as normal behaviour, and every other place where command output or observations are cut so the tail is unreachable even page by page is inspected and fixed. | D-155 in the user decision log; owner message adding the requirement to the replanned release |
| — | Tail truncation of failure contexts must be removed so full text reaches prompts, and long-context tests must verify the tail reaches the prompt. | D-080 in the user decision log |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-143 in the user decision log |
| — | End-to-end rules are binding: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal. | D-142 in the user decision log |
| — | Replanning an existing release is confined to that release: no sizing, and no change to the roadmap, the product description or other releases. | D-153 in the user decision log |

## Functional Requirements

- **FR-1**: Command output produced by a role's own command, by independent QA, by the release audit or by an end-to-end run is delivered to the role that reads it in full; no fixed character limit removes any part of it.
- **FR-2**: When output is too large to be placed in one prompt or report, it is delivered as pages, and any part of it, including its final characters, is reachable by reading those pages.
- **FR-3**: Observations a role receives from its own actions are never cut by a fixed character limit; a long observation is delivered in full or as reachable pages.
- **FR-4**: A reader that receives one page of a longer text is told that more exists and how much exists, so it always knows the complete text is reachable.
- **FR-5**: Output of a command that succeeded is equally reachable in full or by pages for the roles that read it, not only the output of a failed command.
- **FR-6**: When a command finishes with a non-zero exit code, its complete output is preserved after the run as a record independent of any prompt, report or display limit.
- **FR-7**: The preserved output of a failed command stays readable by the roles that read that command's result — independent QA, the release auditor, the reviewer, the coding agent and the builders of failure context — in full or as pages through which any part, including the tail, is reachable.
- **FR-8**: The preserved output is reachable page by page for the whole time a task or a release audit that produced it still reads that evidence; it is not discarded once the command's immediate result has been consumed.
- **FR-9**: The failure context built for the coding agent after a failed check contains the tail of the failed command's output, including the closing failure summary, and not only its opening characters.
- **FR-10**: The release auditor's evidence for a failed recorded check contains that check's output including its tail, and the auditor can reach any other part of it.
- **FR-11**: The reviewer's materials contain the command outputs and QA results it judges, including the tail of any failed command, in full or through pages.
- **FR-12**: Every place where command output or an observation reaches a role is inspected; any limit that removes part of the text so that the removed part is unreachable even page by page is removed, and the text becomes fully deliverable or paged.
- **FR-13**: A limit may remain only as a paging boundary that keeps every character reachable; no place removes characters from command output or observations.
- **FR-14**: Tests demonstrate that the tail of a long command output reaches independent QA, the release audit evidence and the failure context built for the coding agent.
- **FR-15**: No test asserts a truncated command output or observation as the expected result; tests that encoded a character cut as expected behaviour are updated to the new behaviour instead of being weakened or deleted.
- **FR-16**: Tests demonstrate that the complete output of a failed command is preserved and that its tail stays reachable afterwards.

## User Stories

- As the owner, I want the release audit and independent QA to see the closing failure summary of a long test run, so that the reason a check failed is visible instead of guessed from the opening lines.
- As the coding agent, I want the failure context of a failed check to contain the tail of its output, so that I fix the real failure rather than the first error in the log.
- As the reviewer, I want the command outputs behind a task to be complete or reachable by pages, so that my verdict rests on the whole evidence.
- As the owner, I want the complete output of a failed command to be kept, so that nothing has to be re-run to find out why it failed.

## Acceptance Criteria

- **AC-1**: Output longer than each removed limit is delivered through the paths that feed independent QA, the release auditor, the reviewer, the coding agent and the failure-context builders, and the final characters are present in what the role receives.
- **AC-2**: Every page of a paged output, including the last page, is readable, the tail characters appear in the last page, and the reader is told how much more exists.
- **AC-3**: An observation longer than the former limits reaches the role with its closing characters intact.
- **AC-4**: The output of a successful long-running command is equally reachable in full or by pages.
- **AC-5**: A command whose output exceeds every removed limit and that finishes with a non-zero exit code has its complete output retrievable afterwards, including its final characters.
- **AC-6**: The preserved output of a failed command can be read by independent QA, the release auditor, the reviewer and the coding agent, with the tail reachable through pages.
- **AC-7**: The preserved output is still readable after the command's immediate result has been consumed.
- **AC-8**: The failure context built from a failed command with a long output whose closing lines carry a distinct failure summary contains that closing summary.
- **AC-9**: The release audit's evidence for a failed recorded check contains the failed command's tail, and other parts of that output are reachable.
- **AC-10**: The reviewer's materials for a task with a long failed command output contain or give access to the tail through pages.
- **AC-11**: Each formerly limited place keeps the text it previously discarded reachable to the role that reads it.
- **AC-12**: No remaining place discards characters from command output or observations so that the discarded part cannot be reached page by page.
- **AC-13**: No test asserts a truncated command output or observation as the expected result, and no existing test was deleted or weakened to obtain that.
- **AC-14**: The repository unit test suite passes, including the new tests that show the tail of a long command output reaching independent QA, the release audit evidence and the failure context.

## Work Packages

### 1. Command output delivered in full or by reachable pages
- Command output produced by a role's own command, by independent QA, by the release audit or by an end-to-end run is delivered to the role that reads it in full; no fixed character limit removes any part of it.
- When output is too large to be placed in one prompt or report, it is delivered as pages, and any part of it, including its final characters, is reachable by reading those pages.
- Observations a role receives from its own actions are never cut by a fixed character limit; a long observation is delivered in full or as reachable pages.
- A reader that receives one page of a longer text is told that more exists and how much exists, so it always knows the complete text is reachable.
- Output of a command that succeeded is equally reachable in full or by pages for the roles that read it, not only the output of a failed command.
- Output longer than each removed limit is delivered through the paths that feed independent QA, the release auditor, the reviewer, the coding agent and the failure-context builders, and the final characters are present in what the role receives.
- Every page of a paged output, including the last page, is readable, the tail characters appear in the last page, and the reader is told how much more exists.
- An observation longer than the former limits reaches the role with its closing characters intact.
- The output of a successful long-running command is equally reachable in full or by pages.

### 2. Complete output of a failed command preserved and readable
- When a command finishes with a non-zero exit code, its complete output is preserved after the run as a record independent of any prompt, report or display limit.
- The preserved output of a failed command stays readable by the roles that read that command's result — independent QA, the release auditor, the reviewer, the coding agent and the builders of failure context — in full or as pages through which any part, including the tail, is reachable.
- The preserved output is reachable page by page for the whole time a task or a release audit that produced it still reads that evidence; it is not discarded once the command's immediate result has been consumed.
- A command whose output exceeds every removed limit and that finishes with a non-zero exit code has its complete output retrievable afterwards, including its final characters.
- The preserved output of a failed command can be read by independent QA, the release auditor, the reviewer and the coding agent, with the tail reachable through pages.
- The preserved output is still readable after the command's immediate result has been consumed.

### 3. Failure context and role materials carry the tail
- The failure context built for the coding agent after a failed check contains the tail of the failed command's output, including the closing failure summary, and not only its opening characters.
- The release auditor's evidence for a failed recorded check contains that check's output including its tail, and the auditor can reach any other part of it.
- The reviewer's materials contain the command outputs and QA results it judges, including the tail of any failed command, in full or through pages.
- The failure context built from a failed command with a long output whose closing lines carry a distinct failure summary contains that closing summary.
- The release audit's evidence for a failed recorded check contains the failed command's tail, and other parts of that output are reachable.
- The reviewer's materials for a task with a long failed command output contain or give access to the tail through pages.

### 4. Sweep of remaining limits and tests that must not lock in truncation
- Every place where command output or an observation reaches a role is inspected; any limit that removes part of the text so that the removed part is unreachable even page by page is removed, and the text becomes fully deliverable or paged.
- A limit may remain only as a paging boundary that keeps every character reachable; no place removes characters from command output or observations.
- Tests demonstrate that the tail of a long command output reaches independent QA, the release audit evidence and the failure context built for the coding agent.
- No test asserts a truncated command output or observation as the expected result; tests that encoded a character cut as expected behaviour are updated to the new behaviour instead of being weakened or deleted.
- Tests demonstrate that the complete output of a failed command is preserved and that its tail stays reachable afterwards.
- Each formerly limited place keeps the text it previously discarded reachable to the role that reads it.
- No remaining place discards characters from command output or observations so that the discarded part cannot be reached page by page.
- No test asserts a truncated command output or observation as the expected result, and no existing test was deleted or weakened to obtain that.
- The repository unit test suite passes, including the new tests that show the tail of a long command output reaching independent QA, the release audit evidence and the failure context.

## End-to-end Scope

—

## Scope Boundaries

- Removal of every fixed character-based cut of command output between the moment a command runs and the roles that read its output.
- Delivery of command output in full, or as pages through which any part including the tail is reachable, to independent QA, the release auditor, the reviewer, the coding agent and the failure-context builders.
- Preservation of the complete output of a failed command so it remains readable by the reading roles.
- Sweep and repair of every other place where command output or an observation is cut by a limit so that the discarded part is unreachable even page by page.
- Tests proving the tail reaches independent QA, the release audit evidence and the failure context, and proving no test locks in truncation.
- Rewriting the daemon API, the client or any client surface: this task changes how command output is delivered inside the engine.
- Changing release, planning, review or audit process rules beyond removing the hard cuts in command output and observations.
- Correcting project documentation that describes character truncation of command output as normal behaviour: that correction is owned by a separate task of this release and is not part of this task's scope, requirements, acceptance or goals.
- Carrying the declared real-run proof that the tail of a long command output reaches the QA report and the release audit evidence: that proof is owned by a separate task of this release.
- Declaring any end-to-end command or scenario as this task's verification: this task is proven by the repository unit tests that cover its own change.
- Replacing the removed cut by another, smaller hidden cut, a summarisation or a model-based budget.
- Changing test-progress reporting, liveness supervision logic or other engine work belonging to other tasks of this release.
- Adding new external services, storage back-ends or third-party runtime libraries for delivering, paging or preserving command output.

## Risks

- Removing the cut can overflow a model's context; the mitigation is paging plus a preserved record of the complete output, and returning to a hidden character cut would contradict the owner's requirement.
- A role that reads output may have no way to request a further page; such a role must receive the output in full or gain access to the preserved record, otherwise its view still loses the tail.
- Output is cut in several distinct layers — where a command is run, where its output is carried into observations, where role materials are assembled and where reports summarise it; fixing only one leaves the tail unreachable on another path.
- Existing tests may encode the current cut as expected behaviour and will fail until updated, and updating them must not weaken coverage.
- Preserved output of failed commands accumulates; without a bounded lifetime and clear ownership the project's artifact set grows without limit.
- The release audit's recorded evidence grows with the full output; the paged audit view must keep the tail reachable without making the audit context unmanageable.
- Because this task declares no end-to-end entry, a regression in the real pipeline's output delivery would only be caught by the unit tests this task adds and by the separate task that carries the declared real-run proof.

## Open Questions

- None.

## Assumptions

- Command output means the standard output and standard error produced by tests and commands run for a task, in independent QA, in the release audit, in the end-to-end runs and by the coding agent's own actions.
- The tail means the closing lines of the output, where a failure summary normally appears.
- Paging is the accepted way to keep a prompt or report bounded: the removed character cut is replaced by page boundaries plus a preserved record holding the complete text, never by a smaller cut.
- The preserved complete output lives in the project's own artifact storage, which is the state of record for the project.
- The reading roles named by the owner are independent QA, the release auditor, the reviewer, the coding agent and the builders of failure context; other roles that read command output are covered by the sweep.
- The documentation correction and the declared real-run proof of the tail reaching QA and the release audit evidence are delivered by other tasks of this release, so nothing about them is claimed as this task's own outcome.

## Related Documents

- docs/agent-context.md
- docs/daemon-api.md
- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification of the added requirement to remove hard character-based truncation of command output and deliver the complete output, including the tail, to every reading role.
- 1.1.0 — requirements and acceptance regrouped into cohesive work packages, and implementation detail removed from the specification fields.
- 1.2.0 — each work package given an explicit title.
- 1.3.0 — the declared real-run proof removed from this task's scope, requirements, acceptance, goals and assumptions, and the end-to-end list left empty so the task is proven by its repository unit tests only.
- 1.4.0 — the documentation correction is confirmed to be owned by the later documentation task alone: it appears in this task only as an explicit non-goal and as the standing rule that documentation is judged by review, and no scope item, requirement, acceptance criterion or goal of this task asks for documentation wording to change. Scope, requirements and acceptance otherwise unchanged.


## Summary

Removed the remaining fixed character cuts from command output and observations and made every reading role see the complete text or reachable pages including the tail. The reviewer now receives paged materials (diff, commit series, current files, commit evidence, QA report and agent transcript) with the tail page shown by default and a context_page action in both native and text paths; reviewer research observations are delivered whole. Planner observations, controller transcript/escalation evidence, session-handoff observations, repo list/search/read observations, web fetch content and coding-agent search/list/read_files observations are no longer truncated; long line reads and fetched pages deliver their complete text. ContextWindow rendering now includes each item's tail page, and the preserved failed-command output store plus failure-context and audit-evidence paths built earlier in this task remain in the change set. Unit tests were updated (the read_file test that asserted line truncation now asserts the whole line) and new tests prove the tail reaches the reviewer materials, the native context_page tool, the release audit evidence, the failure context, session handoff, repo tool observations, web fetch and the coding agent.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/agent.py`
- `src/forgel/coding_agent.py`
- `src/forgel/context_window.py`
- `src/forgel/controller.py`
- `src/forgel/planner.py`
- `src/forgel/repo_tools.py`
- `src/forgel/session_context.py`
- `src/forgel/task_review.py`
- `src/forgel/web_tools.py`
- `tests/test_coding_agent.py`
- `tests/test_context_window.py`
- `tests/test_release_train.py`
- `tests/test_repo_tools.py`
- `tests/test_session_context.py`
- `tests/test_task_review.py`
- `tests/test_task_review_native.py`
- `tests/test_web_tools.py`

## Commands

- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_context_window", "tests.test_task_review_native", "tests.test_task_review"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_session_context", "tests.test_web_tools", "tests.test_command_output"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review_native", "tests.test_task_review"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_task_review_native", "tests.test_task_review"]` → exit 0
- `["grep", "-rn", "execute_repo_action", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "_review_prompt", "tests/test_task_review.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_repo_tools", "tests.test_context_window", "tests.test_session_context", "tests.test_web_tools", "tests.test_task_review", "tests.test_task_review_native"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence", "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_planner", "tests.test_agent", "tests.test_controller", "tests.test_task_review_own_change"]` → exit 0
- `["cat", "Makefile"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence", "tests.test_task_qa", "tests.test_sandbox", "tests.test_watchdog"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller_native", "tests.test_verdict_gate", "tests.test_specs", "tests.test_specs_native"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner_native", "tests.test_agent_native", "tests.test_e2e_policy"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_output", "tests.test_context_window", "tests.test_session_context", "tests.test_web_tools", "tests.test_repo_tools", "tests.test_coding_agent", "tests.test_task_review", "tests.test_task_review_native", "tests.test_release_train", "tests.test_task_qa", "tests.test_sandbox", "tests.test_watchdog", "tests.test_controller"]` → exit 0

## Final Test Output

```
running tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000116, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.7e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_finish"}
passed tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error (0.000s)
running tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output
passed tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output (0.000s)
running tests.test_command_output.PagingTest.test_an_empty_output_is_one_page
passed tests.test_command_output.PagingTest.test_an_empty_output_is_one_page (0.000s)
running tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output (0.000s)
running tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail
passed tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output (0.002s)
running tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest
FORGEL_TEST_EVENT {"duration": 0.002449, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest (0.003s)
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records
FORGEL_TEST_EVENT {"duration": 0.002902, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it
FORGEL_TEST_EVENT {"duration": 0.000295, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it (0.001s)
running tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page
FORGEL_TEST_EVENT {"duration": 0.001287, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00169, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_finish"}
passed tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page (0.002s)
running tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001624, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated", "type": "test_start"}
running tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated
passed tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated (0.000s)
running tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error
FORGEL_TEST_EVENT {"duration": 0.00012, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_a_large_item_is_paged_not_truncated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error", "type": "test_start"}
passed tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_an_unknown_item_or_page_is_an_error", "type": "test_finish"}
running tests.test_context_window.ContextWindowTest.test_page_text_is_one_based
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_page_text_is_one_based", "type": "test_start"}
passed tests.test_context_window.ContextWindowTest.test_page_text_is_one_based (0.000s)
running tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_page_text_is_one_based", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget", "type": "test_start"}
passed tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000107, "status": "passed", "test": "tests.test_context_window.ContextWindowTest.test_the_manifest_lists_every_item_under_a_tight_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand", "type": "test_start"}
running tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand
passed tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand (0.000s)
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_a_million_token_window_compacts_at_eight_hundred_thousand", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_compaction_threshold", "type": "test_start"}
running tests.test_session_context.BudgetTest.test_compaction_threshold
passed tests.test_session_context.BudgetTest.test_compaction_threshold (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000505, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_compaction_threshold", "type": "test_finish"}
running tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap", "type": "test_start"}
passed tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap (0.000s)
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_large_window_reserves_the_cap", "type": "test_finish"}
running tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.6e-05, "status": "passed", "test": "tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.4e-05, "status": "passed", "test": "tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.EstimateTest.test_messages_tokens_sums_content", "type": "test_start"}
passed tests.test_session_context.BudgetTest.test_small_window_reserves_a_quarter (0.000s)
running tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic
passed tests.test_session_context.EstimateTest.test_estimate_is_conservative_and_monotonic (0.000s)
running tests.test_session_context.EstimateTest.test_messages_tokens_sums_content
passed tests.test_session_context.EstimateTest.test_messages_tokens_sums_content (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000208, "status": "passed", "test": "tests.test_session_context.EstimateTest.test_messages_tokens_sums_content", "type": "test_finish"}
running tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole (0.123s)
FORGEL_TEST_EVENT {"duration": 0.123441, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_a_long_observation_is_carried_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue", "type": "test_start"}
running tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue
passed tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue (0.000s)
running tests.test_session_context.SessionStateTest.test_state_is_bounded
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_handoff_prompt_asks_to_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_state_is_bounded", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_state_is_bounded (0.002s)
running tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff
FORGEL_TEST_EVENT {"duration": 0.002391, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_state_is_bounded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff (0.000s)
running tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits
FORGEL_TEST_EVENT {"duration": 0.000154, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_state_markdown_carries_the_handoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits", "type": "test_start"}
passed tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits (0.000s)
running tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api
FORGEL_TEST_EVENT {"duration": 0.000481, "status": "passed", "test": "tests.test_session_context.SessionStateTest.test_the_state_says_what_it_omits", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api", "type": "test_start"}
passed tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api (0.000s)
running tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web
FORGEL_TEST_EVENT {"duration": 0.000311, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_fetch_uses_the_native_fetch_api", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api", "type": "test_start"}
passed tests.test_web_tools.DeepSeekProviderTest.test_other_models_fall_back_to_the_public_web (0.000s)
running tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api
passed tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api (0.000s)
running tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider
FORGEL_TEST_EVENT {"duration": 0.000114, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_search_uses_the_native_tools_api", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider", "type": "test_start"}
passed tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider (0.000s)
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_web_tools.DeepSeekProviderTest.test_the_deepseek_profile_selects_the_native_provider", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail", "type": "test_start"}
running tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail
passed tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail (0.005s)
running tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source
FORGEL_TEST_EVENT {"duration": 0.005446, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_fetch_delivers_the_whole_page_including_the_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source (0.000s)
running tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused
FORGEL_TEST_EVENT {"duration": 0.000487, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_fetch_strips_html_and_keeps_the_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused (0.000s)
running tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch
FORGEL_TEST_EVENT {"duration": 0.000141, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_private_hosts_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch (0.000s)
running tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search
FORGEL_TEST_EVENT {"duration": 0.000324, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_fetch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000214, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_routes_web_search", "type": "test_finish"}
running tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider (0.000s)
running tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_repo_action_uses_the_selected_provider", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet", "type": "test_start"}
passed tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000515, "status": "passed", "test": "tests.test_web_tools.WebToolsTest.test_search_returns_title_url_and_snippet", "type": "test_finish"}
running tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole", "type": "test_start"}
passed tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002538, "status": "passed", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_a_long_line_is_delivered_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry", "type": "test_start"}
running tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry
passed tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049798, "status": "passed", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_list_files_returns_every_entry", "type": "test_finish"}
running tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines", "type": "test_start"}
passed tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001207, "status": "passed", "test": "tests.test_repo_tools.RepoToolsOutputTest.test_search_files_returns_every_match_and_full_lines", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole (0.451s)
FORGEL_TEST_EVENT {"duration": 0.451374, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit (0.440s)
FORGEL_TEST_EVENT {"duration": 0.440469, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_attempt_does_not_commit", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project (0.369s)
FORGEL_TEST_EVENT {"duration": 0.369297, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output (0.375s)
FORGEL_TEST_EVENT {"duration": 0.375433, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_partial_output", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files (0.450s)
FORGEL_TEST_EVENT {"duration": 0.449546, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_run_reports_the_changed_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository (0.727s)
FORGEL_TEST_EVENT {"duration": 0.727212, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_linked_project_runs_tasks_in_another_repository", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded (0.542s)
FORGEL_TEST_EVENT {"duration": 0.541549, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_long_action_reason_is_marked_where_it_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt (0.690s)
FORGEL_TEST_EVENT {"duration": 0.690403, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_continue_the_same_attempt", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task (0.477s)
FORGEL_TEST_EVENT {"duration": 0.477416, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_can_finish_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over (0.369s)
FORGEL_TEST_EVENT {"duration": 0.369218, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_hands_the_attempt_over", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt (0.472s)
FORGEL_TEST_EVENT {"duration": 0.471895, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_progress_checkpoint_without_an_answer_fails_the_attempt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call
passed tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call (0.273s)
FORGEL_TEST_EVENT {"duration": 0.272668, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_read_is_the_same_view_on_every_call", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions (0.547s)
FORGEL_TEST_EVENT {"duration": 0.547234, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_reply_may_carry_several_actions", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt (0.529s)
FORGEL_TEST_EVENT {"duration": 0.528785, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_commits_files_left_by_an_earlier_attempt", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work (0.429s)
FORGEL_TEST_EVENT {"duration": 0.42909, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_keeps_previous_work", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show (0.270s)
FORGEL_TEST_EVENT {"duration": 0.270036, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_retry_prompt_says_which_feedback_it_does_not_show", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done (0.463s)
FORGEL_TEST_EVENT {"duration": 0.462938, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_rework_with_the_work_already_committed_is_done", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share
passed tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share (0.984s)
FORGEL_TEST_EVENT {"duration": 0.983912, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_run_record_carries_calls_tokens_and_cache_share", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected
passed tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected (0.269s)
FORGEL_TEST_EVENT {"duration": 0.268663, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_symlink_into_git_is_rejected", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size (0.278s)
FORGEL_TEST_EVENT {"duration": 0.277844, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_is_accepted_at_any_size", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why (0.274s)
FORGEL_TEST_EVENT {"duration": 0.274461, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_write_that_cannot_be_applied_fails_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config
passed tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config (0.273s)
FORGEL_TEST_EVENT {"duration": 0.273372, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_env_keeps_docker_client_config", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens
passed tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens (0.275s)
FORGEL_TEST_EVENT {"duration": 0.274985, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_event_records_cost_from_tokens", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions
passed tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions (0.936s)
FORGEL_TEST_EVENT {"duration": 0.935983, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_executes_a_batch_of_actions", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task (1.027s)
FORGEL_TEST_EVENT {"duration": 1.026995, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_implements_a_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them (1.078s)
FORGEL_TEST_EVENT {"duration": 1.078244, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_agent_uses_native_tools_when_the_model_supports_them", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded (0.567s)
FORGEL_TEST_EVENT {"duration": 0.566896, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_action_reason_is_recorded", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers (0.281s)
FORGEL_TEST_EVENT {"duration": 0.281333, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_can_use_the_sha_the_runtime_remembers", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit (0.280s)
FORGEL_TEST_EVENT {"duration": 0.280299, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_edit_returns_the_new_sha_for_the_next_edit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha
passed tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha (0.291s)
FORGEL_TEST_EVENT {"duration": 0.291399, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_external_change_conflicts_with_the_remembered_sha", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files (0.614s)
FORGEL_TEST_EVENT {"duration": 0.613663, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_an_undecided_completion_falls_back_to_the_agents_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell (0.299s)
FORGEL_TEST_EVENT {"duration": 0.298661, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_bash_runs_in_the_sandbox_with_a_shell", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured
passed tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured (0.623s)
FORGEL_TEST_EVENT {"duration": 0.622878, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_commands_run_in_the_sandbox_when_configured", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files (0.612s)
FORGEL_TEST_EVENT {"duration": 0.612429, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_attributes_earlier_session_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work (0.619s)
FORGEL_TEST_EVENT {"duration": 0.619262, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_escalates_unrelated_work", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact (0.635s)
FORGEL_TEST_EVENT {"duration": 0.634898, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_ignores_an_artifact", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files (0.654s)
FORGEL_TEST_EVENT {"duration": 0.654375, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_completion_reverts_temporary_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues (0.612s)
[agent] 20261223175646_inspect-and-finish: context handoff to session 2 (~9752/3072 tokens)
FORGEL_TEST_EVENT {"duration": 0.612017, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_context_handoff_writes_state_and_continues", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task (1.096s)
FORGEL_TEST_EVENT {"duration": 1.096334, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_daemon_processes_a_pending_task", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed (0.288s)
FORGEL_TEST_EVENT {"duration": 0.287759, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_dependency_manager_commands_are_allowed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.287926, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed", "type": "test_finish"}
passed tests.test_coding_agent.CodingAgentTest.test_docker_compose_is_allowed (0.288s)
running tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files (0.708s)
FORGEL_TEST_EVENT {"duration": 0.707755, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_done_commits_only_the_task_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails (0.454s)
FORGEL_TEST_EVENT {"duration": 0.454145, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_done_without_changes_on_a_rework_fails", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost (1.370s)
FORGEL_TEST_EVENT {"duration": 1.370428, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_each_rework_records_its_own_run_and_cost", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change (0.283s)
FORGEL_TEST_EVENT {"duration": 0.282606, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_applies_an_exact_unique_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text (0.289s)
FORGEL_TEST_EVENT {"duration": 0.288888, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_a_stale_or_non_unique_old_text", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash (0.291s)
FORGEL_TEST_EVENT {"duration": 0.290755, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_edit_file_rejects_secret_missing_file_and_no_hash", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable (0.285s)
FORGEL_TEST_EVENT {"duration": 0.28534, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_env_local_is_not_readable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration
passed tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration (0.291s)
FORGEL_TEST_EVENT {"duration": 0.291419, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_existing_evidence_survives_report_regeneration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs
passed tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs (1.074s)
FORGEL_TEST_EVENT {"duration": 1.073767, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_free_text_queues_a_task_the_daemon_runs", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step (0.771s)
[agent] 20261223175653_record-the-handoff: context handoff to session 2 (~6006/3072 tokens)
[agent] 20261223175653_record-the-handoff: context handoff to session 3 (~10351/3072 tokens)
FORGEL_TEST_EVENT {"duration": 0.770563, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_handoff_records_the_failing_check_and_next_step", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session (0.592s)
FORGEL_TEST_EVENT {"duration": 0.591861, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_history_is_not_trimmed_within_a_session", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry (0.353s)
FORGEL_TEST_EVENT {"duration": 0.353221, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_list_files_returns_every_entry", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary (0.355s)
FORGEL_TEST_EVENT {"duration": 0.355039, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected
passed tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected (0.575s)
FORGEL_TEST_EVENT {"duration": 0.574866, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_path_escape_and_secret_files_are_rejected", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed (0.290s)
FORGEL_TEST_EVENT {"duration": 0.29014, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_project_shell_scripts_are_allowed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_prompt_observation_is_delivered_in_full
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_prompt_observation_is_delivered_in_full", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_prompt_observation_is_delivered_in_full (0.302s)
FORGEL_TEST_EVENT {"duration": 0.302141, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_prompt_observation_is_delivered_in_full", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes (0.323s)
FORGEL_TEST_EVENT {"duration": 0.323036, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_cache_invalidates_when_content_changes", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines
passed tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines (0.309s)
FORGEL_TEST_EVENT {"duration": 0.308779, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_pages_by_lines", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing
passed tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing (0.278s)
FORGEL_TEST_EVENT {"duration": 0.278267, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_file_returns_large_files_without_slicing", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action (0.277s)
FORGEL_TEST_EVENT {"duration": 0.276942, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_reads_several_files_in_one_action", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file (0.284s)
FORGEL_TEST_EVENT {"duration": 0.28412, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_read_files_returns_every_requested_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action
passed tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action (0.592s)
FORGEL_TEST_EVENT {"duration": 0.592254, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_reading_different_ranges_is_not_a_repeated_action", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript (0.588s)
FORGEL_TEST_EVENT {"duration": 0.58818, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_recall_reads_an_earlier_step_from_the_transcript", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state (0.454s)
FORGEL_TEST_EVENT {"duration": 0.45401, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_resumed_task_reads_previous_state", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools (0.289s)
FORGEL_TEST_EVENT {"duration": 0.289216, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_run_accepts_repository_scripts_and_tools", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file
passed tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file (0.285s)
FORGEL_TEST_EVENT {"duration": 0.284515, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_run_cannot_be_used_to_print_a_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets (0.347s)
FORGEL_TEST_EVENT {"duration": 0.347371, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_finds_tracked_and_untracked_and_filters_secrets", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries
passed tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries (0.309s)
FORGEL_TEST_EVENT {"duration": 0.30872, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_rejects_invalid_queries", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path (0.385s)
FORGEL_TEST_EVENT {"duration": 0.385271, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_respects_glob_and_path", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match (0.324s)
FORGEL_TEST_EVENT {"duration": 0.324284, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_returns_every_match", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode (0.378s)
FORGEL_TEST_EVENT {"duration": 0.378485, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_files_supports_literal_mode", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository (0.486s)
FORGEL_TEST_EVENT {"duration": 0.485715, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_search_reads_a_nested_repository", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware (0.376s)
FORGEL_TEST_EVENT {"duration": 0.375806, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_signatures_are_content_and_state_aware", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop (0.536s)
FORGEL_TEST_EVENT {"duration": 0.535679, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_step_limit_stops_the_loop", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded (0.451s)
FORGEL_TEST_EVENT {"duration": 0.451353, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_test_removals_are_recorded", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e (0.285s)
FORGEL_TEST_EVENT {"duration": 0.285012, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coder_prompt_requires_real_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs
passed tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs (0.347s)
FORGEL_TEST_EVENT {"duration": 0.347285, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_coding_agent_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588641, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_completion_step_retries_an_incomplete_decision", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files (0.503s)
FORGEL_TEST_EVENT {"duration": 0.5027, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_commits_the_tasks_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file (0.411s)
FORGEL_TEST_EVENT {"duration": 0.411025, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_escalates_an_unrelated_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file (0.624s)
FORGEL_TEST_EVENT {"duration": 0.624245, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_forced_finalizer_survives_a_non_utf8_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads
passed tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads (0.359s)
FORGEL_TEST_EVENT {"duration": 0.358645, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_prompt_asks_for_batched_reads", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files (0.782s)
FORGEL_TEST_EVENT {"duration": 0.78212, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_decides_control_files", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome (0.448s)
FORGEL_TEST_EVENT {"duration": 0.448297, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_release_finalizer_has_no_escalate_outcome", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed (0.347s)
FORGEL_TEST_EVENT {"duration": 0.347433, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_step_index_says_when_earlier_steps_are_not_listed", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules (0.409s)
FORGEL_TEST_EVENT {"duration": 0.409209, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_carries_project_and_repository_rules", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over (0.452s)
FORGEL_TEST_EVENT {"duration": 0.452427, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_the_task_prompt_includes_the_carry_over", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried (0.623s)
FORGEL_TEST_EVENT {"duration": 0.623484, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_tool_markup_is_retried", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file (0.304s)
FORGEL_TEST_EVENT {"duration": 0.303648, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_accepts_a_large_file", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change (0.322s)
FORGEL_TEST_EVENT {"duration": 0.322254, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_conflicts_on_an_external_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read", "type": "test_start"}
running tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read
passed tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read (0.286s)
FORGEL_TEST_EVENT {"duration": 0.285647, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_write_file_on_an_existing_file_needs_a_read", "type": "test_finish"}
running tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_start"}
passed tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e (0.000s)
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_task_review.ReviewerPromptTest.test_the_reviewer_requires_real_e2e", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned
passed tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned (0.179s)
FORGEL_TEST_EVENT {"duration": 0.179445, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_contradicted_review_verdict_is_recorded_and_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported (0.315s)
FORGEL_TEST_EVENT {"duration": 0.315161, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_is_still_reported", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review (0.264s)
FORGEL_TEST_EVENT {"duration": 0.264013, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_deleted_test_without_justification_fails_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task (0.308s)
FORGEL_TEST_EVENT {"duration": 0.307608, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_disabled_review_finishes_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance (0.434s)
FORGEL_TEST_EVENT {"duration": 0.43445, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_after_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record (0.420s)
FORGEL_TEST_EVENT {"duration": 0.420228, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_push_is_retried_without_an_acceptance_record", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished (0.317s)
FORGEL_TEST_EVENT {"duration": 0.317246, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_review_leaves_the_task_unfinished", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly
passed tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly (0.433s)
FORGEL_TEST_EVENT {"duration": 0.432774, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_failed_task_can_be_rereviewed_repeatedly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait (0.458s)
FORGEL_TEST_EVENT {"duration": 0.45763, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_the_task_without_a_wait", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy (0.437s)
FORGEL_TEST_EVENT {"duration": 0.436555, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_finishes_without_an_acceptance_policy", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task (0.414s)
FORGEL_TEST_EVENT {"duration": 0.41403, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_green_review_pushes_the_finished_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer (0.537s)
FORGEL_TEST_EVENT {"duration": 0.536887, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_justified_deleted_test_goes_to_the_reviewer", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task (0.194s)
FORGEL_TEST_EVENT {"duration": 0.193715, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_legacy_acceptance_resume_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path (0.099s)
FORGEL_TEST_EVENT {"duration": 0.098907, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_marked_requirements_document_is_refused_on_every_work_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict (0.199s)
FORGEL_TEST_EVENT {"duration": 0.198647, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_confirms_a_passing_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings (0.200s)
FORGEL_TEST_EVENT {"duration": 0.199936, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_filters_findings", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict (0.197s)
FORGEL_TEST_EVENT {"duration": 0.197387, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_native_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed (0.504s)
FORGEL_TEST_EVENT {"duration": 0.504078, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_restored_test_is_not_reported_as_removed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected (0.197s)
FORGEL_TEST_EVENT {"duration": 0.196529, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_fail_with_no_finding_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted (0.234s)
FORGEL_TEST_EVENT {"duration": 0.234116, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again (0.203s)
FORGEL_TEST_EVENT {"duration": 0.202811, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_missing_a_criterion_names_it_and_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review (0.116s)
FORGEL_TEST_EVENT {"duration": 0.11594, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_only_task_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected (0.197s)
FORGEL_TEST_EVENT {"duration": 0.196831, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_blocking_finding_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected (0.220s)
FORGEL_TEST_EVENT {"duration": 0.219855, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_criterion_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected (0.174s)
FORGEL_TEST_EVENT {"duration": 0.174323, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_passing_a_failed_recorded_check_is_rejected", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again (0.208s)
FORGEL_TEST_EVENT {"duration": 0.20837, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_review_without_a_valid_verdict_is_asked_again", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting (0.109s)
FORGEL_TEST_EVENT {"duration": 0.108547, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stale_escalation_does_not_keep_a_green_task_waiting", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks (1.096s)
FORGEL_TEST_EVENT {"duration": 1.096443, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_stopped_task_does_not_block_the_remaining_tasks", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101575, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_task_parked_for_a_person_finishes_on_its_green_review", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204098, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_text_review_verdict_gate_returns_and_obtains_a_new_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion
passed tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion (0.188s)
FORGEL_TEST_EVENT {"duration": 0.188056, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_a_verdict_must_cover_every_criterion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun
passed tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun (0.209s)
FORGEL_TEST_EVENT {"duration": 0.209377, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_errored_review_can_be_rerun", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted (0.409s)
FORGEL_TEST_EVENT {"duration": 0.409247, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_an_escalated_task_is_not_accepted", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task (1.098s)
FORGEL_TEST_EVENT {"duration": 1.098167, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_daemon_runs_qa_review_and_finishes_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits (0.540s)
FORGEL_TEST_EVENT {"duration": 0.539652, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_diff_uses_only_attributed_commits", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event (0.314s)
FORGEL_TEST_EVENT {"duration": 0.314207, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_each_rework_records_its_own_review_event", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record (0.270s)
FORGEL_TEST_EVENT {"duration": 0.269677, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_native_and_text_review_gate_paths_reach_the_same_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance
passed tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance (0.352s)
FORGEL_TEST_EVENT {"duration": 0.352305, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_no_configuration_value_holds_a_task_for_an_acceptance", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed (0.071s)
FORGEL_TEST_EVENT {"duration": 0.071228, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_only_a_review_task_can_be_rereviewed", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task (0.367s)
FORGEL_TEST_EVENT {"duration": 0.367235, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_rejecting_a_review_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task (0.194s)
FORGEL_TEST_EVENT {"duration": 0.194421, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_fail_fails_the_task", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail (0.228s)
FORGEL_TEST_EVENT {"duration": 0.227987, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_materials_carry_a_long_failed_command_tail", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded (0.176s)
FORGEL_TEST_EVENT {"duration": 0.175911, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_pass_is_recorded", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state (0.147s)
FORGEL_TEST_EVENT {"duration": 0.147441, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_review_prompt_for_noop_uses_current_state", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files (0.191s)
FORGEL_TEST_EVENT {"duration": 0.190541, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_can_read_current_files", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict
passed tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict (0.174s)
FORGEL_TEST_EVENT {"duration": 0.174003, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_handles_a_batch_of_actions_and_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole
passed tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole (0.174s)
FORGEL_TEST_EVENT {"duration": 0.174395, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_read_file_observation_is_delivered_whole", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup (0.172s)
FORGEL_TEST_EVENT {"duration": 0.171811, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_reviewer_retries_after_tool_markup", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role (0.123s)
FORGEL_TEST_EVENT {"duration": 0.122974, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_completion_step_gets_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone (0.181s)
FORGEL_TEST_EVENT {"duration": 0.180704, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_owner_confirmation_leaves_the_delivered_result_alone", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work (0.255s)
FORGEL_TEST_EVENT {"duration": 0.255336, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_ignores_reverted_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_start"}
running tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts
passed tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts (0.307s)
FORGEL_TEST_EVENT {"duration": 0.306939, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_review_diff_leaves_out_work_committed_between_attempts", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role (0.125s)
FORGEL_TEST_EVENT {"duration": 0.125404, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_keeps_its_own_role", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs (0.123s)
FORGEL_TEST_EVENT {"duration": 0.123365, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_the_reviewer_receives_the_process_and_handoffs", "type": "test_finish"}
running tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_start"}
passed tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass (0.191s)
FORGEL_TEST_EVENT {"duration": 0.191094, "status": "passed", "test": "tests.test_task_review.TaskReviewTest.test_unusable_review_is_an_error_not_a_pass", "type": "test_finish"}
running tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_start"}
passed tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000187, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_each_review_action_declares_its_inputs", "type": "test_finish"}
running tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_start"}
passed tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions (0.000s)
FORGEL_TEST_EVENT {"duration": 8.8e-05, "status": "passed", "test": "tests.test_task_review_native.ReviewDeclarationTest.test_the_declaration_offers_only_review_stage_actions", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused (0.178s)
FORGEL_TEST_EVENT {"duration": 0.177603, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_call_outside_the_review_actions_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_start"}
running tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict
passed tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict (0.176s)
FORGEL_TEST_EVENT {"duration": 0.176374, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_a_text_only_native_answer_is_not_accepted_as_a_verdict", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review (0.492s)
FORGEL_TEST_EVENT {"duration": 0.492367, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_and_text_paths_record_the_same_review", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page (0.176s)
FORGEL_TEST_EVENT {"duration": 0.175947, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_context_page_reads_a_review_material_page", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose (0.173s)
FORGEL_TEST_EVENT {"duration": 0.173286, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_fail_records_findings_from_the_call_not_prose", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action (0.173s)
FORGEL_TEST_EVENT {"duration": 0.172624, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_pass_records_verdict_from_the_declared_action", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision (0.171s)
FORGEL_TEST_EVENT {"duration": 0.170592, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_native_research_action_runs_before_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_start"}
running tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking
passed tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking (0.194s)
FORGEL_TEST_EVENT {"duration": 0.194218, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_repeated_unstructured_answers_keep_asking", "type": "test_finish"}
running tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_start"}
passed tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes (0.273s)
FORGEL_TEST_EVENT {"duration": 0.273495, "status": "passed", "test": "tests.test_task_review_native.TaskReviewNativeTest.test_text_fallback_keeps_pass_and_fail_outcomes", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository (0.552s)
FORGEL_TEST_EVENT {"duration": 0.551632, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocked_release_blocks_only_its_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing (0.540s)
FORGEL_TEST_EVENT {"duration": 0.539968, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_publishes_nothing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task (0.649s)
FORGEL_TEST_EVENT {"duration": 0.648532, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_blocking_finding_queues_a_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release (1.009s)
FORGEL_TEST_EVENT {"duration": 1.008737, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_cancelled_task_does_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate (0.573s)
FORGEL_TEST_EVENT {"duration": 0.573434, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_clean_run_asks_the_auditor_and_its_gate", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation (0.588s)
FORGEL_TEST_EVENT {"duration": 0.587994, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_code_defect_returns_its_task_to_implementation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active (0.553s)
FORGEL_TEST_EVENT {"duration": 0.552671, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_handoff_keeps_the_runtime_active", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied
passed tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied (0.570s)
FORGEL_TEST_EVENT {"duration": 0.570155, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_controller_retry_is_applied", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits
passed tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits (0.963s)
FORGEL_TEST_EVENT {"duration": 0.962623, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_disjoint_release_publishes_while_another_waits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned (0.655s)
FORGEL_TEST_EVENT {"duration": 0.65541, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_stating_no_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned (0.817s)
FORGEL_TEST_EVENT {"duration": 0.816835, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_fail_with_an_unsupported_finding_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes (1.209s)
FORGEL_TEST_EVENT {"duration": 1.208641, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication (5.382s)
FORGEL_TEST_EVENT {"duration": 5.381862, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_control_push_does_not_report_publication", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped (0.537s)
FORGEL_TEST_EVENT {"duration": 0.53728, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_can_be_stopped", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work (0.542s)
FORGEL_TEST_EVENT {"duration": 0.542081, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_release_task_goes_back_to_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller (0.720s)
FORGEL_TEST_EVENT {"duration": 0.719677, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_respec_is_handed_to_the_controller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff (0.596s)
FORGEL_TEST_EVENT {"duration": 0.595605, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_is_picked_up_during_controller_backoff", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work (0.701s)
FORGEL_TEST_EVENT {"duration": 0.701494, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failed_task_waits_for_unfinished_work", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks (0.655s)
FORGEL_TEST_EVENT {"duration": 0.654606, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_failing_verdict_is_not_reinvoked_for_failing_checks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task (0.590s)
FORGEL_TEST_EVENT {"duration": 0.589609, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_on_a_cancelled_task_becomes_a_new_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task (0.580s)
FORGEL_TEST_EVENT {"duration": 0.580124, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_finding_without_an_action_creates_no_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only (0.662s)
FORGEL_TEST_EVENT {"duration": 0.661978, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_gap_queues_a_task_with_behaviour_only", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available (1.202s)
FORGEL_TEST_EVENT {"duration": 1.202227, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_is_created_when_a_provider_is_available", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly
passed tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly (0.600s)
FORGEL_TEST_EVENT {"duration": 0.599807, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_github_release_without_a_credential_fails_clearly", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused (0.542s)
FORGEL_TEST_EVENT {"duration": 0.542142, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_handover_task_runs_while_its_source_is_paused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence (0.573s)
FORGEL_TEST_EVENT {"duration": 0.572715, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision (0.592s)
FORGEL_TEST_EVENT {"duration": 0.591624, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_malformed_controller_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported
passed tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported (0.580s)
FORGEL_TEST_EVENT {"duration": 0.580437, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_missing_part_of_the_audited_release_is_reported", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository (0.535s)
FORGEL_TEST_EVENT {"duration": 0.534584, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_new_task_joins_a_blocked_release_for_the_same_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned (0.656s)
FORGEL_TEST_EVENT {"duration": 0.65626, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned (0.571s)
FORGEL_TEST_EVENT {"duration": 0.571343, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_while_the_result_records_a_blocking_finding_is_returned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor (0.594s)
FORGEL_TEST_EVENT {"duration": 0.593703, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_with_a_failing_check_is_returned_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned (0.631s)
FORGEL_TEST_EVENT {"duration": 0.631062, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_pass_without_acceptance_evidence_is_returned", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository (0.973s)
FORGEL_TEST_EVENT {"duration": 0.972665, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it (0.534s)
FORGEL_TEST_EVENT {"duration": 0.534294, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_holds_the_release_until_the_controller_resumes_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited (0.540s)
FORGEL_TEST_EVENT {"duration": 0.540184, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_paused_task_keeps_its_release_unaudited", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work (0.571s)
FORGEL_TEST_EVENT {"duration": 0.571277, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_process_defect_is_routed_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed
passed tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed (0.529s)
FORGEL_TEST_EVENT {"duration": 0.52883, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_release_is_not_resumed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves
passed tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves (1.076s)
FORGEL_TEST_EVENT {"duration": 1.075722, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_published_version_never_moves", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication (0.567s)
FORGEL_TEST_EVENT {"duration": 0.567235, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_blocking_finding_does_not_hold_publication", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation (0.900s)
FORGEL_TEST_EVENT {"duration": 0.899571, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_rejected_credential_keeps_its_own_explanation", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest (1.175s)
FORGEL_TEST_EVENT {"duration": 1.174707, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_updates_the_runtime_preset_manifest", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks (0.536s)
FORGEL_TEST_EVENT {"duration": 0.536056, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_waits_for_its_own_tasks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled (0.524s)
FORGEL_TEST_EVENT {"duration": 0.524361, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_with_only_cancelled_tasks_is_cancelled", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason (0.749s)
FORGEL_TEST_EVENT {"duration": 0.748534, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_release_without_a_model_blocks_with_a_clear_reason", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped (0.604s)
FORGEL_TEST_EVENT {"duration": 0.603743, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_replan_during_the_audit_stands_and_the_audit_is_dropped", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both (1.577s)
FORGEL_TEST_EVENT {"duration": 1.577457, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_request_across_two_repositories_releases_both", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task (0.613s)
FORGEL_TEST_EVENT {"duration": 0.612856, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_respec_decision_rewrites_and_requeues_the_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task (0.590s)
FORGEL_TEST_EVENT {"duration": 0.590157, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_resume_reworks_a_failed_review_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait (0.703s)
FORGEL_TEST_EVENT {"duration": 0.702671, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_error_is_not_an_acceptance_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work
passed tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work (0.561s)
FORGEL_TEST_EVENT {"duration": 0.560631, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_review_verdict_sends_the_task_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state
passed tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state (0.570s)
FORGEL_TEST_EVENT {"duration": 0.570463, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stale_release_copy_cannot_replace_a_newer_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding (0.580s)
FORGEL_TEST_EVENT {"duration": 0.579988, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stop_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train (0.539s)
FORGEL_TEST_EVENT {"duration": 0.539076, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_returns_to_the_train", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task (0.537s)
FORGEL_TEST_EVENT {"duration": 0.536739, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_stopped_release_starts_no_further_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release (0.549s)
FORGEL_TEST_EVENT {"duration": 0.549338, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_a_tagged_release_resumes_its_missing_provider_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision (0.667s)
FORGEL_TEST_EVENT {"duration": 0.666656, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_actions_and_text_deliver_the_same_gate_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit
passed tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit (0.601s)
FORGEL_TEST_EVENT {"duration": 0.600625, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_ambiguity_and_invented_owner_decision_findings_block_the_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused (1.062s)
FORGEL_TEST_EVENT {"duration": 1.061903, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_already_published_version_cannot_be_reused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit (0.592s)
FORGEL_TEST_EVENT {"duration": 0.591907, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_answer_without_a_valid_verdict_is_asked_again_without_a_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding
passed tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding (0.574s)
FORGEL_TEST_EVENT {"duration": 0.574223, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_ask_user_reply_cannot_stop_an_audit_finding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running (0.574s)
FORGEL_TEST_EVENT {"duration": 0.573973, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_decision_keeps_the_release_running", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round (0.604s)
FORGEL_TEST_EVENT {"duration": 0.6043, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588946, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_failure_does_not_consult_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused (0.577s)
FORGEL_TEST_EVENT {"duration": 0.576505, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_for_another_change_set_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused (0.560s)
FORGEL_TEST_EVENT {"duration": 0.560201, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_audit_without_a_completed_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context (0.586s)
FORGEL_TEST_EVENT {"duration": 0.585616, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately (0.635s)
FORGEL_TEST_EVENT {"duration": 0.635303, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_escalated_hold_reaches_the_controller_immediately", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected
passed tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected (0.587s)
FORGEL_TEST_EVENT {"duration": 0.58681, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_incorrect_pass_is_not_published_when_never_corrected", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents (0.600s)
FORGEL_TEST_EVENT {"duration": 0.600356, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks (0.502s)
FORGEL_TEST_EVENT {"duration": 0.502228, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_oversized_single_file_diff_splits_into_stated_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller (0.640s)
FORGEL_TEST_EVENT {"duration": 0.640476, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unowned_escalation_reaches_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused (0.523s)
FORGEL_TEST_EVENT {"duration": 0.52344, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unrelated_pending_task_runs_while_another_is_paused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used
passed tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used (0.986s)
FORGEL_TEST_EVENT {"duration": 0.985523, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unreleased_changelog_version_is_used", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried (0.531s)
FORGEL_TEST_EVENT {"duration": 0.531445, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unresolved_release_block_is_retried", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor (0.574s)
FORGEL_TEST_EVENT {"duration": 0.574034, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unroutable_audit_finding_is_sent_back_to_the_auditor", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request (0.604s)
FORGEL_TEST_EVENT {"duration": 0.603525, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_unsplit_release_is_audited_as_the_whole_request", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap (0.571s)
FORGEL_TEST_EVENT {"duration": 0.571347, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_an_untyped_finding_is_queued_as_a_gap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity (0.545s)
FORGEL_TEST_EVENT {"duration": 0.545217, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_fit_measure_uses_one_third_and_one_half_of_capacity", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure (0.557s)
FORGEL_TEST_EVENT {"duration": 0.556515, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_audit_uses_the_rest_of_its_material_in_the_fit_measure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog
passed tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog (0.508s)
FORGEL_TEST_EVENT {"duration": 0.507784, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_base_version_comes_from_tags_or_changelog", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks (0.513s)
FORGEL_TEST_EVENT {"duration": 0.513127, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_change_set_beyond_the_fit_measure_splits_into_several_chunks", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set (0.595s)
FORGEL_TEST_EVENT {"duration": 0.594999, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_chunk_findings_are_verified_against_the_full_change_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event (0.510s)
FORGEL_TEST_EVENT {"duration": 0.510045, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_each_replan_records_its_own_release_plan_event", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task (14.762s)
FORGEL_TEST_EVENT {"duration": 14.761892, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_a_failed_task", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings (15.785s)
FORGEL_TEST_EVENT {"duration": 15.784551, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_every_operation_leaves_a_valid_release_on_audit_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees (0.615s)
FORGEL_TEST_EVENT {"duration": 0.615019, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_fail_findings_are_routed_after_the_gate_agrees", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files (1.214s)
FORGEL_TEST_EVENT {"duration": 1.214059, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_finalization_decides_uncommitted_files", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework (0.592s)
FORGEL_TEST_EVENT {"duration": 0.592355, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_findings_for_one_task_are_merged_into_one_rework", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only
passed tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only (0.650s)
FORGEL_TEST_EVENT {"duration": 0.649742, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_helper_reviewers_give_the_same_decision_and_are_evidence_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set
passed tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set (0.516s)
FORGEL_TEST_EVENT {"duration": 0.515635, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_overlapping_chunk_findings_are_aggregated_into_one_set", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller (0.623s)
FORGEL_TEST_EVENT {"duration": 0.623311, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_process_releases_builds_a_client_for_the_controller", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository (2.155s)
FORGEL_TEST_EVENT {"duration": 2.155047, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_finishes_with_a_clean_pushed_control_repository", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains (0.706s)
FORGEL_TEST_EVENT {"duration": 0.705813, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_is_refused_while_an_internal_version_remains", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing (1.130s)
FORGEL_TEST_EVENT {"duration": 1.130037, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_replaces_internal_versions_before_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused (0.562s)
FORGEL_TEST_EVENT {"duration": 0.56185, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_publication_without_an_audit_verdict_is_refused", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing (0.562s)
FORGEL_TEST_EVENT {"duration": 0.561983, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_control_files_do_not_block_publishing", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan (0.512s)
FORGEL_TEST_EVENT {"duration": 0.511713, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_release_task_ids_derive_the_current_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release (1.373s)
FORGEL_TEST_EVENT {"duration": 1.372912, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_repeated_audit_errors_do_not_block_the_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code (0.647s)
FORGEL_TEST_EVENT {"duration": 0.647139, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_lists_every_recorded_command_exit_code", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings (0.991s)
FORGEL_TEST_EVENT {"duration": 0.991259, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_run_results_reach_the_auditor_without_forced_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line (0.501s)
FORGEL_TEST_EVENT {"duration": 0.501436, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_split_line_chunks_may_overlap_one_boundary_line", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck (0.636s)
FORGEL_TEST_EVENT {"duration": 0.635971, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_stored_checks_are_in_context_on_resume_without_recheck", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan (0.535s)
FORGEL_TEST_EVENT {"duration": 0.53544, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_sync_release_tasks_keeps_a_completed_task_in_the_plan", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict (0.584s)
FORGEL_TEST_EVENT {"duration": 0.583615, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_asks_again_when_a_reply_has_no_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits (0.552s)
FORGEL_TEST_EVENT {"duration": 0.552088, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_audits_directly_when_the_diff_fits", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer (0.589s)
FORGEL_TEST_EVENT {"duration": 0.588743, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_context_contains_every_recorded_question_and_answer", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings (0.643s)
FORGEL_TEST_EVENT {"duration": 0.643242, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_delegates_a_chunk_and_rechecks_its_findings", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state (0.505s)
FORGEL_TEST_EVENT {"duration": 0.505281, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_diff_excludes_control_state", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default (0.492s)
FORGEL_TEST_EVENT {"duration": 0.491887, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_keeps_third_party_changes_by_default", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement (0.502s)
FORGEL_TEST_EVENT {"duration": 0.501619, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_prompt_compares_with_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action (0.580s)
FORGEL_TEST_EVENT {"duration": 0.57983, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_page_request_without_an_action", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page (0.581s)
FORGEL_TEST_EVENT {"duration": 0.580894, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_a_paged_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap (0.585s)
FORGEL_TEST_EVENT {"duration": 0.584688, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_reads_the_current_roadmap", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.50701, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_refreshes_the_coverage_matrix (0.507s)
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors (0.587s)
FORGEL_TEST_EVENT {"duration": 0.587354, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_gate_decision_and_reask_errors", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged (0.591s)
FORGEL_TEST_EVENT {"duration": 0.5908, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_report_states_the_release_scope_it_judged", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs (0.678s)
FORGEL_TEST_EVENT {"duration": 0.677873, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_resumes_the_model_with_stored_runs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict (0.610s)
FORGEL_TEST_EVENT {"duration": 0.610287, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_retries_a_bad_reply_until_a_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release (0.588s)
FORGEL_TEST_EVENT {"duration": 0.588124, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_bounded_scope_of_a_split_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix (0.535s)
FORGEL_TEST_EVENT {"duration": 0.535006, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_coverage_matrix", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context (0.542s)
FORGEL_TEST_EVENT {"duration": 0.541843, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_diff_as_paged_context", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement (0.539s)
FORGEL_TEST_EVENT {"duration": 0.539356, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_owner_statement", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases (0.580s)
FORGEL_TEST_EVENT {"duration": 0.580183, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_sees_the_roadmap_and_other_planned_releases", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs (0.575s)
FORGEL_TEST_EVENT {"duration": 0.574713, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_uses_the_recorded_scope_when_sizing_differs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions (0.518s)
FORGEL_TEST_EVENT {"duration": 0.517837, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_declares_only_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings (0.580s)
FORGEL_TEST_EVENT {"duration": 0.57982, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_agree_routes_the_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls (0.584s)
FORGEL_TEST_EVENT {"duration": 0.583577, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_continues_after_invalid_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page (0.586s)
FORGEL_TEST_EVENT {"duration": 0.586322, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_reads_a_context_page", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text (0.577s)
FORGEL_TEST_EVENT {"duration": 0.577162, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_action_syntax_in_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text (0.584s)
FORGEL_TEST_EVENT {"duration": 0.584066, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_native_rejects_fixed_json_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision (0.588s)
FORGEL_TEST_EVENT {"duration": 0.587694, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_reasks_without_a_decision", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict (0.580s)
FORGEL_TEST_EVENT {"duration": 0.580399, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_returns_an_invalid_negative_verdict", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings (0.599s)
FORGEL_TEST_EVENT {"duration": 0.598875, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_routes_only_supported_findings", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions (0.585s)
FORGEL_TEST_EVENT {"duration": 0.585205, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_executes_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls (0.594s)
FORGEL_TEST_EVENT {"duration": 0.594416, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_text_fallback_reports_failed_calls", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools (0.778s)
FORGEL_TEST_EVENT {"duration": 0.777915, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_audit_verdict_gate_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions (0.776s)
FORGEL_TEST_EVENT {"duration": 0.775796, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_declares_exactly_its_stage_actions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result (0.715s)
FORGEL_TEST_EVENT {"duration": 0.714628, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_and_text_paths_record_the_same_result", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit (0.719s)
FORGEL_TEST_EVENT {"duration": 0.719277, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_asks_again_without_a_limit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk (0.666s)
FORGEL_TEST_EVENT {"duration": 0.665718, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reads_a_page_and_reviews_a_chunk", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission (0.743s)
FORGEL_TEST_EVENT {"duration": 0.743161, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_reasks_an_invalid_submission", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call (0.668s)
FORGEL_TEST_EVENT {"duration": 0.667922, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_a_submit_beside_a_failed_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose (0.627s)
FORGEL_TEST_EVENT {"duration": 0.627166, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_action_syntax_in_prose", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text (0.638s)
FORGEL_TEST_EVENT {"duration": 0.638032, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_fixed_json_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text (0.610s)
FORGEL_TEST_EVENT {"duration": 0.609895, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_rejects_tool_markup_text", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues (0.634s)
FORGEL_TEST_EVENT {"duration": 0.633523, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_native_returns_failed_results_and_continues", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools (0.670s)
FORGEL_TEST_EVENT {"duration": 0.669879, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_auditor_uses_native_tools", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete (2.608s)
FORGEL_TEST_EVENT {"duration": 2.607886, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_control_push_retry_path_completes_or_records_incomplete", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error (0.562s)
running tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error
FORGEL_TEST_EVENT {"duration": 0.561914, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_can_stop_after_an_internal_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error (0.544s)
FORGEL_TEST_EVENT {"duration": 0.54402, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_controller_receives_the_last_internal_error", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release (0.960s)
FORGEL_TEST_EVENT {"duration": 0.959813, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_daemon_publishes_a_ready_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it (0.580s)
FORGEL_TEST_EVENT {"duration": 0.580106, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_gate_reviews_a_pass_and_returns_it", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks (0.551s)
FORGEL_TEST_EVENT {"duration": 0.551096, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_context_separates_stopped_from_done_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_start"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs
passed tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs (0.547s)
FORGEL_TEST_EVENT {"duration": 0.546567, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_controller_receives_inactive_task_specs", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit (0.541s)
FORGEL_TEST_EVENT {"duration": 0.541272, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_operation_refuses_publication_without_an_audit", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions (0.525s)
FORGEL_TEST_EVENT {"duration": 0.525113, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree (19.107s)
FORGEL_TEST_EVENT {"duration": 19.106937, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_release_state_tree", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 1.154319, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state", "type": "test_finish"}
passed tests.test_release_train.ReleaseTrainTest.test_the_reported_outcome_states_the_version_and_publication_state (1.154s)
running tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release (0.601s)
FORGEL_TEST_EVENT {"duration": 0.600799, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_the_train_does_not_advance_a_stopped_release", "type": "test_finish"}
running tests.test_release_train.ReleaseTrainTest.test_version_rules
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_start"}
passed tests.test_release_train.ReleaseTrainTest.test_version_rules (0.556s)
FORGEL_TEST_EVENT {"duration": 0.555714, "status": "passed", "test": "tests.test_release_train.ReleaseTrainTest.test_version_rules", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output (2.177s)
FORGEL_TEST_EVENT {"duration": 2.177195, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure (0.149s)
FORGEL_TEST_EVENT {"duration": 0.149225, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146344, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa
passed tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa (0.148s)
FORGEL_TEST_EVENT {"duration": 0.148006, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole (0.157s)
FORGEL_TEST_EVENT {"duration": 0.156724, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails
passed tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015514, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository
passed tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository (0.254s)
FORGEL_TEST_EVENT {"duration": 0.254318, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder (0.147s)
FORGEL_TEST_EVENT {"duration": 0.147228, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure (0.015s)
running tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks
FORGEL_TEST_EVENT {"duration": 0.014545, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.011455, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks (0.011s)
running tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output
passed tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output (0.144s)
FORGEL_TEST_EVENT {"duration": 0.144291, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment
passed tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment (0.140s)
FORGEL_TEST_EVENT {"duration": 0.139769, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146141, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run (0.202s)
FORGEL_TEST_EVENT {"duration": 0.201505, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository
passed tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository (0.139s)
FORGEL_TEST_EVENT {"duration": 0.139001, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_executed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_executed (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146409, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback (0.139s)
FORGEL_TEST_EVENT {"duration": 0.13878, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green (0.015s)
running tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code
FORGEL_TEST_EVENT {"duration": 0.014694, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code (0.087s)
FORGEL_TEST_EVENT {"duration": 0.086848, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped
passed tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013311, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_finish"}
running tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00071, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_start"}
running tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path
passed tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001252, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_start"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home
passed tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000718, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_start"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded
passed tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00042, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_finish"}
running tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000471, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required
passed tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000279, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker
passed tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000996, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_finish"}
running tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000273, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_finish"}
running tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_start"}
passed tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00031, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_start"}
running tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported
passed tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000274, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000742, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output (0.102s)
FORGEL_TEST_EVENT {"duration": 0.101545, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00093, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container
FORGEL_TEST_EVENT {"duration": 0.000675, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000863, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001521, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic
passed tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002132, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000523, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository
passed tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000655, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled
passed tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000273, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container
passed tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000564, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000558, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_read_only_can_be_disabled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_read_only_can_be_disabled (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000551, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands
passed tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000614, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000923, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000555, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository
passed tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000453, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000302, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000741, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000254, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000196, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.177s)
FORGEL_TEST_EVENT {"duration": 0.176534, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.173s)
FORGEL_TEST_EVENT {"duration": 0.173051, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
FORGEL_TEST_EVENT {"duration": 0.000685, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000338, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000276, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.279s)
FORGEL_TEST_EVENT {"duration": 0.278902, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.520s)
FORGEL_TEST_EVENT {"duration": 0.520395, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.741s)
FORGEL_TEST_EVENT {"duration": 0.741471, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact
passed tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact (0.109s)
FORGEL_TEST_EVENT {"duration": 0.109008, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.107s)
FORGEL_TEST_EVENT {"duration": 0.107442, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.412s)
FORGEL_TEST_EVENT {"duration": 0.412205, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop (0.919s)
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
FORGEL_TEST_EVENT {"duration": 0.919006, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.758s)
FORGEL_TEST_EVENT {"duration": 0.757763, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.630s)
FORGEL_TEST_EVENT {"duration": 0.629574, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole (0.196s)
FORGEL_TEST_EVENT {"duration": 0.196269, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.862s)
FORGEL_TEST_EVENT {"duration": 0.861554, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.716s)
FORGEL_TEST_EVENT {"duration": 0.716151, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.799s)
FORGEL_TEST_EVENT {"duration": 0.799478, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.668s)
FORGEL_TEST_EVENT {"duration": 0.667987, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.533s)
FORGEL_TEST_EVENT {"duration": 0.533353, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.110s)
FORGEL_TEST_EVENT {"duration": 1.109762, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.203s)
FORGEL_TEST_EVENT {"duration": 1.203106, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.275s)
FORGEL_TEST_EVENT {"duration": 0.275133, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.419s)
FORGEL_TEST_EVENT {"duration": 0.419388, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.721s)
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
FORGEL_TEST_EVENT {"duration": 0.721198, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.107s)
FORGEL_TEST_EVENT {"duration": 0.107306, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.416s)
FORGEL_TEST_EVENT {"duration": 0.415614, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.408s)
FORGEL_TEST_EVENT {"duration": 0.408433, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.409s)
FORGEL_TEST_EVENT {"duration": 0.409103, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.634s)
FORGEL_TEST_EVENT {"duration": 0.633872, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.412s)
FORGEL_TEST_EVENT {"duration": 0.411906, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.628s)
FORGEL_TEST_EVENT {"duration": 0.628404, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.436s)
FORGEL_TEST_EVENT {"duration": 0.435989, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.642s)
FORGEL_TEST_EVENT {"duration": 0.641781, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (0.982s)
FORGEL_TEST_EVENT {"duration": 0.981929, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.198s)
FORGEL_TEST_EVENT {"duration": 0.198181, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095176, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017173, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.240s)
FORGEL_TEST_EVENT {"duration": 0.240223, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018106, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014888, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014103, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006892, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.008s)
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
FORGEL_TEST_EVENT {"duration": 0.007765, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018252, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014096, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014587, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012992, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014797, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014188, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013655, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014825, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007366, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008079, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013534, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.008s)
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
FORGEL_TEST_EVENT {"duration": 0.008148, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015663, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015416, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014755, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007742, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017663, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014252, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.016s)
FORGEL_TEST_EVENT {"duration": 0.01554, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014228, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
FORGEL_TEST_EVENT {"duration": 5.5e-05, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}

----------------------------------------------------------------------
Ran 479 tests in 244.546s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 479, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['bash', '-lc', "ls src/forgel && echo '---' && grep -rn 'truncat\\|\\[:.*000\\]\\|max_chars\\|MAX_.*CHARS\\|limit' src/forgel --include='*.py' | head -100"] — Locate truncation and limit logic in the engine
- search_files: truncate|truncated|MAX_OUTPUT|max_output|max_chars|[:2000]|[:4000]|[:1000]|[:800]|[:500] @ src/forgel
- search_files: truncat @ src/forgel
- search_files: _LIMIT|MAX_CHARS|max_chars|MAX_OUTPUT|_TAIL|tail @ src/forgel
- read_file: src/forgel/command_output.py
- read_file: src/forgel/coding_agent.py
- search_files: _cap_output|command_output|page_size|paging|output_page @ src/forgel
- read_file: src/forgel/context_window.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- search_files: _cap\(|MAX_OBSERVATION|MAX_ACTION_REASON|\[:\d{2,}\]|\[-\d{2,}:\] @ src/forgel
- read_file: src/forgel/task_qa.py
- read_file: src/forgel/release_train.py
- run: ['python3', '-c', "import json;lines=open('docs/program/agent/20261223163325_deliver-full-command-output-tail-include.transcript.jsonl').readlines();print(len(lines));\nfor l in lines[-6:]:\n d=json.loads(l);print(d.get('step'),d.get('type'),str(d)[:500])"] — Check earlier session progress in the transcript
- search_files: _cap|MAX_DIFF_CHARS|MAX_FILE_CHARS|truncat|tail_chars|\[-tail|_LIMIT @ src/forgel/task_review.py
- search_files: context_page|output_page|_cap\(|MAX_|truncat @ src/forgel/release_train.py
- read_file: docs/program/agent/20261223163325_deliver-full-command-output-tail-include.transcript.jsonl
- search_files: command_output|deliver-full-command-output|MAX_DIFF_CHARS|_cap @ tests
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- search_files: context_page|ContextWindow @ src/forgel
- read_file: tests/test_command_output.py
- read_file: tests/test_coding_agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/session_context.py
- read_file: src/forgel/repo_tools.py
- read_file: src/forgel/web_tools.py
- read_file: src/forgel/product.py
- read_file: src/forgel/session_context.py
- search_files: product_block|def render_block|max_chars @ src/forgel
- search_files: def _cap|MAX_READ_CHARS|PROMPT_READ_OBSERVATION|MAX_BATCH_READS|MAX_SEARCH_RESULTS|MAX_LIST_ENTRIES @ src/forgel
- read_file: src/forgel/controller.py
- read_file: src/forgel/controller.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- search_files: REVIEW_DECLARATION|def _review_observation|def _review_prompt|def _review_evidence|qa_report|qa\.get|report @ src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- search_files: report|output|write_text|MAX_|truncat|\[:|tail @ src/forgel/task_qa.py
- read_file: src/forgel/task_qa.py
- read_file: src/forgel/task_qa.py
- search_files: qa_report|qa\.get\("report"\)|failure_context|_failure|feedback|attempt_feedback|previous_report @ src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/orchestrator.py
- search_files: failure_context|failure context|qa_output|failed test|last_failure|task QA failed|failure_message @ src/forgel
- search_files: run_task_qa|TaskQAResult|result\.output|\.qa\b @ src/forgel
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/controller.py
- read_file: src/forgel/release_train.py
- search_files: def _audit_observation|_recorded_failures|failing_evidence|_failure_prompt|tail @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- search_files: _recorded_failures|_failure_entries|failing_evidence|run_results @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- search_files: _failing_results_message|failing_evidence|_recorded_failures|reinvoke @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- search_files: _failing_results_message|_recorded_failures|failing_evidence|reinvok @ tests
- search_files: output_page|page_request|page_reply|read_page @ src/forgel
- search_files: truncat|MAX_DIFF_CHARS|MAX_FILE_CHARS|MAX_QA_CHARS|_cap\(|tail|TAIL|command.output|command_output @ tests
- search_files: truncated|truncat|max_chars|MAX_DIFF_CHARS|MAX_FILE_CHARS|MAX_OBSERVATION @ tests
- search_files: def test_.*(truncat|cap|tail|page|output|limit) @ tests
- read_file: tests/test_coding_agent.py
- read_file: tests/test_task_qa.py
- read_file: tests/test_controller.py
- search_files: \[:\s*\d|\[:\w|\]\[\-|\[-\w+:|\btail\b|limit|LIMIT|truncat @ src/forgel *.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- search_files: _REVIEW_RESEARCH_ACTIONS @ src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- search_files: qa\.get\("report"\)|QA report|qa report|\.qa\.md @ src/forgel
- search_files: _review_prompt|REVIEW_PROMPT|QA-OUTPUT|qa.*output|command output|transcript|tail|review prompt @ tests/test_task_review.py
- search_files: class .*Test|def test_ @ tests/test_task_review.py
- search_files: MAX_QA_CHARS|MAX_READ_CHARS|_doc_excerpt|_workspace_tree|_trim_turn|HISTORY_TURN_CHARS @ src/forgel
- search_files: MAX_FETCH_CHARS|fetch_web\(|MAX_FETCH_BYTES|\[:limit\]|\[:\w+\] @ src/forgel/web_tools.py
- read_file: src/forgel/activity.py
- search_files: MAX_OBSERVATION_LINE|truncat|re-read the file|read_file with offset|MAX_LIST_ENTRIES|MAX_SEARCH_RESULTS|list truncated|search truncated|line truncated|fetch_web|MAX_FETCH_CHARS @ tests
- read_file: tests/test_repo_tools.py
- run: ['ls', 'tests'] — List test files to locate relevant suites
- read_file: tests/test_web_tools.py
- read_file: tests/test_session_context.py
- read_file: tests/test_task_review.py
- search_files: read_text_page|use read_file with offset|lines 1-|list_files|search_files @ tests
- read_file: tests/test_coding_agent.py
- read_file: src/forgel/web_tools.py
- read_file: src/forgel/activity.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/task_qa.py
- read_file: src/forgel/task_review.py
- read_file: tests/test_web_tools.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/agent.py
- read_file: src/forgel/planner.py
- read_file: tests/test_task_review_native.py
- search_files: REVIEW_DECLARATION|review_declaration|tool_names|declaration.names|context_page @ tests/test_task_review_native.py
- search_files: _review_prompt|review_prompt|QA verdict|Acceptance checks @ tests
- read_file: tests/test_task_review_native.py
- read_file: tests/test_task_review_native.py
- read_file: tests/test_task_review_own_change.py
- read_file: tests/test_task_review.py
- search_files: TAIL|tail|long.*output|_cap|truncat @ tests/test_release_train.py
- search_files: TAIL|tail|_cap|truncat @ tests/test_e2e_policy.py
- read_file: tests/test_release_train.py
- read_file: tests/test_context_window.py
- read_file: tests/test_release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- search_files: def _feedback_from @ src/forgel/daemon.py
- search_files: \[:|truncat|tail|limit @ src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- search_files: failure\b.*message|message.*failure|feedback @ src/forgel/tasks.py
- search_files: def _task_failure_context|failure_context|_feedback|qa_output|qa\.get\("checks"\) @ src/forgel
- search_files: respec_issue|respec issue|spec_issue @ src/forgel
- read_file: src/forgel/protocol.py
- search_files: def _transcript_tail|\[:|truncat|\[-|tail @ src/forgel/controller.py
- search_files: _transcript|\[:|truncat|tail|limit @ src/forgel/coding_agent.py
- read_file: src/forgel/controller.py
- search_files: _transcript_tail|transcript.*limit|limit=120 @ tests
- read_file: src/forgel/coding_agent.py
- search_files: truncat|\[:\d|MAX_|_cap|limit @ src/forgel/sandbox.py
- search_files: truncat|\[:\d|MAX_|_cap|tail @ src/forgel/watchdog.py
- search_files: truncat|\[:\d|MAX_|_cap @ src/forgel/orchestrator.py
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- edit_file: src/forgel/planner.py — Remove hard character cut from planner observations
- edit_file: src/forgel/session_context.py — Deliver session handoff observations whole
- edit_file: src/forgel/repo_tools.py — Return complete read_file lines including long line tails
- edit_file: src/forgel/repo_tools.py — Return the complete list_files observation
- edit_file: src/forgel/repo_tools.py — Return complete search_files observations without cuts
- edit_file: src/forgel/context_window.py — Show the tail page so a reader always sees the end of paged output
- edit_file: src/forgel/web_tools.py — Deliver fetched web page text in full
- edit_file: src/forgel/web_tools.py — Deliver DeepSeek fetch content in full
- edit_file: src/forgel/web_tools.py — Read the complete fetched page instead of a fixed byte cut
- edit_file: src/forgel/web_tools.py — Read the complete provider answer instead of a fixed byte cut
- edit_file: src/forgel/coding_agent.py — Read every requested file instead of cutting the batch
- edit_file: src/forgel/coding_agent.py — Return every search match instead of a cut list
- edit_file: src/forgel/coding_agent.py — Return the complete repository file list
- edit_file: src/forgel/controller.py — Give the controlling agent every recorded observation page by page
- edit_file: src/forgel/controller.py — Keep escalated file evidence whole in paged context
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- search_files: def artifact|def control_ref @ src/forgel/layout.py
- read_file: src/forgel/layout.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/context_window.py — Render a paged material with its tail and the way to every page
- edit_file: src/forgel/task_review.py — Import the paged context window for reviewer materials
- edit_file: src/forgel/task_review.py — Remove hard character cuts from reviewer materials
- edit_file: src/forgel/task_review.py — Keep current reference files whole for paging
- edit_file: src/forgel/task_review.py — Build paged reviewer materials including QA commands and agent output
- edit_file: src/forgel/task_review.py — Render the paged QA and agent output sections
- edit_file: src/forgel/task_review.py — Deliver reviewer materials with complete paged outputs and tails
- edit_file: src/forgel/task_review.py — Let the reviewer request any page of a long material
- edit_file: src/forgel/task_review.py — Share the reviewer's paged context window with the review loop
- edit_file: src/forgel/task_review.py — Handle a native reviewer context_page call
- edit_file: src/forgel/task_review.py — Deliver a native reviewer observation whole
- edit_file: src/forgel/task_review.py — Handle a text-path reviewer context_page request
- edit_file: src/forgel/task_review.py — Deliver text-path reviewer observations whole
- search_files: MAX_DIFF_CHARS|MAX_FILE_CHARS|MAX_QA_CHARS|_cap\( @ src/forgel/task_review.py
- search_files: MAX_BATCH_READS|MAX_LIST_ENTRIES|MAX_SEARCH_RESULTS|MAX_FETCH_CHARS|MAX_BYTES|MAX_READ_CHARS|MAX_OBSERVATION_LINE|PROMPT_READ_OBSERVATION @ src/forgel
- search_files: def _audit_with_results|def _release\(|PASS_AUDIT =|MINOR_AUDIT =|GATE_AGREE =|class .*Test @ tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: src/forgel/release_train.py
- search_files: def _audit_diff_fits|def _audit_window|context_window @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- edit_file: tests/test_task_review_native.py — Update the declared review actions for paged materials
- edit_file: tests/test_coding_agent.py — Update the test that encoded line truncation to the whole-line behaviour
- run: ['python3', '-m', 'unittest', 'tests.test_context_window', 'tests.test_task_review_native', 'tests.test_task_review'] — Check the reviewer and context paging changes
- run: ['python3', '-m', 'unittest', 'tests.test_session_context', 'tests.test_web_tools', 'tests.test_command_output'] — Check session, web tool and command output changes
- read_file: src/forgel/task_review.py
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Give the review materials window a non-colliding name
- edit_file: src/forgel/task_review.py — Use the correct materials window builder in the prompt
- edit_file: src/forgel/task_review.py — Use the correct materials window builder in the review loop
- run: ['python3', '-m', 'unittest', 'tests.test_task_review_native', 'tests.test_task_review'] — Re-run reviewer tests after fixing the helper name collision
- edit_file: src/forgel/task_review.py — Escape the literal JSON braces in the review prompt f-string
- run: ['python3', '-m', 'unittest', 'tests.test_task_review_native', 'tests.test_task_review'] — Re-run reviewer tests after escaping prompt text
- run: ['grep', '-rn', 'execute_repo_action', 'tests', '--include=*.py'] — Locate existing repo tool tests to extend
- run: ['grep', '-rn', '_review_prompt', 'tests/test_task_review.py'] — Locate prompt tests to add reviewer tail coverage
- read_file: tests/test_task_review.py
- read_file: tests/test_task_review.py
- read_file: tests/test_agent.py
- read_file: src/forgel/repo_tools.py
- read_file: src/forgel/layout.py
- read_file: src/forgel/layout.py
- edit_file: tests/test_context_window.py — Assert the rendered paged window carries the tail
- edit_file: tests/test_session_context.py — Prove the session handoff keeps a long observation whole
- edit_file: tests/test_web_tools.py — Prove a long fetched page observation reaches its tail
- read_file: tests/test_coding_agent.py
- write_file: tests/test_repo_tools.py — Test that repo inspection observations keep the tail and every match
- edit_file: tests/test_coding_agent.py — Prove read_files returns every requested file
- edit_file: tests/test_coding_agent.py — Prove coding agent search and list observations keep every entry
- read_file: tests/test_task_review_native.py
- edit_file: tests/test_task_review.py — Prove the reviewer receives long command output tails and whole observations
- edit_file: tests/test_task_review_native.py — Prove the native reviewer context_page action reaches a material tail
- edit_file: tests/test_release_train.py — Prove the release auditor sees the tail of a long failing check
- run: ['python3', '-m', 'unittest', 'tests.test_repo_tools', 'tests.test_context_window', 'tests.test_session_context', 'tests.test_web_tools', 'tests.test_task_review', 'tests.test_task_review_native'] — Run the new and affected unit tests
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent'] — Run the coding agent unit tests after output delivery changes
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence', 'tests.test_release_train.ReleaseTrainTest.test_a_pass_contradicting_a_failing_recorded_check_is_returned', 'tests.test_release_train.ReleaseTrainTest.test_an_e2e_exit_code_is_in_the_audit_context'] — Verify the new audit tail test and adjacent audit tests
- run: ['python3', '-m', 'unittest', 'tests.test_planner', 'tests.test_agent', 'tests.test_controller', 'tests.test_task_review_own_change'] — Verify planner, chat agent, controller and review own-change suites
- edit_file: tests/test_release_train.py — Match the context window's actual paging notice in the audit test
- search_files: truncat|_trim\(|\[:\d{2,}\]|\[:\w+\]|\[-\w+:\] @ src/forgel
- edit_file: src/forgel/agent.py — Keep escalated file evidence whole in the chat agent context
- edit_file: src/forgel/coding_agent.py — Deliver the complete failed search command output
- search_files: \[truncated|truncated\]|\.\.\. \[|\[truncated @ src/forgel
- search_files: MAX_BATCH_READS|MAX_LIST_ENTRIES|MAX_SEARCH_RESULTS|MAX_READ_CHARS|MAX_OBSERVATION_LINE|MAX_FETCH_CHARS|MAX_BYTES|MAX_DIFF_CHARS|MAX_FILE_CHARS|MAX_QA_CHARS @ src/forgel
- run: ['cat', 'Makefile'] — Check lint and test commands in the Makefile
- edit_file: src/forgel/coding_agent.py — Update stale observation cap constants after removing the cuts
- read_file: src/forgel/coding_agent.py
- edit_file: src/forgel/session_context.py — Remove the stale observation line limit constant
- edit_file: src/forgel/repo_tools.py — Remove the stale list entry limit constant
- edit_file: src/forgel/web_tools.py — Remove the stale fetch byte cut constant
- edit_file: src/forgel/task_review.py — Remove stale file and QA character limit constants
- edit_file: src/forgel/coding_agent.py — Remove the duplicated prompt observation constant
- run: ['python3', '-m', 'unittest', 'tests.test_release_train.ReleaseTrainTest.test_a_long_failing_check_tail_reaches_the_audit_evidence', 'tests.test_task_qa', 'tests.test_sandbox', 'tests.test_watchdog'] — Run the audit tail test and related QA, sandbox and watchdog suites
- run: ['python3', '-m', 'unittest', 'tests.test_controller_native', 'tests.test_verdict_gate', 'tests.test_specs', 'tests.test_specs_native'] — Run suites that consume paged context windows
- run: ['python3', '-m', 'unittest', 'tests.test_release_train'] — Run the release train suite after paged context rendering changes
- run: ['python3', '-m', 'unittest', 'tests.test_planner_native', 'tests.test_agent_native', 'tests.test_e2e_policy'] — Run planner/agent native suites and recorded-failure policy tests
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Compile-check the changed source and tests
- read_file: tests/test_e2e_policy.py
