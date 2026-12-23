# Agent Run: Stop cutting command output by character limit and keep full output of a failed command

- Task: `20261223163325_stop-cutting-command-output-by-character`
- Status: `done`
- Repository: `main`
- Steps: 121
- Finished: 2026-12-23T17:41:31+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The controller's `run` tool is the remaining engine command-execution path named by review; its runner-backed branch already runs through the sandbox session that carries the project store, and the local branch now passes the project store as well.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 121
- Estimated input tokens (all calls): 19366008
- Provider input/output tokens: 22589248 / 71353
- Provider cache hit/miss tokens: 22238464 / 350784
- Estimated prompt at the end: 144701 tokens
- State: not needed

## Specification (`docs/program/specs/20261223163325_stop-cutting-command-output-by-character.md`)

# Task Spec: Stop cutting command output by character limit and keep full output of a failed command

## Document Information

| Field | Value |
|-------|-------|
| Feature | Stop cutting command output by character limit and keep full output of a failed command |
| Project | — |
| Task | `20261223163325_stop-cutting-command-output-by-character` |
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

The engine runs commands for every role and returns only the leading characters of their output: runs made locally, inside the project's sandbox and through the project's test-running path each cut the output at a fixed character budget, and the captured text beyond that budget is discarded when the run ends. A long run such as a full unit-test suite therefore loses its tail — the part holding the failure summary — so the roles that read the output (independent quality check, the coding agent, the failure-context builders, the task reviewer and the release auditor) cannot see why the command failed, and the complete log no longer exists anywhere.

**Outcome:** Every command the engine runs returns its complete output; no execution path cuts captured characters down to a leading part or a trailing part. A caller receiving very long output can obtain the whole text directly or page by page, reaching any part of it including the tail, without running the command again. When a command fails — non-zero exit, stopped because it was judged hung, or refused by the sandbox — its complete output is preserved as a durable artifact that any role reading command output can open and page through. The repository test gate proves the tail is reachable on every execution path and fails if it is dropped, and no test asserts a cut output as expected behaviour.

## Product Intent

The owner's added requirement for this release: long command output must reach every role that reads it in full or paginated with access to any part of it, including the tail; the full output of a failed command is preserved as an accessible artifact; no hard character truncation exists in command output or observations; documentation must not describe truncation as normal behaviour; every other place where command output or observations are cut so the tail is unreachable even page by page must be inspected and fixed. This task delivers the execution layer that every role reads from, so no downstream role can lose the tail at the source.

## User Experience

When a long run fails, the end of its output — the summary that names the failure — is still there. The owner and every role that asks for the output can read the beginning, the middle and the end, directly or by paging through it, and the complete log of a failed command can be opened later as a preserved record instead of having been discarded when the run ended.

## Roadmap

—

## Goals

- Make every command execution path return the complete output of the command, with no leading-only or trailing-only character cut.
- Make very long output obtainable in full or page by page, including the tail, without running the command again.
- Preserve the complete output of every failed command as a durable artifact readable through the engine by the roles that read command output.
- Let the repository test gate prove the tail is reachable on every execution path, and let nothing in the suite lock in a cut.

## Non-Goals

