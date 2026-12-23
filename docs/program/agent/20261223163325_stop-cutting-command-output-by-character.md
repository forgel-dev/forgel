# Agent Run: Stop cutting command output by character limit and keep full output of a failed command

- Task: `20261223163325_stop-cutting-command-output-by-character`
- Status: `done`
- Repository: `main`
- Steps: 90
- Finished: 2026-12-23T16:56:03+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Preserved failed-command outputs live with the project's other generated records (docs/program/command-output, following the configured control path) and are pruned to the newest 200 per project as a retention policy; nothing inside a preserved artifact is cut.
- Paging reuses the existing context-window page size; pages are numbered from 1, their concatenation is the complete output, and the last page carries the tail.
- The bounded sample of a running command's output used by the liveness judge stays at its existing bound because it is input to that judgement, not delivered output; the complete output is still returned and preserved.
- Rewiring how individual roles (independent quality check, coding agent prompt, reviewer, auditor, failure-context builders) assemble prompts and reports from command output stays out of scope; they now read complete output through the execution layer, and the preserved artifact is reachable through the engine's CommandOutputStore.
- Documentation wording about cutting output was left untouched, as the later documentation task of this release corrects it; no automated check reads documentation.

## Test Removals

- tests/test_watchdog.py::WatchedCommandTest::test_a_long_output_is_bounded_and_marked: replaced -> tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole (sibling tests added for the preserved artifact and for a judge-stopped command)
- tests/test_sandbox.py::SessionTest::test_a_long_output_is_marked_and_the_same_on_every_call: replaced -> tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call (with new tests for a failed setup command, a preserved failed sandbox command and a sandbox refusing to start)
- tests/test_coding_agent.py::CodingAgentTest::test_a_command_output_beyond_its_bound_says_so: replaced -> tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole and test_a_failed_command_keeps_its_complete_output_in_the_project

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 90
- Estimated input tokens (all calls): 16409856
- Provider input/output tokens: 19428184 / 61162
- Provider cache hit/miss tokens: 19171968 / 256216
- Estimated prompt at the end: 261526 tokens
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

Removed the hard character truncation from command output in the execution layer, made very long output pageable, and preserved the complete output of failed commands as durable project artifacts.

