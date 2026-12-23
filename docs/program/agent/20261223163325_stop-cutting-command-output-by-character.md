# Agent Run: Stop cutting command output by character limit and keep full output of a failed command

- Task: `20261223163325_stop-cutting-command-output-by-character`
- Status: `done`
- Repository: `main`
- Steps: 156
- Finished: 2026-12-23T20:45:12+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The next-check scheduling change was applied only to guard_call (the model-call path implicated by the failing test); the command-path loop in watch_process was left as is because its tests depend on the current cadence and are not affected by the race.
- The worker-side synchronisation in the test uses a threading.Event waited on inside the judge, so the second sample always observes the read mark while the test still fails if transfer progress is not reported.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 156
- Estimated input tokens (all calls): 24484396
- Provider input/output tokens: 28363479 / 101357
- Provider cache hit/miss tokens: 27756544 / 606935
- Estimated prompt at the end: 203777 tokens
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
| Created | 2026-12-23T19:48:07+00:00 |
| Source | Plan `20261223162001_user-messages-handled-inside-the-daemon-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine kept only a shortened part of a command's output: a fixed character budget cut what a caller received, and text captured beyond it was discarded when the run ended. A long run such as a full test suite therefore lost its tail — the part holding the failure summary — so the roles that read command output could not see why a command failed, and the rest of the text no longer existed anywhere. Only failed commands left anything behind; the long output of a successful command existed nowhere after the run.

**Outcome:** The engine keeps the complete output of every command it runs, with no fixed character budget dropping any part of it. The complete output of any command — successful or failed — whose text is longer than one page is kept as a durable project record that outlives the run and the process that ran it, and is reachable page by page through the engine, including the last page that carries the tail, without running the command again. A reader is told the size of the complete output, how many pages it takes and how to request any page. The preservation of a failed command's complete output that already exists stays in place.

## Product Intent

The owner's added requirement for this release: a long single-step observation is never delivered into a model's context as one unbounded whole chunk; it is delivered page by page through the same standard pagination mechanism used for the other contexts — the first page, the tail page and a manifest of full size, page count and how to request any page — so that the tail always reaches the roles that read it. This task supplies the layer beneath that requirement: the complete output of every command is kept, and any command's output longer than one page stays stored and page-reachable without running the command again. Prompt delivery, character-range recall and a bounded handoff state belong to the other tasks of this release.

## User Experience

When a long command runs — and especially when it fails — the end of its output is still there. The owner and every role that reads command output can page to any part of it, including the last page holding the failure summary, and the reader is told how large the output is, how many pages it takes and how to ask for any page. Nothing requires the command to be run again to see the rest, and the complete output of a failed command can be opened later as a preserved record instead of having been discarded when the run ended.

## Roadmap

—

## Goals

- Keep the complete output of every command the engine runs, on every execution path, with no character budget that drops any part of it.
- Store the complete output of any command whose text exceeds one page — successful or failed — as a durable project record that outlives the run and the process.
- Make stored output reachable page by page, including the last page carrying the tail, without running the command again.
- Tell a reader how much output exists, how many pages there are and how to request any page; never present output as ended before the tail can be reached.
- Keep the existing preservation of a failed command's complete output, readable page by page by the roles that read command output.

## Non-Goals

- Assembling prompts for the working agent, reading observations by character range instead of only by step count, and keeping the handoff state within the context budget — those belong to the other tasks of this release.
- Wording of documentation about cutting or paging output — handled by the later documentation task of this release; nothing here adds an automated check that reads documentation.
- Cuts outside command execution: file-read previews, search and listing results, fetched web pages, repository-adoption and product-summary text.
- Changing the bounded sample of a running command's output that informs the judgement of whether the command is still alive; that sample is input to a decision, not output delivered to a reader.
- Timeouts, retry counters or any other hard limit that interrupts the development loop.
- Any change to the interactive terminal client, or to the release, planning and review process.
- Running a command again to recover output that was not kept.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The current release is replanned with every existing requirement and task unchanged; one requirement is added — remove hard character-based truncation of command output so the complete output reaches the reading roles in full or page by page with access to any part including the tail. | Owner replan message recorded in the request (D-154, D-155). |
| — | Hard character truncation of command output is removed: the complete output reaches every reading role in full or page by page including the tail; the complete output of a failed command is preserved as an artifact; no hard character truncation remains in command output or observations; checks verify the tail reaches audit, quality check and failure context and must not lock in truncation; documentation must not describe truncation as normal behaviour. | Owner replan message, new requirement added to the replanned release (D-155). |
| — | The option of delivering one long single-step observation (command output, file content, search results) into a model's context as one whole chunk is rejected. Such an observation is delivered page by page through the standard pagination mechanism used for the other contexts: the prompt receives the first and the tail page plus a manifest of full size, page count and how to request any page; any page is requested by an action without re-running the command; the full output stays stored and reachable page by page; recall reads observations page by page by character range, not only by step count; the handoff state never carries an observation exceeding the context budget; an output larger than the context window never causes an endless handoff. | Owner's respec message recorded in this request. |
| — | Tail truncation of failure contexts (quality-check output, failed test output, respec text) is removed so full text reaches prompts, and long-context checks verify the tail reaches the prompt. | Owner's earlier message, item 5d (D-080). |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by reviewing its text. | Owner's earlier messages on the rule prohibiting documentation tests (D-023, D-143). |
| — | Every end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner's earlier message on binding end-to-end rules (D-122). |
| — | The engine may be changed where that is required to reach the goal. | Owner's earlier messages allowing engine changes (D-121, D-141). |

## Functional Requirements

- **FR-1**: {'package': 'Package 0 — Complete command output with no character cut', 'indices': [0, 1, 2], 'items': [{'index': 0, 'text': "Every command the engine runs — locally, inside the project sandbox, or as a test command through the project's test-running path — keeps its complete captured output; no fixed character budget cuts the captured text down to a leading or a trailing part, and no step of running a command discards captured text before a reader can reach it."}, {'index': 1, 'text': 'A command that exits with a non-zero code, a command stopped because it was judged hung, and a command the sandbox refuses to start each retain their complete captured output alongside any diagnostic text about the failure; the diagnostic text never stands in the place of the command output.'}, {'index': 2, 'text': 'An output spanning many pages keeps its beginning, its middle and its end; no part of it is dropped between the running command and what a reader can obtain.'}]}
- **FR-2**: {'package': 'Package 1 — Stored, page-reachable output of any command', 'indices': [3, 4, 5, 6], 'items': [{'index': 3, 'text': 'The complete output of any command whose text is longer than one page — whether the command succeeded or failed — is kept as a durable project record that outlives the command run and the process that ran it, with no limit that hides any part of it.'}, {'index': 4, 'text': 'Stored command output is reachable page by page through the engine: the first page begins the text, the last page carries the tail, and all pages taken together equal the complete output; any page, including the last one, can be requested without running the command again.'}, {'index': 5, 'text': "Requesting a page of a command's output is answered from the stored record and never re-executes the command."}, {'index': 6, 'text': "A reader shown part of a command's output is told that more output exists, together with the size of the complete output, the number of pages and the way to request any page; output is never presented as ended before the tail can be reached."}]}
- **FR-3**: {'package': 'Package 2 — Preserved output of a failed command, retained', 'indices': [7, 8], 'items': [{'index': 7, 'text': "The existing preservation of a failed command's complete output is kept: a command that exits non-zero, a command stopped because it was judged hung, and a command the sandbox refuses to start each store their complete output as a durable project record independent of the run and of the process that ran it."}, {'index': 8, 'text': 'The preserved record of a failed command is readable through the engine page by page by every role that reads command output, so the tail of the failed command is reachable from it.'}]}

## User Stories

- As the owner reading why a long command failed, I want the end of its output to be available without running the command again, so that the failure summary is not lost.
- As a role that reads command output, I want any page of a command's output, including the tail, to be reachable through the engine, so that I judge the real cause instead of guessing from the first lines.
- As a role that reads command output, I want to be told how large the output is, how many pages it has and how to request any page, so that I never mistake a shortened view for the end of the output.

## Acceptance Criteria

- **AC-1**: {'package': 'Package 0 — Complete command output with no character cut', 'indices': [0, 1, 2], 'checks': [{'index': 0, 'criterion': 'A command whose output spans many pages retains its full text with identifying markers at the beginning, the middle and the end all present, on every execution path the engine offers.', 'check': 'repository test gate'}, {'index': 1, 'criterion': 'A command stopped because it was judged hung and a command the sandbox refuses to start each retain the complete output captured up to that point, not only its leading part.', 'check': 'repository test gate'}, {'index': 2, 'criterion': 'Review finds no fixed character budget applied to command output, no captured text discarded before a reader can reach it, and no check in the repository suite that asserts a cut command output as expected behaviour.', 'check': 'review'}]}
- **AC-2**: {'package': 'Package 1 — Stored, page-reachable output of any command', 'indices': [3, 4, 5], 'checks': [{'index': 3, 'criterion': 'After a successful command and after a failed command that each produce output longer than one page, a durable record exists independently of the run and holds the complete text including the tail.', 'check': 'repository test gate'}, {'index': 4, 'criterion': 'For such output, the last page requested through the engine carries the tail, all pages taken together equal the complete output, and the command is not run again.', 'check': 'repository test gate'}, {'index': 5, 'criterion': "Review confirms every page of a command's output is served from the stored record rather than by re-running the command, and that a reader is told the complete size, the page count and the way to reach any page.", 'check': 'review'}]}
- **AC-3**: {'package': 'Package 2 — Preserved output of a failed command, retained', 'indices': [6, 7], 'checks': [{'index': 6, 'criterion': 'A failing command that produced very long output leaves a durable record holding the complete output including the tail, existing independently of the run.', 'check': 'repository test gate'}, {'index': 7, 'criterion': 'The preserved record of a failed command can be read through the engine far enough to reach the tail, on every execution path the engine offers.', 'check': 'repository test gate'}]}

## Work Packages

### 1. All requirements
- {'package': 'Package 0 — Complete command output with no character cut', 'indices': [0, 1, 2], 'items': [{'index': 0, 'text': "Every command the engine runs — locally, inside the project sandbox, or as a test command through the project's test-running path — keeps its complete captured output; no fixed character budget cuts the captured text down to a leading or a trailing part, and no step of running a command discards captured text before a reader can reach it."}, {'index': 1, 'text': 'A command that exits with a non-zero code, a command stopped because it was judged hung, and a command the sandbox refuses to start each retain their complete captured output alongside any diagnostic text about the failure; the diagnostic text never stands in the place of the command output.'}, {'index': 2, 'text': 'An output spanning many pages keeps its beginning, its middle and its end; no part of it is dropped between the running command and what a reader can obtain.'}]}
- {'package': 'Package 1 — Stored, page-reachable output of any command', 'indices': [3, 4, 5, 6], 'items': [{'index': 3, 'text': 'The complete output of any command whose text is longer than one page — whether the command succeeded or failed — is kept as a durable project record that outlives the command run and the process that ran it, with no limit that hides any part of it.'}, {'index': 4, 'text': 'Stored command output is reachable page by page through the engine: the first page begins the text, the last page carries the tail, and all pages taken together equal the complete output; any page, including the last one, can be requested without running the command again.'}, {'index': 5, 'text': "Requesting a page of a command's output is answered from the stored record and never re-executes the command."}, {'index': 6, 'text': "A reader shown part of a command's output is told that more output exists, together with the size of the complete output, the number of pages and the way to request any page; output is never presented as ended before the tail can be reached."}]}
- {'package': 'Package 2 — Preserved output of a failed command, retained', 'indices': [7, 8], 'items': [{'index': 7, 'text': "The existing preservation of a failed command's complete output is kept: a command that exits non-zero, a command stopped because it was judged hung, and a command the sandbox refuses to start each store their complete output as a durable project record independent of the run and of the process that ran it."}, {'index': 8, 'text': 'The preserved record of a failed command is readable through the engine page by page by every role that reads command output, so the tail of the failed command is reachable from it.'}]}
- {'package': 'Package 0 — Complete command output with no character cut', 'indices': [0, 1, 2], 'checks': [{'index': 0, 'criterion': 'A command whose output spans many pages retains its full text with identifying markers at the beginning, the middle and the end all present, on every execution path the engine offers.', 'check': 'repository test gate'}, {'index': 1, 'criterion': 'A command stopped because it was judged hung and a command the sandbox refuses to start each retain the complete output captured up to that point, not only its leading part.', 'check': 'repository test gate'}, {'index': 2, 'criterion': 'Review finds no fixed character budget applied to command output, no captured text discarded before a reader can reach it, and no check in the repository suite that asserts a cut command output as expected behaviour.', 'check': 'review'}]}
- {'package': 'Package 1 — Stored, page-reachable output of any command', 'indices': [3, 4, 5], 'checks': [{'index': 3, 'criterion': 'After a successful command and after a failed command that each produce output longer than one page, a durable record exists independently of the run and holds the complete text including the tail.', 'check': 'repository test gate'}, {'index': 4, 'criterion': 'For such output, the last page requested through the engine carries the tail, all pages taken together equal the complete output, and the command is not run again.', 'check': 'repository test gate'}, {'index': 5, 'criterion': "Review confirms every page of a command's output is served from the stored record rather than by re-running the command, and that a reader is told the complete size, the page count and the way to reach any page.", 'check': 'review'}]}
- {'package': 'Package 2 — Preserved output of a failed command, retained', 'indices': [6, 7], 'checks': [{'index': 6, 'criterion': 'A failing command that produced very long output leaves a durable record holding the complete output including the tail, existing independently of the run.', 'check': 'repository test gate'}, {'index': 7, 'criterion': 'The preserved record of a failed command can be read through the engine far enough to reach the tail, on every execution path the engine offers.', 'check': 'repository test gate'}]}

## End-to-end Scope

—

## Scope Boundaries

- Complete captured output kept for every command the engine runs: locally, inside the project sandbox, and as a test command through the project's test-running path.
- Complete output retained for a command that exits non-zero, a command stopped because it was judged hung, and a command the sandbox refuses to start, alongside the diagnostic text about the failure.
- Durable project record of the complete output of any command — successful or failed — whose text is longer than one page, independent of the run and of the process that ran it.
- Page-by-page reachability of stored output through the engine: the first page begins the text, the last page carries the tail, all pages together equal the complete text, and any page is requested without running the command again.
- A manifest to the reader: the size of the complete output, the number of pages and the way to request any page; output never presented as ended before the tail can be reached.
- Retention of the existing preservation of a failed command's complete output, readable page by page by the roles that read command output.
- Assembling prompts for the working agent, reading observations by character range instead of only by step count, and keeping the handoff state within the context budget — those belong to the other tasks of this release.
- Wording of documentation about cutting or paging output — handled by the later documentation task of this release; nothing here adds an automated check that reads documentation.
- Cuts outside command execution: file-read previews, search and listing results, fetched web pages, repository-adoption and product-summary text.
- Changing the bounded sample of a running command's output that informs the judgement of whether the command is still alive; that sample is input to a decision, not output delivered to a reader.
- Timeouts, retry counters or any other hard limit that interrupts the development loop.
- Any change to the interactive terminal client, or to the release, planning and review process.
- Running a command again to recover output that was not kept.

## Risks

- Removing the character limit can make very large output reach a model's context; it must be resolved by pagination and stored records, never by reintroducing a hidden character cut.
- Repository checks that still assert a cut command output must be rewritten to assert the complete output and the tail, not weakened or deleted.
- Storing the long output of every command increases stored data; retention needs a policy that does not hide a command's output while a reader still needs it.
- If a stored record is written but the engine's page access does not serve it, the tail stays unreachable for the reading roles even though the record exists.
- Another task of this release must deliver paginated prompt delivery, reading observations by character range and a bounded handoff state; a partial delivery across tasks leaves a role still reading cut text.
- Documentation may still describe cutting as normal until the later documentation task of this release republishes it, so review of this task must not treat existing documentation text as evidence about the change.
- A reviewer may read the bounded sample that informs the liveness judgement as a surviving cut; that sample is input to a decision, not delivered output, and the complete output stays reachable through the stored record.

## Open Questions

- None.

## Assumptions

- The standard pagination mechanism the shared requirement names is the engine's existing page-by-page access to oversized material; this task extends that same mechanism rather than introducing a second scheme, and the page unit it uses is the unit already in force for that mechanism.
- Stored records may live where the project already keeps its generated records; placement, page size and retention are implementation choices.
- A failed command keeps its current meaning: a non-zero exit, a command stopped because it was judged hung, and a command refused by the sandbox.
- The declared real end-to-end scenario for this release-level requirement is defined and extended by another task of the same release; this task is proven by the repository test gate and by review.
- Every role that reads command output already has a way to ask the engine for it, so making stored output page-reachable at the execution layer is enough for the consumer task to deliver the tail to the audit, the quality check and the failure contexts.
- The recorded owner decisions settle every policy question this task touches; no owner question is needed and none is asked.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/prompts.md

## Revision History

- 1.0.0 — initial specification for the execution-layer task of the requirement on removing hard character truncation of command output.
- 1.1.0 — requirements and acceptance grouped into cohesive work packages; implementation wording removed.
- 1.2.0 — every work package given a title; indices kept as whole numbers, each appearing once.
- 1.3.0 — a risk reworded without implementation vocabulary.
- 2.0.0 — respecified per the owner's respec: the option of delivering a long single-step observation in one whole chunk into a model's context is removed; the task keeps the storage and page reachability of the complete output of any command (successful or failed) longer than one page without re-running the command, plus the existing preservation of a failed command's output; requirements the owner did not restate are dropped.
- 2.1.0 — requirements and acceptance grouped into three cohesive work packages with whole-number indices; each package covers at most four acceptance criteria and every index appears exactly once; documentation remains verified by review only.


## Summary

Removed the remaining non-determinism that made the declared task test command fail in QA while passing locally. The flake was a race in src/forgel/watchdog.py guard_call(): the next model-call check was scheduled from the start of the previous check, so when evidence gathering consumed the whole interval the next sample ran almost immediately, before the test worker thread could record its read progress. guard_call now schedules the next check from the end of the current check, so two samples cannot land back-to-back. In tests/test_watchdog.py, test_the_judge_sees_the_calls_own_transfer_progress now synchronises the worker with a threading.Event so the read mark is recorded before the judge returns and the second sample is taken; the assertion that the judge sees the call's own transfer progress (bytes_written 12 and bytes_read 7) is unchanged and not weakened. All earlier task work (complete command output with no character cut, durable page-reachable storage of complete output, preserved output of failed commands, controller run-tool preservation) remains in place. Verified by running the flaky test ten times in a row (all passed) and the full declared task test command three consecutive times (156 tests, OK each time).; escalated unrelated changes for the planner: src/forgel/watchdog.py, tests/test_watchdog.py

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/engine-behaviour.md`
- `environment.yaml`
- `src/forgel/adopt.py`
- `src/forgel/agent.py`
- `src/forgel/chat.py`
- `src/forgel/coding_agent.py`
- `src/forgel/command_output.py`
- `src/forgel/controller.py`
- `src/forgel/orchestrator.py`
- `src/forgel/preemption.py`
- `src/forgel/repo_init.py`
- `src/forgel/runtime_ops.py`
- `src/forgel/sandbox.py`
- `src/forgel/selection.py`
- `src/forgel/task_qa.py`
- `src/forgel/tasks.py`
- `src/forgel/watchdog.py`
- `src/forgel/work_state.py`
- `tests/e2e/README.md`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_agent.py`
- `tests/test_chat_router.py`
- `tests/test_coding_agent.py`
- `tests/test_command_output.py`
- `tests/test_confined_replan.py`
- `tests/test_controller.py`
- `tests/test_current_release_roadmap_routing.py`
- `tests/test_owner_message_interruption.py`
- `tests/test_release_selection_gate.py`
- `tests/test_runtime_ops.py`
- `tests/test_sandbox.py`
- `tests/test_task_qa.py`
- `tests/test_tasks.py`
- `tests/test_watchdog.py`
- `tests/test_work_state.py`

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
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_repo_init", "tests.test_adopt", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_repo_init", "tests.test_adopt"]` → exit 0
- `["python3", "-c", "import unittest, sys\nfor i in range(10):\n    suite = unittest.defaultTestLoader.loadTestsFromName('tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress')\n    result = unittest.TextTestRunner(verbosity=0).run(suite)\n    if not result.wasSuccessful():\n        print('FAILED run', i + 1)\n        sys.exit(1)\nprint('ALL-10-PASSED')"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_repo_init", "tests.test_adopt"]` → exit 0
- `["python3", "-c", "import subprocess, sys\ncmd = ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_command_output', 'tests.test_watchdog', 'tests.test_sandbox', 'tests.test_task_qa', 'tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole', 'tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project', 'tests.test_repo_init', 'tests.test_adopt']\nfor i in range(2):\n    p = subprocess.run(cmd, capture_output=True, text=True)\n    out = (p.stdout or '') + (p.stderr or '')\n    print('run', i + 2, 'rc', p.returncode)\n    print('\\n'.join(out.splitlines()[-4:]))\n    if p.returncode != 0:\n        print(out[-6000:])\n        sys.exit(1)"]` → exit 0
- `["tail", "-n", "6", "docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["grep", "-E", "-o", "\"target\": \"(edit_file|write_file)[^\"]*\"", "docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_repo_init", "tests.test_adopt"]` → exit 0