- Rewiring how individual roles (independent quality check, coding agent, task reviewer, release auditor, failure-context builders) assemble their prompts and reports from command output — that is the consumer-facing work in the other tasks of this release.
- Sweeping cuts outside command execution — file-read previews, search and listing results, fetched web pages, repository adoption and product-block summaries.
- Documentation wording about cutting output — corrected in the later documentation task of this release; nothing here may add an automated check that reads documentation.
- Changing the bound applied to the sample of output that informs the judgement of whether a long-running command is alive; that sample is input to a decision, not output delivered to a reading role.
- Timeouts, retry counters or any other hard limit that interrupts the development loop.
- Any change to the interactive terminal client, or to the release, planning and review process.
- Running a command again to recover output that was lost; recovery by re-execution is not an acceptable substitute for delivery.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current release is replanned with every existing requirement and task unchanged; one requirement is added — remove hard character-based truncation of command output. | Owner's replan message recorded in the request (D-154). |
| — | Hard character truncation of command output is removed: the complete output reaches every reading role in full or paginated with access to any part including the tail; the full output of a failed command is preserved as an artifact available to those roles; no hard character truncation remains in command output or observations; tests verify the tail reaches audit, quality check and failure context and must not lock in truncation; documentation must not describe truncation as normal behaviour; every other place where command output or observations are cut so the tail is unreachable even page by page is inspected and fixed. | Owner's replan message, new requirement added to the replanned release (D-155). |
| — | Tail truncation of failure contexts (quality-check output, failed test output, respec issue) is removed so full text reaches prompts, and long-context tests verify the tail reaches the prompt. | Owner's earlier message, item 5d (D-080). |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by reviewing the text. | Owner's earlier messages on the rule prohibiting documentation tests (D-023, D-143). |

## Functional Requirements

- **FR-1**: Every command the engine runs — locally, inside the project sandbox, or as a test command through the project's test-running path — returns its complete captured output to the caller: no leading-only cut, no trailing cut, and no fixed character budget that drops any character.
- **FR-2**: A command that fails by exiting non-zero, a command stopped because it was judged hung, and a command the sandbox refuses to start each carry the complete captured output alongside the failure, in addition to any accompanying diagnostic text about the failure; the accompanying text never stands in the place of the command output.
- **FR-3**: No step of running a command silently discards what was captured while it ran: that captured output remains obtainable after the run, whether the command succeeded, failed or was stopped.
- **FR-4**: Very long command output is obtainable in full — directly or as pages whose concatenation is the complete text — and the caller can request any page, including the last one carrying the tail, without running the command again.
- **FR-5**: A caller shown only a shortened view of a command's output is told that more output exists and can obtain the remainder, including the tail, through the engine; the output is never presented as ended before the tail has been delivered.
- **FR-6**: When a command fails — non-zero exit, stopped because it was judged hung, or refused by the sandbox — its complete output is preserved as a durable artifact of the project that outlives the command run and the process that ran it, with no limit that hides any part of it.
- **FR-7**: The preserved artifact of a failed command is readable through the engine by every role that reads command output, in full or page by page, so the tail of the failed command is reachable from it.
- **FR-8**: Repository tests prove that the tail of a long command output is reachable through the engine's command execution on every execution path the engine offers, and that the complete output is returned, so the tests fail if any character is dropped.

## User Stories

- As the owner reading why a long command failed, I want the end of its output to be available, so that the failure summary is not lost.
- As a role that reads command output, I want the complete text of a failed command, directly or page by page and including the tail, so that I can judge the real cause instead of guessing from the first lines.

## Acceptance Criteria

- **AC-1**: A command whose output far exceeds any per-command character budget applied before holds the complete text on every execution path the engine offers, with identifying markers at the beginning, the middle and the end all present — judged by the repository test gate.
- **AC-2**: A command stopped because it was judged hung and a command the sandbox refuses to start each return the complete output captured up to that point, not only its leading part — judged by the repository test gate.
- **AC-3**: Review of the command execution paths finds no leading-only or trailing-only cut noted in delivered output, no fixed character budget applied to returned output, and no captured output discarded before the caller can reach it — judged by review.
- **AC-4**: For an output longer than one page, the last page carries the tail and all pages taken together equal the complete output, with the command not run again — judged by the repository test gate.
- **AC-5**: Review confirms a caller shown a shortened view is told that more output exists and can reach any part of it, including the tail, through the engine — judged by review.
- **AC-6**: After a failing command that produced very long output, the preserved artifact exists independently of the run and holds the complete output including the tail — judged by the repository test gate.
- **AC-7**: The preserved output of a failed command can be read through the engine far enough to reach the tail, on every execution path the engine offers — judged by the repository test gate.
- **AC-8**: Review confirms the preserved output outlives the running process, is produced for every failing command on every execution path, and is not capped in a way that hides any part of it — judged by review.
- **AC-9**: The repository tests fail when the tail of a long command output is dropped on any execution path, and assert the tail is present instead of asserting a cut result — judged by the repository test gate.
- **AC-10**: Review of the test suite finds no test that asserts a cut command output as expected behaviour — judged by review.