Execution layer changes:
- New `src/forgel/command_output.py`: page helpers over the existing context-window paging (`page_count`, `page`, `render_page` — 1-based pages whose concatenation is the complete text, last page carries the tail, a rendered page names the total and the pages still to read) and `CommandOutputStore` (writes the complete output of a failed command into the project's control records under `docs/program/command-output`, reads it whole or page by page, keeps the newest 200 artifacts).
- `watchdog.py`: `_Capture` now keeps every captured character for the caller (the liveness judge keeps its own bounded sample, unchanged), and `run_command`/`watch_process` accept a `CommandOutputStore` that preserves the complete captured output whenever the command fails — non-zero exit, judge-stopped (137), or judge-unavailable stop — before the temporary log is removed.
- `sandbox.py`: dropped `_cap`/`MAX_OUTPUT` so sandbox command, setup and test runs return complete output; failure diagnostics of docker checks, image builds and container start are no longer sliced; sessions carry the project's store so failed sandbox commands (exec, setup, build, refused start) are preserved.
- `task_qa.py`, `coding_agent.py`, `orchestrator.py`, `repo_init.py`, `adopt.py`: every command path (local, sandbox, QA test-running, project QA e2e, repository setup) passes the project store; removed the trailing cut of setup output and the dead `MAX_OUTPUT` budgets.
- `coding_agent.py`: the shortened progress line of a failed step now names the complete text's location (transcript via `recall`), so a shortened view says where the rest is.

Tests: rewrote the three tests that asserted a cut output as expected behaviour into tests that assert the complete output with begin/middle/tail markers; added tests proving the tail survives and the preserved artifact is reachable to the tail on the local, sandbox, coding-agent and QA test paths, plus paging/artifact tests in the new `tests/test_command_output.py`. No documentation was edited and no test that reads documentation was added.

Verified with: tests.test_command_output, tests.test_watchdog, tests.test_sandbox, tests.test_task_qa, tests.test_coding_agent, tests.test_repo_init, tests.test_adopt, tests.test_live, tests.test_activity_stream, tests.test_qa_env_command, tests.test_repo_create, and `python3 -m compileall -q -x templates src tests` — all green.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/adopt.py`
- `src/forgel/coding_agent.py`
- `src/forgel/command_output.py`
- `src/forgel/orchestrator.py`
- `src/forgel/repo_init.py`
- `src/forgel/sandbox.py`
- `src/forgel/task_qa.py`
- `src/forgel/watchdog.py`
- `tests/test_coding_agent.py`
- `tests/test_command_output.py`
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

## Final Test Output

```
running tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000178, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000103, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.5e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error (0.000s)
running tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output
passed tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output (0.000s)
running tests.test_command_output.PagingTest.test_an_empty_output_is_one_page
passed tests.test_command_output.PagingTest.test_an_empty_output_is_one_page (0.000s)
running tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output
passed tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output (0.000s)
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_finish"}
running tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail
passed tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output (0.003s)
running tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest
FORGEL_TEST_EVENT {"duration": 0.002902, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest (0.004s)
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records
FORGEL_TEST_EVENT {"duration": 0.003514, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it
FORGEL_TEST_EVENT {"duration": 0.000345, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it (0.002s)
running tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page
FORGEL_TEST_EVENT {"duration": 0.001523, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001822, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts
passed tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001836, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000337, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
FORGEL_TEST_EVENT {"duration": 0.000967, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000195, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000296, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.172s)
FORGEL_TEST_EVENT {"duration": 0.171666, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.186s)
FORGEL_TEST_EVENT {"duration": 0.185746, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
FORGEL_TEST_EVENT {"duration": 0.001199, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.1e-05, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
FORGEL_TEST_EVENT {"duration": 0.00029, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000743, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000342, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.245s)
FORGEL_TEST_EVENT {"duration": 0.244647, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.492s)
FORGEL_TEST_EVENT {"duration": 0.492447, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.740s)
FORGEL_TEST_EVENT {"duration": 0.73951, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact (0.096s)
FORGEL_TEST_EVENT {"duration": 0.095968, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.098s)
FORGEL_TEST_EVENT {"duration": 0.097784, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.417s)
FORGEL_TEST_EVENT {"duration": 0.416984, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop (0.924s)
FORGEL_TEST_EVENT {"duration": 0.923539, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.750s)
FORGEL_TEST_EVENT {"duration": 0.750447, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.627s)
FORGEL_TEST_EVENT {"duration": 0.627218, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole (0.184s)
FORGEL_TEST_EVENT {"duration": 0.183924, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.684s)
FORGEL_TEST_EVENT {"duration": 0.683845, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.702s)
FORGEL_TEST_EVENT {"duration": 0.702062, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.610s)
FORGEL_TEST_EVENT {"duration": 0.609825, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.661s)
FORGEL_TEST_EVENT {"duration": 0.661281, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.420s)
FORGEL_TEST_EVENT {"duration": 0.419809, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.087s)
FORGEL_TEST_EVENT {"duration": 1.087265, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.201s)
FORGEL_TEST_EVENT {"duration": 1.201212, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.249s)
FORGEL_TEST_EVENT {"duration": 0.248825, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.418s)
FORGEL_TEST_EVENT {"duration": 0.417503, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.640s)
FORGEL_TEST_EVENT {"duration": 0.640199, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.089s)
FORGEL_TEST_EVENT {"duration": 0.088893, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.413s)
FORGEL_TEST_EVENT {"duration": 0.413166, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.413s)
FORGEL_TEST_EVENT {"duration": 0.413487, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.404s)
FORGEL_TEST_EVENT {"duration": 0.40353, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.621s)
FORGEL_TEST_EVENT {"duration": 0.621382, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.404s)
FORGEL_TEST_EVENT {"duration": 0.403582, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.633s)
FORGEL_TEST_EVENT {"duration": 0.632761, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.437s)
FORGEL_TEST_EVENT {"duration": 0.437128, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.620s)
FORGEL_TEST_EVENT {"duration": 0.620482, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (0.973s)
FORGEL_TEST_EVENT {"duration": 0.97334, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.174s)
FORGEL_TEST_EVENT {"duration": 0.17382, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.090s)
FORGEL_TEST_EVENT {"duration": 0.090419, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected (0.001s)
running tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path
FORGEL_TEST_EVENT {"duration": 0.000994, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001607, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_start"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home
passed tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home (0.001s)
running tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded
FORGEL_TEST_EVENT {"duration": 0.000855, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_start"}
passed tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded (0.000s)
running tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others
FORGEL_TEST_EVENT {"duration": 0.000489, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000464, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required
passed tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000415, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker
passed tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001223, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_finish"}
running tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000367, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_start"}
running tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported
passed tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000379, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_start"}
running tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported
passed tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000297, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000669, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093189, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code
FORGEL_TEST_EVENT {"duration": 0.001026, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container
FORGEL_TEST_EVENT {"duration": 0.000795, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container (0.001s)
running tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call
FORGEL_TEST_EVENT {"duration": 0.000668, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call (0.001s)
running tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic
FORGEL_TEST_EVENT {"duration": 0.001169, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002295, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000614, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository
passed tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000681, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled
passed tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000297, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000679, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000603, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_read_only_can_be_disabled
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_read_only_can_be_disabled (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000628, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000641, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only
passed tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001046, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit
passed tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000629, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository
passed tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000484, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output (2.075s)
FORGEL_TEST_EVENT {"duration": 2.075235, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure
passed tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure (0.153s)
FORGEL_TEST_EVENT {"duration": 0.152621, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task
passed tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task (0.147s)
FORGEL_TEST_EVENT {"duration": 0.14748, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa (0.149s)
FORGEL_TEST_EVENT {"duration": 0.149422, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole
passed tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole (0.198s)
FORGEL_TEST_EVENT {"duration": 0.197739, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016113, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository
passed tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository (0.198s)
FORGEL_TEST_EVENT {"duration": 0.198376, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder
passed tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder (0.149s)
FORGEL_TEST_EVENT {"duration": 0.148883, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure
passed tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure (0.014s)
running tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks
FORGEL_TEST_EVENT {"duration": 0.014126, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013266, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output
FORGEL_TEST_EVENT {"duration": 0.144697, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_finish"}
passed tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output (0.145s)
running tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment (0.192s)
FORGEL_TEST_EVENT {"duration": 0.191669, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks (0.196s)
FORGEL_TEST_EVENT {"duration": 0.196117, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run (0.260s)
FORGEL_TEST_EVENT {"duration": 0.260309, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository
passed tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository (0.145s)
FORGEL_TEST_EVENT {"duration": 0.145147, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_executed
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_executed (0.142s)
FORGEL_TEST_EVENT {"duration": 0.1418, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback (0.144s)
FORGEL_TEST_EVENT {"duration": 0.144302, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green (0.014s)
FORGEL_TEST_EVENT {"duration": 0.01409, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code
passed tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085961, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013834, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole (0.483s)
FORGEL_TEST_EVENT {"duration": 0.483101, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project (0.381s)
FORGEL_TEST_EVENT {"duration": 0.380542, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_finish"}
running tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001212, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite
passed tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite (0.189s)
FORGEL_TEST_EVENT {"duration": 0.188923, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted
passed tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096472, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command
passed tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command (0.097s)
FORGEL_TEST_EVENT {"duration": 0.096776, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written
passed tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written (0.001s)
running tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list
FORGEL_TEST_EVENT {"duration": 0.001018, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000528, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted (0.294s)
FORGEL_TEST_EVENT {"duration": 0.293836, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_add_repository_records_dependencies
passed tests.test_adopt.AdoptTest.test_add_repository_records_dependencies (0.896s)
FORGEL_TEST_EVENT {"duration": 0.895582, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths
passed tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths (0.327s)
FORGEL_TEST_EVENT {"duration": 0.326903, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place
passed tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place (0.297s)
FORGEL_TEST_EVENT {"duration": 0.297177, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent
passed tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent (0.244s)
FORGEL_TEST_EVENT {"duration": 0.243744, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback
passed tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback (0.850s)
FORGEL_TEST_EVENT {"duration": 0.850058, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created
passed tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006956, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared
passed tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared (0.619s)
FORGEL_TEST_EVENT {"duration": 0.618833, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected
passed tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected (0.479s)
FORGEL_TEST_EVENT {"duration": 0.47949, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back (0.784s)
FORGEL_TEST_EVENT {"duration": 0.784054, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_local_environment_content_is_refused
passed tests.test_adopt.AdoptTest.test_local_environment_content_is_refused (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063873, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin (0.257s)
FORGEL_TEST_EVENT {"duration": 0.257302, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent
passed tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent (0.282s)
FORGEL_TEST_EVENT {"duration": 0.281805, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos
passed tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos (0.483s)
FORGEL_TEST_EVENT {"duration": 0.483464, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder (0.307s)
FORGEL_TEST_EVENT {"duration": 0.307065, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent
passed tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent (0.277s)
FORGEL_TEST_EVENT {"duration": 0.27714, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository
passed tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository (0.682s)
FORGEL_TEST_EVENT {"duration": 0.681845, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories
passed tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories (0.097s)
FORGEL_TEST_EVENT {"duration": 0.097039, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_finish"}

----------------------------------------------------------------------
Ran 128 tests in 29.963s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 128, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- bash: ls -la docs/program/agent/ | tail -20; wc -l docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl 2>/dev/null — check whether an earlier session already recorded progress for this task
- search_files: MAX_OUTPUT|truncate|\[:\s*\d+\]|max_chars|OUTPUT_LIMIT @ src/forgel
- read_file: src/forgel/sandbox.py
- search_files: def run_command|def run_shell|def _run|subprocess\.run|Popen @ src/forgel
- read_file: src/forgel/sandbox.py
- search_files: _cap\(|MAX_OUTPUT @ src/forgel
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/context_window.py
- read_file: src/forgel/watchdog.py
- search_files: MAX_LOG_BYTES|EVIDENCE_TAIL|def _read_output|log\.unlink|remove\(\) @ src/forgel/watchdog.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/task_qa.py
- read_file: src/forgel/task_qa.py
- search_files: MAX_OUTPUT|\[-?MAX|_cap\( @ src/forgel/task_qa.py
- search_files: truncat|\.\.\. \[|\[MAX_OUTPUT|\[-MAX_OUTPUT|MAX_OUTPUT @ tests
- read_file: tests/test_watchdog.py
- read_file: tests/test_sandbox.py
- read_file: tests/test_coding_agent.py
- search_files: _cap_output|MAX_OBSERVATION|PROMPT_READ_OBSERVATION @ src/forgel/coding_agent.py
- search_files: output_caps|_cap_output|MAX_OUTPUT @ tests
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent', 'tests.test_watchdog', 'tests.test_sandbox', '-q'] — see which command-output tests currently pass or fail before changing anything
- run: ['tail', '-5', 'docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl'] — check whether this task's transcript already contains earlier work
- read_file: src/forgel/artifacts.py
- read_file: src/forgel/layout.py
- search_files: context_page @ src/forgel
- read_file: src/forgel/activity.py
- search_files: def _recall|def _step_index|\"recall\"|transcript @ src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/repo_init.py
- read_file: src/forgel/task_qa.py
- read_file: src/forgel/orchestrator.py
- read_file: src/forgel/orchestrator.py
- read_file: src/forgel/test_wrapper.py
- read_file: tests/test_sandbox.py
- search_files: MAX_LOG_BYTES|watch_process\(|MAX_OUTPUT @ tests
- run: ['ls', 'tests'] — list the test modules to see where task QA and command-output tests live
- read_file: tests/test_watchdog.py
- search_files: _run_local|_run_sandbox|def test_ @ tests/test_task_qa.py
- read_file: tests/test_task_qa.py
- read_file: tests/test_task_qa.py
- search_files: _run_watched\( @ src/forgel/orchestrator.py
- search_files: watch_process\(|^import |^from  @ src/forgel/watchdog.py
- read_file: src/forgel/repo_init.py
- search_files: class .*Setup|def __init__|layout @ src/forgel/repo_init.py
- read_file: src/forgel/repo_init.py
- search_files: RepoInitAgent\( @ src/forgel
- read_file: src/forgel/adopt.py
- search_files: _init_test_commands\( @ src/forgel/adopt.py
- read_file: src/forgel/adopt.py
- search_files: \[-\d|\[:\s*\d{2,}|\[:\s*\w+\]|limit.*chars|char.*limit @ src/forgel
- read_file: src/forgel/dependencies.py
- read_file: src/forgel/dependencies.py
- write_file: src/forgel/command_output.py — add the paging and preserved-artifact module for command output
- edit_file: src/forgel/command_output.py — drop an unused parameter from the preserve call
- edit_file: src/forgel/watchdog.py — keep the complete captured output instead of cutting it at a character budget
- edit_file: src/forgel/watchdog.py — thread the preserved-output store through the watched command path
- edit_file: src/forgel/watchdog.py — fix the preservation helper to only keep the artifact and return nothing
- read_file: src/forgel/watchdog.py
- edit_file: src/forgel/watchdog.py — preserve the complete output when the judge stops a command as unavailable
- edit_file: src/forgel/watchdog.py — preserve the complete output when the judge stops a hung command or the command exits non-zero
- edit_file: src/forgel/watchdog.py — import the command-output module and shlex for the watched command path
- edit_file: src/forgel/sandbox.py — import the command-output store and drop the sandbox output budget
- edit_file: src/forgel/sandbox.py — remove the character budget that cut sandbox command output
- edit_file: src/forgel/sandbox.py — let sandbox CLI calls preserve the complete output of a failed command
- edit_file: src/forgel/sandbox.py — deliver the complete diagnostic of a failed sandbox CLI check
- edit_file: src/forgel/sandbox.py — deliver and preserve the complete output of a failed sandbox image build
- edit_file: src/forgel/sandbox.py — give the sandbox session the project's preserved-output store
- edit_file: src/forgel/sandbox.py — hold the preserved-output store on the live sandbox session
- edit_file: src/forgel/sandbox.py — preserve and deliver the complete output when the sandbox refuses to start a container
- edit_file: src/forgel/sandbox.py — deliver the complete output of a failed setup command
- edit_file: src/forgel/sandbox.py — return the complete sandbox command output and preserve it when the command fails
- edit_file: src/forgel/task_qa.py — import the preserved-output store in the test-running path
- edit_file: src/forgel/task_qa.py — drop the dead command-output character budget in the test-running path
- edit_file: src/forgel/task_qa.py — preserve the complete output of a failed QA check on the local test path
- search_files: ^from \. import|^from \. |^import  @ src/forgel/coding_agent.py
- edit_file: src/forgel/coding_agent.py — import the preserved-output store in the coding agent's command path
- edit_file: src/forgel/coding_agent.py — preserve the complete output of a failed command the coding agent runs locally
- read_file: src/forgel/orchestrator.py
- edit_file: src/forgel/orchestrator.py — let project QA commands preserve the complete output of a failure
- search_files: ^from \. import|^from \.\w+ import @ src/forgel/orchestrator.py
- edit_file: src/forgel/orchestrator.py — import the preserved-output store in the orchestrator
- edit_file: src/forgel/orchestrator.py — preserve the complete output of a failed e2e environment command
- edit_file: src/forgel/orchestrator.py — preserve the complete output of a failed local QA script
- edit_file: src/forgel/orchestrator.py — preserve the complete output of a failed compose start
- edit_file: src/forgel/orchestrator.py — preserve the complete output of a failed compose shutdown
- edit_file: src/forgel/orchestrator.py — preserve the complete output of a failed runner install
- edit_file: src/forgel/orchestrator.py — preserve the complete output of a failed browser QA runner
- edit_file: src/forgel/repo_init.py — drop the repository setup command-output budget
- edit_file: src/forgel/repo_init.py — deliver the complete output of a repository setup command
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/daemon.py
- search_files: (stdout|stderr|result\.output|\.stdout or)\s*\[|text\s*\[\s*-?[:]?\s*\d|output\.strip\(\)\s*\[ @ src/forgel
- search_files: def wrap_local|def is_test_command @ src/forgel/test_wrapper.py
- search_files: class CodingAgentTest @ tests/test_coding_agent.py
- read_file: src/forgel/test_wrapper.py
- read_file: tests/test_coding_agent.py
- search_files: def detect_adapter|def adapter_for|class .*Adapter @ src/forgel/test_wrapper.py
- read_file: src/forgel/test_wrapper.py
- edit_file: tests/test_watchdog.py — import the command-output store for the preserved-artifact tests
- edit_file: tests/test_watchdog.py — let the watched-command tests pass the preserved-output store
- edit_file: tests/test_watchdog.py — assert the complete output and the tail instead of a cut, and prove the preserved artifact of a failed command
- edit_file: tests/test_sandbox.py — import the command-output store and watchdog for the sandbox output tests
- edit_file: tests/test_sandbox.py — let the sandbox test double produce long output and run a real failing command through the watched path
- edit_file: tests/test_sandbox.py — assert the complete sandbox output and its preserved artifact instead of a cut
- edit_file: tests/test_sandbox.py — assert the sandbox output equals the complete text character for character
- edit_file: tests/test_sandbox.py — prove a sandbox that refuses to start delivers and preserves its complete output
- edit_file: tests/test_sandbox.py — read the preserved artifact while the temporary project still exists
- edit_file: tests/test_sandbox.py — read the preserved artifact while the temporary project still exists
- read_file: tests/test_coding_agent.py
- edit_file: tests/test_coding_agent.py — import the command-output store for the coding agent output tests
- edit_file: tests/test_coding_agent.py — assert the complete command output and the preserved artifact of a failed command instead of a cut
- read_file: tests/test_task_qa.py
- edit_file: tests/test_task_qa.py — import the command-output store for the test-running path test
- edit_file: tests/test_task_qa.py — prove the test-running path delivers the complete output and preserves it for the tail
- write_file: tests/test_command_output.py — add tests for paging and the preserved artifacts of failed commands
- edit_file: tests/test_command_output.py — drop an unused import from the new test module
- run: ['python3', '-m', 'unittest', 'tests.test_command_output', '-v'] — run the new command-output tests
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog', 'tests.test_sandbox', 'tests.test_task_qa', 'tests.test_command_output', '-q'] — verify the changed execution-path tests pass
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole', 'tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project', 'tests.test_coding_agent.CodingAgentTest.test_output_caps_keep_the_failure_summary', 'tests.test_repo_init', '-q'] — verify the coding agent and repository setup tests after the change
- search_files: \[:500\]|observation\)\[:|\"detail\"\] @ tests
- edit_file: src/forgel/coding_agent.py — name the rest of a shortened progress line so a caller can obtain the tail
- edit_file: src/forgel/coding_agent.py — use the detail helper for a failed step's shortened progress line
- search_files: _cap\(|MAX_OUTPUT|_Capture|\.kept @ src/forgel
- search_files: sandbox\._cap|MAX_OUTPUT|sandbox import|from forgel\.sandbox @ tests
- run: ['python3', '-m', 'unittest', 'tests.test_live', 'tests.test_qa_env_command', 'tests.test_activity_stream', '-q'] — verify the activity journal and QA environment tests after the detail change
- read_file: src/forgel/command_output.py
- read_file: src/forgel/watchdog.py
- search_files: ^lint:|^test:|^\t @ Makefile
- read_file: Makefile
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — run the repository lint step over the changed sources
- bash: sed -n '900,940p;1025,1045p;1140,1160p;1475,1500p' src/forgel/adopt.py — see whether the adoption call sites have a project layout to hand
- read_files: 4 file(s) — see whether adoption call sites have a layout for preserved output
- edit_file: src/forgel/repo_init.py — import the preserved-output store in the repository setup role
- edit_file: src/forgel/repo_init.py — hold the project's preserved-output store in the repository setup role
- edit_file: src/forgel/repo_init.py — preserve the complete output of a failed repository setup command
- edit_file: src/forgel/adopt.py — give repository setup the project's preserved-output store
- search_files: ^from \. import|^from \.\w+ import @ src/forgel/adopt.py
- edit_file: src/forgel/adopt.py — import the preserved-output store in adoption
- edit_file: src/forgel/adopt.py — give single-folder adoption the preserved-output store
- edit_file: src/forgel/adopt.py — give project adoption the preserved-output store
- edit_file: src/forgel/adopt.py — give adding a local repository the preserved-output store
- edit_file: src/forgel/adopt.py — give adding a remote repository the preserved-output store
- edit_file: src/forgel/adopt.py — give creating a new repository the preserved-output store
- run: ['python3', '-m', 'unittest', 'tests.test_repo_init', 'tests.test_adopt', 'tests.test_repo_create', '-q'] — verify adoption and repository setup after wiring the preserved-output store
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent', '-q'] — verify the whole coding agent suite after the failed-step detail change