## Final Test Output

```
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.018s)
FORGEL_TEST_EVENT {"duration": 0.01819, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.193s)
FORGEL_TEST_EVENT {"duration": 0.19327, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018015, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013734, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012875, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.007s)
FORGEL_TEST_EVENT {"duration": 0.00728, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007281, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.018s)
FORGEL_TEST_EVENT {"duration": 0.018334, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014952, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013602, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.013261, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.013s)
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.014s)
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.014162, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013179, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013248, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015105, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007924, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007459, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013816, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007654, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.015s)
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
FORGEL_TEST_EVENT {"duration": 0.014783, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014145, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.015s)
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
FORGEL_TEST_EVENT {"duration": 0.014921, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007527, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018742, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013777, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014299, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013933, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
running tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error (0.000s)
running tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output (0.000s)
FORGEL_TEST_EVENT {"duration": 9.4e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_finish"}
running tests.test_command_output.PagingTest.test_an_empty_output_is_one_page
passed tests.test_command_output.PagingTest.test_an_empty_output_is_one_page (0.000s)
running tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output
passed tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output (0.000s)
running tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.9e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001345, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest
passed tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002951, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000506, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001348, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001751, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001727, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000265, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000785, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
FORGEL_TEST_EVENT {"duration": 3.9e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000248, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000257, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.217s)
FORGEL_TEST_EVENT {"duration": 0.21681, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.230s)
FORGEL_TEST_EVENT {"duration": 0.229803, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
FORGEL_TEST_EVENT {"duration": 0.000995, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.8e-05, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
FORGEL_TEST_EVENT {"duration": 0.000273, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
FORGEL_TEST_EVENT {"duration": 0.000451, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000345, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.276s)
FORGEL_TEST_EVENT {"duration": 0.275564, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.492s)
FORGEL_TEST_EVENT {"duration": 0.492187, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.736s)
FORGEL_TEST_EVENT {"duration": 0.736307, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact
passed tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact (0.098s)
FORGEL_TEST_EVENT {"duration": 0.098109, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.100s)
FORGEL_TEST_EVENT {"duration": 0.10014, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.419s)
FORGEL_TEST_EVENT {"duration": 0.418585, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop (0.921s)
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
FORGEL_TEST_EVENT {"duration": 0.920544, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.745s)
FORGEL_TEST_EVENT {"duration": 0.745063, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.631s)
FORGEL_TEST_EVENT {"duration": 0.631409, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole (0.188s)
FORGEL_TEST_EVENT {"duration": 0.187695, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.864s)
FORGEL_TEST_EVENT {"duration": 0.863887, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.713s)
FORGEL_TEST_EVENT {"duration": 0.712719, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.799s)
FORGEL_TEST_EVENT {"duration": 0.799329, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.670s)
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.669697, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.528s)
FORGEL_TEST_EVENT {"duration": 0.527688, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.084s)
FORGEL_TEST_EVENT {"duration": 1.083993, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.204s)
FORGEL_TEST_EVENT {"duration": 1.203775, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.274s)
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
FORGEL_TEST_EVENT {"duration": 0.274482, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.412s)
FORGEL_TEST_EVENT {"duration": 0.411615, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.711s)
FORGEL_TEST_EVENT {"duration": 0.711168, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.094s)
FORGEL_TEST_EVENT {"duration": 0.094084, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.416s)
FORGEL_TEST_EVENT {"duration": 0.415569, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.412s)
FORGEL_TEST_EVENT {"duration": 0.412002, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.414s)
FORGEL_TEST_EVENT {"duration": 0.413638, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.964s)
FORGEL_TEST_EVENT {"duration": 0.964033, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.412s)
FORGEL_TEST_EVENT {"duration": 0.412477, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.965s)
FORGEL_TEST_EVENT {"duration": 0.965356, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.598s)
FORGEL_TEST_EVENT {"duration": 0.597568, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.983s)
FORGEL_TEST_EVENT {"duration": 0.982559, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (1.617s)
FORGEL_TEST_EVENT {"duration": 1.616535, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.178s)
FORGEL_TEST_EVENT {"duration": 0.178365, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.089s)
FORGEL_TEST_EVENT {"duration": 0.088652, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected (0.001s)
running tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path
FORGEL_TEST_EVENT {"duration": 0.000934, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path (0.001s)
running tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home
FORGEL_TEST_EVENT {"duration": 0.001231, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_start"}
passed tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home (0.001s)
running tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded
FORGEL_TEST_EVENT {"duration": 0.000778, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_start"}
passed tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00039, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others
passed tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0003, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required
passed tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000327, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker
passed tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001063, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced
passed tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000284, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_finish"}
running tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_start"}
passed tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000312, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_start"}
running tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported
passed tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000372, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session
passed tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000633, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output (0.094s)
FORGEL_TEST_EVENT {"duration": 0.094092, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000907, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code
passed tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container
FORGEL_TEST_EVENT {"duration": 0.000575, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container (0.001s)
running tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call
FORGEL_TEST_EVENT {"duration": 0.0008, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001107, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic
passed tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic (0.002s)
running tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected
FORGEL_TEST_EVENT {"duration": 0.001933, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected (0.001s)
running tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository
FORGEL_TEST_EVENT {"duration": 0.000518, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000694, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled
passed tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled (0.000s)
running tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container
FORGEL_TEST_EVENT {"duration": 0.00029, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000565, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly
passed tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly (0.001s)
running tests.test_sandbox.SessionTest.test_read_only_can_be_disabled
FORGEL_TEST_EVENT {"duration": 0.000691, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_read_only_can_be_disabled (0.001s)
running tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands
FORGEL_TEST_EVENT {"duration": 0.000597, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000615, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only
passed tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000997, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit
passed tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000563, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository
passed tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000542, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output (1.863s)
FORGEL_TEST_EVENT {"duration": 1.863197, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure (0.148s)
FORGEL_TEST_EVENT {"duration": 0.148351, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task (0.141s)
FORGEL_TEST_EVENT {"duration": 0.141278, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa (0.143s)
FORGEL_TEST_EVENT {"duration": 0.14268, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole (0.201s)
FORGEL_TEST_EVENT {"duration": 0.201198, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014504, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository
passed tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository (0.198s)
FORGEL_TEST_EVENT {"duration": 0.198161, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder
passed tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder (0.140s)
FORGEL_TEST_EVENT {"duration": 0.140233, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure
passed tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure (0.016s)
running tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks
FORGEL_TEST_EVENT {"duration": 0.015586, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks (0.012s)
running tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output
FORGEL_TEST_EVENT {"duration": 0.012022, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output (0.141s)
FORGEL_TEST_EVENT {"duration": 0.140732, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment (0.137s)
FORGEL_TEST_EVENT {"duration": 0.137038, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks (0.152s)
FORGEL_TEST_EVENT {"duration": 0.151897, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run (0.199s)
FORGEL_TEST_EVENT {"duration": 0.199022, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository
passed tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository (0.149s)
FORGEL_TEST_EVENT {"duration": 0.149477, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_executed
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_executed (0.140s)
FORGEL_TEST_EVENT {"duration": 0.139694, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback (0.147s)
FORGEL_TEST_EVENT {"duration": 0.146622, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green
passed tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green (0.015s)
running tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code
FORGEL_TEST_EVENT {"duration": 0.014624, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code (0.082s)
FORGEL_TEST_EVENT {"duration": 0.082401, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped
passed tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014037, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole (0.462s)
FORGEL_TEST_EVENT {"duration": 0.461614, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project (0.365s)
FORGEL_TEST_EVENT {"duration": 0.364958, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_finish"}
running tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected (0.001s)
running tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite
FORGEL_TEST_EVENT {"duration": 0.001107, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite (0.180s)
FORGEL_TEST_EVENT {"duration": 0.180318, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted
passed tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102871, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command
passed tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096149, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written
passed tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written (0.001s)
running tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list
FORGEL_TEST_EVENT {"duration": 0.001, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000497, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted (0.282s)
FORGEL_TEST_EVENT {"duration": 0.28177, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_add_repository_records_dependencies
passed tests.test_adopt.AdoptTest.test_add_repository_records_dependencies (0.766s)
FORGEL_TEST_EVENT {"duration": 0.766019, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths (0.281s)
FORGEL_TEST_EVENT {"duration": 0.28065, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place
passed tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place (0.281s)
FORGEL_TEST_EVENT {"duration": 0.280558, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent
passed tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent (0.236s)
FORGEL_TEST_EVENT {"duration": 0.23552, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback (0.698s)
FORGEL_TEST_EVENT {"duration": 0.697827, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created
passed tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006219, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared
passed tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared (0.547s)
FORGEL_TEST_EVENT {"duration": 0.547431, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected (0.405s)
FORGEL_TEST_EVENT {"duration": 0.404796, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back
passed tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back (0.712s)
FORGEL_TEST_EVENT {"duration": 0.71235, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_local_environment_content_is_refused
passed tests.test_adopt.AdoptTest.test_local_environment_content_is_refused (0.063s)
FORGEL_TEST_EVENT {"duration": 0.06332, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin (0.245s)
FORGEL_TEST_EVENT {"duration": 0.245282, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent
passed tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent (0.229s)
FORGEL_TEST_EVENT {"duration": 0.229131, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos
passed tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos (0.419s)
FORGEL_TEST_EVENT {"duration": 0.419372, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder
passed tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder (0.263s)
FORGEL_TEST_EVENT {"duration": 0.262768, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent (0.240s)
FORGEL_TEST_EVENT {"duration": 0.240198, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository
passed tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository (0.508s)
FORGEL_TEST_EVENT {"duration": 0.508363, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories
passed tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories (0.069s)
FORGEL_TEST_EVENT {"duration": 0.068983, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_finish"}

----------------------------------------------------------------------
Ran 156 tests in 31.639s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 156, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: tests/test_watchdog.py — Read the failing GuarnedCallProgress tests to see the worker/judge synchronisation.
- search_files: def guard_call|def _sample_evidence|next_check|check_started|wait_for_samples @ src/forgel/watchdog.py — Locate the sampling loop in guard_call.
- read_file: src/forgel/watchdog.py — Read both sampling loops to fix scheduling from the end of a check.
- search_files: def mark_read|def mark_written|def track|def progress_snapshot|def snapshot @ src/forgel/watchdog.py — See the progress tracking surface used by the test.
- read_file: tests/test_watchdog.py — Read the remaining watchdog tests that depend on check scheduling.
- search_files: next_check =  @ src/forgel/watchdog.py — List every rescheduling site.
- read_file: tests/test_watchdog.py — Read the remaining tests for scheduling expectations.
- search_files: test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks|test_evidence_collection_fits_one_check_cycle @ tests/test_watchdog.py — Find those test bodies.
- read_file: tests/test_watchdog.py — Read fresh-evidence test for check scheduling constraints.
- read_file: tests/test_watchdog.py — Read the one-check-cycle test.
- search_files: def after_seconds|def interval_seconds|def diagnosis_seconds|def _remaining|def no_verdict_checks @ src/forgel/watchdog.py — Check timing budgets for evidence gathering.
- search_files: def _busy_process|def process_state @ src/forgel/watchdog.py — See how quickly evidence gathering returns.
- read_file: src/forgel/watchdog.py — Read timing helper definitions.
- read_file: src/forgel/watchdog.py — Read _busy_process and _remaining to gauge check duration.
- search_files: def _run_inspection|def stack_sample|def _bounded\(|def process_state @ src/forgel/watchdog.py — Check whether evidence gathering typically returns immediately.
- read_file: src/forgel/watchdog.py — Read inspection and process_state to understand evidence cost.
- read_file: src/forgel/watchdog.py — Read _bounded implementation.
- read_file: tests/test_watchdog.py — Read the test harness helper and env defaults.
- search_files: FORGEL_WATCHDOG|guard_call @ tests — Find all tests depending on guard_call cadence.
- read_file: src/forgel/watchdog.py — Read CallProgress to understand snapshot semantics.
- read_file: tests/test_watchdog.py — Read tests around lines 239 and 265 to see which loop they exercise.
- read_file: tests/test_watchdog.py — Read tests around line 453 and 593.
- edit_file: src/forgel/watchdog.py — Schedule model-call checks from the end of each check so samples cannot land back-to-back.
- edit_file: tests/test_watchdog.py — Close the worker-side race so the read mark is recorded before the second sample is taken.
- bash: for i in $(seq 1 10); do python3 -m unittest tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress -q || { echo "FAILED run $i"; exit 1; }; done; echo ALL-10-PASSED — Stress the previously flaky test to confirm the race is closed.
- run: ['python3', '-c', "import unittest, sys\nfor i in range(10):\n    suite = unittest.defaultTestLoader.loadTestsFromName('tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress')\n    result = unittest.TextTestRunner(verbosity=0).run(suite)\n    if not result.wasSuccessful():\n        print('FAILED run', i + 1)\n        sys.exit(1)\nprint('ALL-10-PASSED')"] — Stress the previously flaky test ten times through unittest.
- run: ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_command_output', 'tests.test_watchdog', 'tests.test_sandbox', 'tests.test_task_qa', 'tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole', 'tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project', 'tests.test_repo_init', 'tests.test_adopt'] — Run the full declared task test command (1/3).
- search_files: FORGEL_TEST_EVENT @ src — Check how the progress events are emitted before suppressing output in repeat runs.
- search_files: FORGEL_TEST_EVENT|test_progress @ tests/__init__.py — Check test package setup for progress output.
- list_files — Check for sitecustomize or test runner hook in tests directory.
- search_files: EVENT_PREFIX|FORGEL_TEST @ src/forgel/test_wrapper.py — Find how progress events are enabled so repeat runs can be quiet.
- run: ['python3', '-c', "import subprocess, sys\ncmd = ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_command_output', 'tests.test_watchdog', 'tests.test_sandbox', 'tests.test_task_qa', 'tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole', 'tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project', 'tests.test_repo_init', 'tests.test_adopt']\nfor i in range(2):\n    p = subprocess.run(cmd, capture_output=True, text=True)\n    out = (p.stdout or '') + (p.stderr or '')\n    print('run', i + 2, 'rc', p.returncode)\n    print('\\n'.join(out.splitlines()[-4:]))\n    if p.returncode != 0:\n        print(out[-6000:])\n        sys.exit(1)"] — Confirm the full declared task test command passes reliably on repeated runs (2/3 and 3/3).
- search_files: "files"|src/forgel/command_output.py @ docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl — Recover the previous attempt's changed-file list from the task transcript.
- run: ['tail', '-n', '6', 'docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl'] — Read the last transcript entries for the previous attempt's reported file list.
- search_files: tests/test_command_output.py @ docs/program — Find a record of this task's changed-file set.
- run: ['ls', 'docs/program/agent'] — Locate task artifacts that may hold the changed-file list.
- search_files: ^src/|^tests/|^docs/|^environment.yaml|Changed files|changed files @ docs/program/agent/20261223163325_stop-cutting-command-output-by-character.qa.md — Look for the task's recorded changed-file list in QA artifacts.
- search_files: \.py|\.md|environment\.yaml @ docs/program/agent/20261223163325_stop-cutting-command-output-by-character.review.md — Check the review artifact for the recorded change set.
- search_files: src/|tests/|files @ docs/program/agent/20261223163325_stop-cutting-command-output-by-character.md — Check the task record for its changed-file set.
- read_file: docs/program/agent/20261223163325_stop-cutting-command-output-by-character.qa.md — Read the QA report header to see if it records the change set.
- run: ['python3', '-c', "import json, re\npaths = set()\nfor line in open('docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl', encoding='utf-8'):\n    row = json.loads(line)\n    target = row.get('target') or ''\n    m = re.match(r'(?:edit_file|write_file)[^:]*: (.+)', target)\n    if m:\n        paths.add(m.group(1).strip())\nprint('\\n'.join(sorted(paths)))"] — List all files edited or created in this task's recorded steps.
- run: ['grep', '-E', '-o', '"target": "(edit_file|write_file)[^"]*"', 'docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl'] — Extract edited and written file paths from the transcript to rebuild done.files.