## Work Packages

### 1. Complete command output on every execution path
- Every command the engine runs — locally, inside the project sandbox, or as a test command through the project's test-running path — returns its complete captured output to the caller: no leading-only cut, no trailing cut, and no fixed character budget that drops any character.
- A command that fails by exiting non-zero, a command stopped because it was judged hung, and a command the sandbox refuses to start each carry the complete captured output alongside the failure, in addition to any accompanying diagnostic text about the failure; the accompanying text never stands in the place of the command output.
- No step of running a command silently discards what was captured while it ran: that captured output remains obtainable after the run, whether the command succeeded, failed or was stopped.
- A command whose output far exceeds any per-command character budget applied before holds the complete text on every execution path the engine offers, with identifying markers at the beginning, the middle and the end all present — judged by the repository test gate.
- A command stopped because it was judged hung and a command the sandbox refuses to start each return the complete output captured up to that point, not only its leading part — judged by the repository test gate.
- Review of the command execution paths finds no leading-only or trailing-only cut noted in delivered output, no fixed character budget applied to returned output, and no captured output discarded before the caller can reach it — judged by review.

### 2. Page-by-page access to very long output
- Very long command output is obtainable in full — directly or as pages whose concatenation is the complete text — and the caller can request any page, including the last one carrying the tail, without running the command again.
- A caller shown only a shortened view of a command's output is told that more output exists and can obtain the remainder, including the tail, through the engine; the output is never presented as ended before the tail has been delivered.
- For an output longer than one page, the last page carries the tail and all pages taken together equal the complete output, with the command not run again — judged by the repository test gate.
- Review confirms a caller shown a shortened view is told that more output exists and can reach any part of it, including the tail, through the engine — judged by review.

### 3. Preserved artifact of a failed command
- When a command fails — non-zero exit, stopped because it was judged hung, or refused by the sandbox — its complete output is preserved as a durable artifact of the project that outlives the command run and the process that ran it, with no limit that hides any part of it.
- The preserved artifact of a failed command is readable through the engine by every role that reads command output, in full or page by page, so the tail of the failed command is reachable from it.
- After a failing command that produced very long output, the preserved artifact exists independently of the run and holds the complete output including the tail — judged by the repository test gate.
- The preserved output of a failed command can be read through the engine far enough to reach the tail, on every execution path the engine offers — judged by the repository test gate.
- Review confirms the preserved output outlives the running process, is produced for every failing command on every execution path, and is not capped in a way that hides any part of it — judged by review.

### 4. Tests that prove the tail survives
- Repository tests prove that the tail of a long command output is reachable through the engine's command execution on every execution path the engine offers, and that the complete output is returned, so the tests fail if any character is dropped.
- The repository tests fail when the tail of a long command output is dropped on any execution path, and assert the tail is present instead of asserting a cut result — judged by the repository test gate.
- Review of the test suite finds no test that asserts a cut command output as expected behaviour — judged by review.

## End-to-end Scope

—

## Scope Boundaries

- Complete output returned for every command the engine runs: locally, inside the project sandbox, and as test commands through the project's test-running path.
- Output of a command that exits non-zero, that is stopped because it was judged hung, or that the sandbox refuses to start — complete, not a leading-only part.
- Page-by-page access to very long output so any part of it, including the final page carrying the tail, can be obtained without running the command again.
- Durability of the complete output of a failed command as an artifact that outlives the run and the process that produced it, readable through the engine by the roles that read command output.
- Repository tests that verify tail reachability on every execution path and that no longer assert a cut command output.
- Rewiring how individual roles (independent quality check, coding agent, task reviewer, release auditor, failure-context builders) assemble their prompts and reports from command output — that is the consumer-facing work in the other tasks of this release.
- Sweeping cuts outside command execution — file-read previews, search and listing results, fetched web pages, repository adoption and product-block summaries.
- Documentation wording about cutting output — corrected in the later documentation task of this release; nothing here may add an automated check that reads documentation.
- Changing the bound applied to the sample of output that informs the judgement of whether a long-running command is alive; that sample is input to a decision, not output delivered to a reading role.
- Timeouts, retry counters or any other hard limit that interrupts the development loop.
- Any change to the interactive terminal client, or to the release, planning and review process.
- Running a command again to recover output that was lost; recovery by re-execution is not an acceptable substitute for delivery.

## Risks

- Removing the character limit can make very large output reach a model's context; it must be resolved by paging and preserved artifacts, never by reintroducing a hidden character cut.
- Existing tests currently assert the cut behaviour (a long sandbox run reported as cut, a very long local run reported as cut, a command output beyond its bound reported as cut); they must be rewritten to assert the complete output and the tail, not weakened or deleted.
- Captured output is currently bounded and discarded once the run ends; preserving the output of failed commands durably needs a size and cleanup policy, or stored data grows without bound.
- If the preserved artifact is written but not reachable through the engine, roles still see only what their own builders place in their prompts, and the owner's requirement about the tail reaching audit, quality check and failure context would still fail in the release-level real run.
- The requirement covers command output, while any shortened text a role derives from a command is delivered by the other tasks of this release; a partial delivery across those tasks could leave one role reading a cut text.
- Documentation still describes cutting as normal until the later documentation task of this release republishes it, so review of this task must not treat that text as evidence about this change.
- A reviewer may read the bounded sample used by the liveness judgement as a surviving cut; the assumption that it is a judgement input must be understood, and the complete output must stay reachable through the delivery path.

## Open Questions

- None.

## Assumptions

- The bounded sample of a running command's output that informs the judgement of whether it is still alive stays as it is: it is input to that judgement, not output delivered to a reading role, and the complete output is still delivered to callers and preserved on failure.
- Paging may build on how the engine already gives roles access to oversized material, and preserved artifacts may live where the project already keeps its generated records, so no new storage subsystem is needed; page size, placement and retention are implementation choices.
- The diagnostic detail a stopped or refused command carries about itself is not command output; the command output carried with it is still complete.
- Every role that reads command output already has a way to ask the engine for it, so making the complete output and its preserved artifact reachable at the execution layer is enough for the later tasks to deliver the tail to the audit, quality check and failure context.
- The recorded owner decisions settle every policy question this task touches; no owner question was needed and none is asked.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/prompts.md

## Revision History

- 1.0.0 — initial specification for the execution-layer task of the added requirement on removing hard character truncation of command output (D-154, D-155).
- 1.1.0 — requirements and acceptance grouped into four cohesive work packages of at most four acceptance criteria each; implementation wording removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — every work package given a title; indices kept as whole numbers with each index appearing once.
- 1.3.0 — reworded a risk that used implementation vocabulary.


## Summary

Wired the project's `CommandOutputStore` into the controlling agent's `run` tool (`src/forgel/controller.py`, `_tool_observation`), so a failing command executed there — including a failing test command wrapped by the test wrapper — now preserves its complete captured output as a durable project artifact, matching the local, sandbox, coding-agent, task-QA and repository-initialisation paths. Added `test_a_failed_controller_run_keeps_its_complete_output` in `tests/test_controller.py`, which runs a real failing test command through the controller's `run` tool with output far exceeding one page, asserts the complete output with beginning, middle and tail markers is returned, and asserts the preserved artifact exists and holds the complete text including the tail. Ran `tests.test_controller`, `tests.test_command_output`, `tests.test_watchdog`, `tests.test_sandbox`, `tests.test_task_qa`, `tests.test_coding_agent`, `tests.test_repo_init` and `tests.test_adopt` (243 tests) — all pass.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/adopt.py`
- `src/forgel/coding_agent.py`
- `src/forgel/command_output.py`
- `src/forgel/controller.py`
- `src/forgel/orchestrator.py`
- `src/forgel/repo_init.py`
- `src/forgel/sandbox.py`
- `src/forgel/task_qa.py`
- `src/forgel/watchdog.py`
- `tests/test_coding_agent.py`
- `tests/test_command_output.py`
- `tests/test_controller.py`
- `tests/test_sandbox.py`
- `tests/test_task_qa.py`
- `tests/test_watchdog.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_coding_agent", "tests.test_watchdog", "tests.test_sandbox", "-q"]` → exit 0
- `["tail", "-5", "docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_output", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_command_output", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary", "tests.test_repo_init", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live", "tests.test_qa_env_command", "tests.test_activity_stream", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_repo_init", "tests.test_adopt", "tests.test_repo_create", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_repo_init", "tests.test_adopt"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent", "tests.test_repo_init", "tests.test_adopt", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_repo_init", "tests.test_adopt"]` → exit 0

## Final Test Output

```
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016482, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.197s)
FORGEL_TEST_EVENT {"duration": 0.197164, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.017s)
FORGEL_TEST_EVENT {"duration": 0.017021, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014224, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.013s)
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
FORGEL_TEST_EVENT {"duration": 0.01321, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007872, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008002, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018333, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013521, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012903, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012477, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.013s)
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.013179, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012757, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013144, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013584, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007347, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006995, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012818, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.007s)
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
FORGEL_TEST_EVENT {"duration": 0.007367, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013922, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.014s)
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
FORGEL_TEST_EVENT {"duration": 0.013694, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.015s)
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
FORGEL_TEST_EVENT {"duration": 0.014674, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008196, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016645, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012716, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013514, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013584, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
FORGEL_TEST_EVENT {"duration": 5.9e-05, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
running tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error (0.000s)
FORGEL_TEST_EVENT {"duration": 7.4e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_start"}
running tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output
passed tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output (0.000s)
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_start"}
running tests.test_command_output.PagingTest.test_an_empty_output_is_one_page
passed tests.test_command_output.PagingTest.test_an_empty_output_is_one_page (0.000s)
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_finish"}
running tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output (0.000s)
FORGEL_TEST_EVENT {"duration": 4.6e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_finish"}
running tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail
passed tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001408, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002995, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000302, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001373, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page
passed tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001806, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts
passed tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001658, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000274, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000798, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
FORGEL_TEST_EVENT {"duration": 4.1e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000207, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000208, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.173s)
FORGEL_TEST_EVENT {"duration": 0.173226, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.178s)
FORGEL_TEST_EVENT {"duration": 0.177986, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
FORGEL_TEST_EVENT {"duration": 0.000708, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
FORGEL_TEST_EVENT {"duration": 0.000193, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000327, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000233, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.271s)
FORGEL_TEST_EVENT {"duration": 0.270802, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.498s)
FORGEL_TEST_EVENT {"duration": 0.498062, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.736s)
FORGEL_TEST_EVENT {"duration": 0.736425, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact
passed tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094966, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.093s)
FORGEL_TEST_EVENT {"duration": 0.092707, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.416s)
FORGEL_TEST_EVENT {"duration": 0.416035, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop (0.925s)
FORGEL_TEST_EVENT {"duration": 0.925106, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.759s)
FORGEL_TEST_EVENT {"duration": 0.758708, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.632s)
FORGEL_TEST_EVENT {"duration": 0.631818, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole (0.188s)
FORGEL_TEST_EVENT {"duration": 0.187618, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.860s)
FORGEL_TEST_EVENT {"duration": 0.859726, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.711s)
FORGEL_TEST_EVENT {"duration": 0.710859, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.814s)
FORGEL_TEST_EVENT {"duration": 0.813609, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.674s)
FORGEL_TEST_EVENT {"duration": 0.673592, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.520s)
FORGEL_TEST_EVENT {"duration": 0.519587, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.103s)
FORGEL_TEST_EVENT {"duration": 1.102743, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.200s)
FORGEL_TEST_EVENT {"duration": 1.199599, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.277s)
FORGEL_TEST_EVENT {"duration": 0.276529, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.413s)
FORGEL_TEST_EVENT {"duration": 0.413198, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.641s)
FORGEL_TEST_EVENT {"duration": 0.640684, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093292, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.418s)
FORGEL_TEST_EVENT {"duration": 0.418307, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.407s)
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
FORGEL_TEST_EVENT {"duration": 0.40672, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.409s)
FORGEL_TEST_EVENT {"duration": 0.409138, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.625s)
FORGEL_TEST_EVENT {"duration": 0.624647, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.407s)
FORGEL_TEST_EVENT {"duration": 0.407397, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.622s)
FORGEL_TEST_EVENT {"duration": 0.621825, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.431s)
FORGEL_TEST_EVENT {"duration": 0.43136, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.637s)
FORGEL_TEST_EVENT {"duration": 0.637218, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (0.995s)
FORGEL_TEST_EVENT {"duration": 0.994878, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.176s)
FORGEL_TEST_EVENT {"duration": 0.1758, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.087s)
FORGEL_TEST_EVENT {"duration": 0.087133, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected (0.001s)
running tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path
FORGEL_TEST_EVENT {"duration": 0.000946, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001185, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_finish"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_start"}
passed tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000821, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_start"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded
passed tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded (0.000s)
running tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others
FORGEL_TEST_EVENT {"duration": 0.000479, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others (0.000s)
running tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required
FORGEL_TEST_EVENT {"duration": 0.000338, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000287, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker
passed tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker (0.001s)
running tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced
FORGEL_TEST_EVENT {"duration": 0.001046, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000284, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_finish"}
running tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_start"}
passed tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000317, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_start"}
running tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported
passed tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000285, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00064, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096297, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code
FORGEL_TEST_EVENT {"duration": 0.000898, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container
FORGEL_TEST_EVENT {"duration": 0.000576, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container (0.001s)
running tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call
FORGEL_TEST_EVENT {"duration": 0.000695, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call (0.001s)
running tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic
FORGEL_TEST_EVENT {"duration": 0.001099, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic (0.002s)
running tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected
FORGEL_TEST_EVENT {"duration": 0.001954, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000586, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository
passed tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000647, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000278, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container
passed tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000603, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly (0.001s)
running tests.test_sandbox.SessionTest.test_read_only_can_be_disabled
FORGEL_TEST_EVENT {"duration": 0.000667, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_read_only_can_be_disabled (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000553, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands
passed tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands (0.001s)
running tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only
FORGEL_TEST_EVENT {"duration": 0.000656, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only (0.001s)
running tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit
FORGEL_TEST_EVENT {"duration": 0.001022, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit (0.001s)
running tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository
FORGEL_TEST_EVENT {"duration": 0.000548, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000446, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output (1.872s)
FORGEL_TEST_EVENT {"duration": 1.871551, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure (0.136s)
FORGEL_TEST_EVENT {"duration": 0.135638, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task
passed tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task (0.141s)
FORGEL_TEST_EVENT {"duration": 0.14144, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa
passed tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa (0.142s)
FORGEL_TEST_EVENT {"duration": 0.141774, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole
passed tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole (0.150s)
FORGEL_TEST_EVENT {"duration": 0.149682, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails
passed tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014738, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository (0.198s)
FORGEL_TEST_EVENT {"duration": 0.197847, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder
passed tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder (0.148s)
FORGEL_TEST_EVENT {"duration": 0.148433, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure
passed tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014592, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011292, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output (0.144s)
FORGEL_TEST_EVENT {"duration": 0.143901, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment
passed tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment (0.141s)
FORGEL_TEST_EVENT {"duration": 0.14109, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks (0.144s)
FORGEL_TEST_EVENT {"duration": 0.14424, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run
passed tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run (0.196s)
FORGEL_TEST_EVENT {"duration": 0.195885, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository (0.146s)
FORGEL_TEST_EVENT {"duration": 0.146379, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_executed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_executed (0.154s)
FORGEL_TEST_EVENT {"duration": 0.15442, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback (0.147s)
FORGEL_TEST_EVENT {"duration": 0.14735, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green
passed tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green (0.015s)
running tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code
FORGEL_TEST_EVENT {"duration": 0.014947, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code (0.081s)
FORGEL_TEST_EVENT {"duration": 0.080975, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped
passed tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012805, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole (0.456s)
FORGEL_TEST_EVENT {"duration": 0.455827, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project (0.368s)
FORGEL_TEST_EVENT {"duration": 0.368435, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_finish"}
running tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001092, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_finish"}
running tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite (0.194s)
FORGEL_TEST_EVENT {"duration": 0.193769, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_finish"}
running tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted (0.093s)
FORGEL_TEST_EVENT {"duration": 0.092949, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command
passed tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command (0.092s)
FORGEL_TEST_EVENT {"duration": 0.092391, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written
passed tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written (0.001s)
running tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list
FORGEL_TEST_EVENT {"duration": 0.001046, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000597, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted (0.286s)
FORGEL_TEST_EVENT {"duration": 0.286036, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_add_repository_records_dependencies
passed tests.test_adopt.AdoptTest.test_add_repository_records_dependencies (0.767s)
FORGEL_TEST_EVENT {"duration": 0.76673, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths (0.265s)
FORGEL_TEST_EVENT {"duration": 0.265043, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place
passed tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place (0.271s)
FORGEL_TEST_EVENT {"duration": 0.27094, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent
passed tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent (0.227s)
FORGEL_TEST_EVENT {"duration": 0.226745, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback
passed tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback (0.720s)
FORGEL_TEST_EVENT {"duration": 0.720091, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006215, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared
passed tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared (0.547s)
FORGEL_TEST_EVENT {"duration": 0.546915, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected
passed tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected (0.414s)
FORGEL_TEST_EVENT {"duration": 0.414365, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back (0.778s)
FORGEL_TEST_EVENT {"duration": 0.778133, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_local_environment_content_is_refused
passed tests.test_adopt.AdoptTest.test_local_environment_content_is_refused (0.065s)
FORGEL_TEST_EVENT {"duration": 0.065295, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin (0.240s)
FORGEL_TEST_EVENT {"duration": 0.240315, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent
passed tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent (0.234s)
FORGEL_TEST_EVENT {"duration": 0.233881, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos
passed tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos (0.416s)
FORGEL_TEST_EVENT {"duration": 0.41616, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder (0.263s)
FORGEL_TEST_EVENT {"duration": 0.262613, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.243801, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent (0.244s)
running tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository
passed tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository (0.519s)
FORGEL_TEST_EVENT {"duration": 0.518648, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories
passed tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065921, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_finish"}

----------------------------------------------------------------------
Ran 156 tests in 29.690s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 156, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: run_command|_tool_observation|CommandOutputStore @ src/forgel/controller.py — Locate the controlling agent's run tool output path
- search_files: run_command\( @ src/forgel — Check every run_command call site for the store
- read_file: src/forgel/controller.py — Read `_tool_observation` and its run command path
- read_file: src/forgel/controller.py — Read first `_tool_observation` call site
- read_file: src/forgel/controller.py — Read second `_tool_observation` call site
- search_files: CommandOutputStore @ src/forgel — See how the store is constructed and passed elsewhere
- search_files: _tool_observation\(|runner= @ src/forgel/controller.py — Find where the controller runner is created
- read_file: src/forgel/command_output.py — Read the store API to wire it correctly
- read_file: src/forgel/controller.py — Read imports at top of controller.py
- search_files: runner @ src/forgel/controller.py — Trace the runner used by the controller and its command paths
- search_files: ^def |^class  @ src/forgel/controller.py — Find the controller entry points and options
- read_file: src/forgel/controller.py — Read controller driver signature around runner default
- search_files: controller\.decide\(|runner= @ src/forgel — Find what runner the controller receives and whether it preserves output
- read_file: src/forgel/coding_agent.py — Inspect runner passed to controller.decide
- search_files: class Sandbox|def run_test|def run\( @ src/forgel/sandbox.py — Confirm the runner interface a sandbox session offers
- edit_file: src/forgel/controller.py — Import the command output store in the controller
- edit_file: src/forgel/controller.py — Preserve the complete output of a failed command run by the controller's run tool
- search_files: _tool_observation|"action": "run" @ tests — Find existing controller run-tool tests
- search_files: def test_.*tool|class .*Test @ tests/test_controller.py — Find test class names in controller tests
- read_file: tests/test_controller.py — Read the existing run tool test for style and setup
- read_file: tests/test_test_progress.py — Read the other _tool_observation test for expected calls
- read_file: tests/test_controller.py — Read test setup helpers in controller tests
- search_files: repo_path|_tool_observation @ tests/test_controller.py — See how tests find the project repo
- read_file: tests/test_controller.py — Read the existing run action test near line 712
- search_files: def repo_path|repo_id @ src/forgel/layout.py — Understand repo_path resolution for test fixture
- read_file: tests/test_command_output.py — Review the new command output tests for helpers I can match
- read_file: src/forgel/controller.py — Read allowed read-only commands for the controller run tool
- search_files: PAGE_CHARS =|def wrap_local|def is_test_command|def _unittest_cli|adapter @ src/forgel — Check page size and test wrapper behavior for the test
- read_file: src/forgel/test_wrapper.py — Read test wrapper entry points
- read_file: src/forgel/test_wrapper.py — Read the wrapper runner to see if raw environment output is preserved
- read_file: src/forgel/test_wrapper.py — Read the unittest adapter details
- search_files: stderr|stdout|PIPE|os\.write @ src/forgel/test_wrapper.py — Check how the wrapper forwards raw child output
- read_file: src/forgel/test_wrapper.py — Read wrapper run loop to know what output is emitted
- search_files: def unittest_arguments|def _unit_fixture @ src/forgel/test_wrapper.py — Check argument handling for the wrapped unittest command
- read_file: src/forgel/test_wrapper.py — Read rest of the unittest runner source
- read_file: src/forgel/layout.py — Check repo_path resolution in a legacy project layout
- read_file: src/forgel/watchdog.py — Check run_command capture and preserve behavior
- search_files: subprocess\.run\(|Popen\( @ src/forgel — Check for command execution paths not going through watchdog with the store
- read_file: src/forgel/coding_agent.py — Check the remaining subprocess run in coding agent
- read_file: src/forgel/coding_agent.py — Check the other subprocess run in coding agent
- read_file: src/forgel/agent.py — Check the subprocess run in agent.py
- search_files: def write_text @ src/forgel/artifacts.py — Confirm write_text creates parent directories
- read_file: src/forgel/artifacts.py — Read write_text implementation
- read_file: src/forgel/test_wrapper.py — Read is_test_command and wrap_local
- edit_file: tests/test_controller.py — Add a test proving the controller run tool preserves failed command output to the tail
- run: ['python3', '-m', 'unittest', 'tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output', '-v'] — Run the new controller preserve test
- run: ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_command_output', 'tests.test_watchdog', 'tests.test_sandbox', 'tests.test_task_qa', 'tests.test_coding_agent', 'tests.test_repo_init', 'tests.test_adopt', '-q'] — Run the affected test modules after wiring the controller store
