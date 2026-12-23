# Agent Run: Stop cutting command output by character limit and keep full output of a failed command

- Task: `20261223163325_stop-cutting-command-output-by-character`
- Status: `done`
- Repository: `main`
- Steps: 189
- Finished: 2026-12-23T20:55:38+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- A successful command whose output fits one page leaves no durable record; failed commands keep their output regardless of length, preserving existing behaviour.
- The durable record of a successful long command is stored in the same project command-output store as failed commands, with identical page access and no per-record size limit.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 189
- Estimated input tokens (all calls): 29349406
- Provider input/output tokens: 33732090 / 128186
- Provider cache hit/miss tokens: 32880128 / 851962
- Estimated prompt at the end: 292376 tokens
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

Extended durable command-output storage to successful commands whose output is longer than one page, closing the remaining review defect for FR-2 index 3 and AC-2 check index 3. `CommandOutputStore.preserve` now decides: every failed command's complete output is still always kept, and a successful command's complete output is kept whenever it spans more than one page (a short successful output leaves no record). `watchdog.watch_process` now calls its preservation hook for every finished command, so the local, coding-agent, QA/test-running, controlling-agent, orchestrator, repository-setup and adoption paths all store long successful output alongside the existing failed-output preservation. `DockerSession.start` likewise passes its output through the store for both success and failure while still raising on a non-zero docker exit. Added repository tests covering durable storage of successful long output, page-by-page tail reachability from the stored record, exclusion of short successful output, and the watchdog, sandbox (run and start), coding-agent, QA, controlling-agent and repository-setup execution paths. The declared task test command passes (168 tests, OK) and the full coding-agent module passes (95 tests, OK).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/command_output.py`
- `src/forgel/sandbox.py`
- `src/forgel/watchdog.py`
- `tests/test_coding_agent.py`
- `tests/test_command_output.py`
- `tests/test_controller.py`
- `tests/test_repo_init.py`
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
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_repo_init", "tests.test_adopt", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_repo_init", "tests.test_adopt"]` → exit 0
- `["python3", "-c", "import unittest, sys\nfor i in range(10):\n    suite = unittest.defaultTestLoader.loadTestsFromName('tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress')\n    result = unittest.TextTestRunner(verbosity=0).run(suite)\n    if not result.wasSuccessful():\n        print('FAILED run', i + 1)\n        sys.exit(1)\nprint('ALL-10-PASSED')"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_repo_init", "tests.test_adopt"]` → exit 0
- `["python3", "-c", "import subprocess, sys\ncmd = ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_command_output', 'tests.test_watchdog', 'tests.test_sandbox', 'tests.test_task_qa', 'tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole', 'tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project', 'tests.test_repo_init', 'tests.test_adopt']\nfor i in range(2):\n    p = subprocess.run(cmd, capture_output=True, text=True)\n    out = (p.stdout or '') + (p.stderr or '')\n    print('run', i + 2, 'rc', p.returncode)\n    print('\\n'.join(out.splitlines()[-4:]))\n    if p.returncode != 0:\n        print(out[-6000:])\n        sys.exit(1)"]` → exit 0
- `["tail", "-n", "6", "docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["grep", "-E", "-o", "\"target\": \"(edit_file|write_file)[^\"]*\"", "docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_repo_init", "tests.test_adopt"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_output", "tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output", "tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact", "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sandbox.DockerSandboxTest.test_a_successful_sandbox_command_keeps_its_complete_output", "tests.test_sandbox.DockerSandboxTest.test_a_successful_start_with_long_output_keeps_it_whole", "tests.test_sandbox.DockerSandboxTest.test_a_failed_sandbox_command_preserves_its_complete_output", "tests.test_sandbox.DockerSandboxTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_task_qa.TaskQATest.test_a_successful_test_command_keeps_its_complete_output", "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "tests.test_repo_init.RepoInitAgentTest.test_a_successful_long_command_keeps_its_complete_output", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_sandbox.SessionTest.test_a_successful_sandbox_command_keeps_its_complete_output", "tests.test_sandbox.SessionTest.test_a_successful_start_with_long_output_keeps_it_whole", "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_keeps_the_whole_diagnostic", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_controller", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project", "tests.test_repo_init", "tests.test_adopt"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_coding_agent", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_output", "tests.test_watchdog", "tests.test_sandbox", "tests.test_controller", "tests.test_task_qa", "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project", "tests.test_repo_init", "tests.test_adopt"]` → exit 0

## Final Test Output

```
running tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000166, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_a_page_outside_the_output_is_an_error (0.000s)
running tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output
passed tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output (0.000s)
running tests.test_command_output.PagingTest.test_an_empty_output_is_one_page
FORGEL_TEST_EVENT {"duration": 0.000138, "status": "passed", "test": "tests.test_command_output.PagingTest.test_a_shortened_view_names_the_rest_of_the_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_an_empty_output_is_one_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.8e-05, "status": "passed", "test": "tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_command_output.PagingTest.test_an_empty_output_is_one_page (0.000s)
running tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output
passed tests.test_command_output.PagingTest.test_pages_together_are_the_complete_output (0.000s)
running tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail
passed tests.test_command_output.PagingTest.test_the_last_page_carries_the_tail (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003002, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001338, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_failed_short_command_is_still_kept", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output
passed tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001446, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run
passed tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00176, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_long_commands_record_outlives_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record
passed tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest
FORGEL_TEST_EVENT {"duration": 0.000345, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_a_successful_short_command_leaves_no_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest (0.003s)
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records
FORGEL_TEST_EVENT {"duration": 0.002991, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_artifacts_are_pruned_to_the_kept_newest", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records (0.000s)
running tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it
FORGEL_TEST_EVENT {"duration": 0.000355, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_lives_in_the_project_records", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001303, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_artifact_outlives_the_store_that_wrote_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_start"}
running tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page
passed tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page (0.002s)
running tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts
FORGEL_TEST_EVENT {"duration": 0.001912, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_the_tail_is_reachable_page_by_page", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_start"}
passed tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001682, "status": "passed", "test": "tests.test_command_output.PreservedArtifactTest.test_two_failures_of_one_command_keep_separate_artifacts", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
FORGEL_TEST_EVENT {"duration": 0.000294, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000793, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.8e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000171, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000203, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.215s)
FORGEL_TEST_EVENT {"duration": 0.215375, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.218s)
FORGEL_TEST_EVENT {"duration": 0.217836, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000863, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.8e-05, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
FORGEL_TEST_EVENT {"duration": 0.000255, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.001s)
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
FORGEL_TEST_EVENT {"duration": 0.000581, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000293, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.274s)
FORGEL_TEST_EVENT {"duration": 0.273954, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.503s)
FORGEL_TEST_EVENT {"duration": 0.502537, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.736s)
FORGEL_TEST_EVENT {"duration": 0.736115, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094535, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093254, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.414s)
FORGEL_TEST_EVENT {"duration": 0.413757, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop (0.925s)
FORGEL_TEST_EVENT {"duration": 0.925118, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_returns_the_output_captured_up_to_the_stop", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.757s)
FORGEL_TEST_EVENT {"duration": 0.756708, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.631s)
FORGEL_TEST_EVENT {"duration": 0.630684, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole (0.190s)
FORGEL_TEST_EVENT {"duration": 0.190038, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_delivered_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output
passed tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output (0.101s)
FORGEL_TEST_EVENT {"duration": 0.101032, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099466, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.856s)
FORGEL_TEST_EVENT {"duration": 0.855916, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.640s)
FORGEL_TEST_EVENT {"duration": 0.640485, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.796s)
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
FORGEL_TEST_EVENT {"duration": 0.795644, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.665s)
FORGEL_TEST_EVENT {"duration": 0.664542, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.516s)
FORGEL_TEST_EVENT {"duration": 0.516319, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.086s)
FORGEL_TEST_EVENT {"duration": 1.086299, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.200s)
FORGEL_TEST_EVENT {"duration": 1.199532, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.279s)
FORGEL_TEST_EVENT {"duration": 0.278753, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.411s)
FORGEL_TEST_EVENT {"duration": 0.410832, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.726s)
FORGEL_TEST_EVENT {"duration": 0.726469, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.103s)
FORGEL_TEST_EVENT {"duration": 0.10304, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.414s)
FORGEL_TEST_EVENT {"duration": 0.413569, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.407s)
FORGEL_TEST_EVENT {"duration": 0.407028, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.412s)
FORGEL_TEST_EVENT {"duration": 0.411944, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.964s)
FORGEL_TEST_EVENT {"duration": 0.963804, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.411s)
FORGEL_TEST_EVENT {"duration": 0.411278, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.965s)
FORGEL_TEST_EVENT {"duration": 0.965364, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.596s)
FORGEL_TEST_EVENT {"duration": 0.595546, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.983s)
FORGEL_TEST_EVENT {"duration": 0.983177, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (1.612s)
FORGEL_TEST_EVENT {"duration": 1.611961, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.198s)
FORGEL_TEST_EVENT {"duration": 0.198396, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096339, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_start"}
passed tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001128, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_a_path_outside_projects_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_start"}
running tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path
passed tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001205, "status": "passed", "test": "tests.test_sandbox.DaemonPathTest.test_projects_root_maps_the_daemon_path", "type": "test_finish"}
running tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_start"}
passed tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home (0.001s)
running tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded
FORGEL_TEST_EVENT {"duration": 0.000973, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_an_unwritable_home_falls_back_to_the_forgel_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_start"}
passed tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000397, "status": "passed", "test": "tests.test_sandbox.DockerCliEnvironmentTest.test_endpoint_and_config_are_forwarded", "type": "test_finish"}
running tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others (0.000s)
running tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required
FORGEL_TEST_EVENT {"duration": 0.000367, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_allowlist_accepts_a_prefix_and_rejects_others", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_start"}
passed tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000435, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_an_image_or_build_is_required", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker
passed tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001223, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_build_context_is_passed_to_docker", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_start"}
running tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced
passed tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000414, "status": "passed", "test": "tests.test_sandbox.ImagePolicyTest.test_digest_pinning_is_enforced", "type": "test_finish"}
running tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_start"}
passed tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00036, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_unreachable_daemon_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_start"}
running tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported
passed tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000329, "status": "passed", "test": "tests.test_sandbox.SandboxAvailabilityTest.test_version_is_reported", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00073, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_command_the_judge_stops_ends_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output (0.104s)
FORGEL_TEST_EVENT {"duration": 0.104119, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output
passed tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code
FORGEL_TEST_EVENT {"duration": 0.001029, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failed_setup_command_delivers_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code (0.001s)
running tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container
FORGEL_TEST_EVENT {"duration": 0.000603, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_command_returns_its_exit_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container (0.001s)
running tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call
FORGEL_TEST_EVENT {"duration": 0.001016, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_failing_setup_stops_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001173, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_long_output_is_delivered_whole_and_the_same_on_every_call", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic (0.002s)
running tests.test_sandbox.SessionTest.test_a_successful_sandbox_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.002117, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_successful_sandbox_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_successful_sandbox_command_keeps_its_complete_output (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104614, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_successful_sandbox_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_a_successful_start_with_long_output_keeps_it_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_a_successful_start_with_long_output_keeps_it_whole", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_a_successful_start_with_long_output_keeps_it_whole (0.003s)
running tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected
FORGEL_TEST_EVENT {"duration": 0.003116, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_a_successful_start_with_long_output_keeps_it_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected (0.001s)
running tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository
FORGEL_TEST_EVENT {"duration": 0.000587, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_an_unknown_sibling_mount_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository (0.001s)
running tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled
FORGEL_TEST_EVENT {"duration": 0.000677, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_is_isolated_and_mounts_only_the_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled (0.000s)
running tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container
FORGEL_TEST_EVENT {"duration": 0.000376, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_container_names_are_stable_and_labelled", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00057, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_contract_env_is_passed_to_the_container", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly
passed tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000699, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_network_may_be_enabled_explicitly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_read_only_can_be_disabled
passed tests.test_sandbox.SessionTest.test_read_only_can_be_disabled (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00061, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_read_only_can_be_disabled", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000673, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_setup_runs_before_the_commands", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_start"}
running tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only
passed tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001107, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_sibling_repositories_are_mounted_read_only", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000603, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_container_is_stopped_on_exit", "type": "test_finish"}
running tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_start"}
passed tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000461, "status": "passed", "test": "tests.test_sandbox.SessionTest.test_the_sandbox_requires_one_repository", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_decision_is_parsed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_decision_is_parsed (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016183, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_decision_is_parsed", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output (0.192s)
FORGEL_TEST_EVENT {"duration": 0.191972, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole (0.019s)
running tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.018615, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_failure_context_carries_all_three_long_texts_whole", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision (0.015s)
running tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again
FORGEL_TEST_EVENT {"duration": 0.015057, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014184, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_non_json_answer_is_never_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008058, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_release_review_is_a_review_and_not_a_fix", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007304, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_review_rework_carries_the_reviewers_blocking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec
passed tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019123, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_stopped_release_carries_every_task_spec", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_start"}
running tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output
passed tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output (0.194s)
FORGEL_TEST_EVENT {"duration": 0.194429, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_a_transport_error_is_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_a_transport_error_is_retried (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015755, "status": "passed", "test": "tests.test_controller.ControllerTest.test_a_transport_error_is_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted
passed tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014031, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_agent_style_action_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision
passed tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013178, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_empty_decision_ends_the_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_start"}
running tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again
passed tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again (0.013s)
running tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision
FORGEL_TEST_EVENT {"duration": 0.013461, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unanswered_decision_ends_without_asking_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013594, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_ends_the_decision", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013532, "status": "passed", "test": "tests.test_controller.ControllerTest.test_an_unknown_operation_is_not_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again (0.014s)
running tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages
FORGEL_TEST_EVENT {"duration": 0.013988, "status": "passed", "test": "tests.test_controller.ControllerTest.test_dsml_markup_is_asked_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages (0.008s)
FORGEL_TEST_EVENT {"duration": 0.007602, "status": "passed", "test": "tests.test_controller.ControllerTest.test_every_operation_maps_for_both_stages", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_start"}
running tests.test_controller.ControllerTest.test_finish_is_a_progress_operation
passed tests.test_controller.ControllerTest.test_finish_is_a_progress_operation (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008188, "status": "passed", "test": "tests.test_controller.ControllerTest.test_finish_is_a_progress_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_start"}
running tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request
passed tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014602, "status": "passed", "test": "tests.test_controller.ControllerTest.test_invalid_decisions_do_not_repeat_the_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_start"}
running tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work
passed tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008159, "status": "passed", "test": "tests.test_controller.ControllerTest.test_rework_feedback_cannot_ask_for_artifact_work", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file (0.015s)
running tests.test_controller.ControllerTest.test_the_controller_can_page_the_context
FORGEL_TEST_EVENT {"duration": 0.014609, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_inspect_a_file", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_can_page_the_context (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014598, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_can_page_the_context", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads (0.018s)
FORGEL_TEST_EVENT {"duration": 0.017942, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only
passed tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only (0.008s)
FORGEL_TEST_EVENT {"duration": 0.00772, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_controller_run_tool_is_read_only", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_start"}
running tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions
passed tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions (0.019s)
running tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable
FORGEL_TEST_EVENT {"duration": 0.019402, "status": "passed", "test": "tests.test_controller.ControllerTest.test_the_task_context_carries_the_agent_state_and_actions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable (0.015s)
FORGEL_TEST_EVENT {"duration": 0.015261, "status": "passed", "test": "tests.test_controller.ControllerTest.test_three_transport_errors_stop_as_model_unavailable", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_tool_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_tool_markup_is_asked_again (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014156, "status": "passed", "test": "tests.test_controller.ControllerTest.test_tool_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ControllerTest.test_xml_markup_is_asked_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_start"}
passed tests.test_controller.ControllerTest.test_xml_markup_is_asked_again (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014604, "status": "passed", "test": "tests.test_controller.ControllerTest.test_xml_markup_is_asked_again", "type": "test_finish"}
running tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_start"}
passed tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation (0.000s)
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_controller.ReplanOperationTest.test_release_replan_is_a_controller_operation", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output (1.922s)
FORGEL_TEST_EVENT {"duration": 1.922011, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure
passed tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure (0.146s)
FORGEL_TEST_EVENT {"duration": 0.145686, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_declared_step_is_still_a_failure", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task (0.147s)
FORGEL_TEST_EVENT {"duration": 0.146887, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_task_test_fails_the_task", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa (0.143s)
FORGEL_TEST_EVENT {"duration": 0.142872, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_failing_test_command_fails_qa", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole (0.160s)
FORGEL_TEST_EVENT {"duration": 0.159717, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_long_failing_qa_output_reaches_the_failure_context_whole", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018911, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_missing_mobile_e2e_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_successful_test_command_keeps_its_complete_output", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_a_successful_test_command_keeps_its_complete_output
passed tests.test_task_qa.TaskQATest.test_a_successful_test_command_keeps_its_complete_output (1.903s)
FORGEL_TEST_EVENT {"duration": 1.903133, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_successful_test_command_keeps_its_complete_output", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository (0.245s)
FORGEL_TEST_EVENT {"duration": 0.245176, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_a_task_module_check_runs_in_the_task_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder
passed tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder (0.199s)
FORGEL_TEST_EVENT {"duration": 0.199456, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_e2e_failure_returns_to_the_coder", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016767, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_an_unavailable_mobile_e2e_is_not_a_code_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks
passed tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016349, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_documentation_only_task_skips_executable_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output
passed tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output (0.144s)
FORGEL_TEST_EVENT {"duration": 0.144, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_failure_feedback_carries_the_command_and_output", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment (0.137s)
FORGEL_TEST_EVENT {"duration": 0.136864, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_local_checks_do_not_inherit_forgel_environment", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks (0.139s)
FORGEL_TEST_EVENT {"duration": 0.139179, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_mounts_expose_sibling_repositories_to_checks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run
passed tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run (0.202s)
FORGEL_TEST_EVENT {"duration": 0.201754, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_only_the_tasks_changed_test_modules_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository
passed tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository (0.140s)
FORGEL_TEST_EVENT {"duration": 0.139695, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_checks_run_in_the_task_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_executed
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_executed (0.142s)
FORGEL_TEST_EVENT {"duration": 0.142254, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_executed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback
passed tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback (0.141s)
FORGEL_TEST_EVENT {"duration": 0.140932, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_task_test_command_is_the_fallback", "type": "test_finish"}
running tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green (0.015s)
running tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code
FORGEL_TEST_EVENT {"duration": 0.015328, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_project_flag_skips_e2e_and_keeps_the_task_green", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_start"}
passed tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code (0.091s)
FORGEL_TEST_EVENT {"duration": 0.090681, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_the_task_own_uncommitted_files_fail_qa_as_code", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_start"}
running tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped
passed tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015538, "status": "passed", "test": "tests.test_task_qa.TaskQATest.test_without_anything_to_run_qa_is_skipped", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole (0.567s)
FORGEL_TEST_EVENT {"duration": 0.566642, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project (0.395s)
FORGEL_TEST_EVENT {"duration": 0.394791, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project", "type": "test_finish"}
running tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project", "type": "test_start"}
passed tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project (0.386s)
FORGEL_TEST_EVENT {"duration": 0.385917, "status": "passed", "test": "tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project", "type": "test_finish"}
running tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001297, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_command_not_run_is_rejected", "type": "test_finish"}
running tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite (0.230s)
FORGEL_TEST_EVENT {"duration": 0.230401, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_new_repository_can_set_up_and_run_an_empty_suite", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted
passed tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096343, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_run_command_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_successful_long_command_keeps_its_complete_output
passed tests.test_repo_init.RepoInitAgentTest.test_a_successful_long_command_keeps_its_complete_output (0.095s)
FORGEL_TEST_EVENT {"duration": 0.095477, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_successful_long_command_keeps_its_complete_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command
passed tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099266, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_a_test_failure_still_counts_as_a_run_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_start"}
running tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written
FORGEL_TEST_EVENT {"duration": 0.001039, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_start"}
passed tests.test_repo_init.RepoInitAgentTest.test_an_existing_repository_cannot_be_written (0.001s)
running tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list
passed tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000511, "status": "passed", "test": "tests.test_repo_init.RepoInitAgentTest.test_no_model_client_returns_an_empty_list", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted (0.284s)
FORGEL_TEST_EVENT {"duration": 0.284067, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_a_contract_without_a_unit_test_step_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_add_repository_records_dependencies
passed tests.test_adopt.AdoptTest.test_add_repository_records_dependencies (0.768s)
FORGEL_TEST_EVENT {"duration": 0.767508, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_add_repository_records_dependencies", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths (0.262s)
FORGEL_TEST_EVENT {"duration": 0.261712, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_artifacts_do_not_contain_local_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place
passed tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place (0.282s)
FORGEL_TEST_EVENT {"duration": 0.282485, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_adopt_links_the_source_folder_in_place", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent
passed tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent (0.236s)
FORGEL_TEST_EVENT {"duration": 0.235877, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_an_occupied_proposal_is_sent_back_to_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback
passed tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback (0.722s)
FORGEL_TEST_EVENT {"duration": 0.722261, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_brownfield_sync_accept_and_rollback", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created
passed tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007064, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_credentials_are_rejected_before_a_project_is_created", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared
passed tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared (0.598s)
FORGEL_TEST_EVENT {"duration": 0.598324, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_dependency_edges_can_be_changed_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected
passed tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected (0.446s)
FORGEL_TEST_EVENT {"duration": 0.446396, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_duplicate_or_self_dependency_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back
passed tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back (0.719s)
FORGEL_TEST_EVENT {"duration": 0.718944, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_linked_siblings_are_synced_and_rolled_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_local_environment_content_is_refused
passed tests.test_adopt.AdoptTest.test_local_environment_content_is_refused (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063075, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_environment_content_is_refused", "type": "test_finish"}
running tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_start"}
passed tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin (0.243s)
FORGEL_TEST_EVENT {"duration": 0.243428, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_local_folder_name_is_the_default_without_origin", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent
passed tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent (0.249s)
FORGEL_TEST_EVENT {"duration": 0.249272, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_occupied_paths_use_the_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos
passed tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos (0.450s)
FORGEL_TEST_EVENT {"duration": 0.450368, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_metadata_lists_both_repos", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder
passed tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder (0.269s)
FORGEL_TEST_EVENT {"duration": 0.268974, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_project_name_comes_from_the_remote_not_the_folder", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent
passed tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent (0.247s)
FORGEL_TEST_EVENT {"duration": 0.246566, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_standard_paths_need_no_layout_agent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository
passed tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository (0.509s)
FORGEL_TEST_EVENT {"duration": 0.508844, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_state_can_move_to_a_separate_repository", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_start"}
running tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories
passed tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories (0.066s)
FORGEL_TEST_EVENT {"duration": 0.065809, "status": "passed", "test": "tests.test_adopt.AdoptTest.test_template_projects_reject_added_repositories", "type": "test_finish"}

----------------------------------------------------------------------
Ran 168 tests in 34.970s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 168, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: src/forgel/command_output.py — Inspect the durable command output store to extend it to successful long outputs
- read_file: src/forgel/watchdog.py — Inspect keep_failed_output and where command output is captured
- search_files: CommandOutputStore|preserve|keep_failed_output|command_output @ src/forgel — Find all store usage and preservation hooks across execution paths
- read_file: src/forgel/sandbox.py — Inspect sandbox preservation logic and command execution paths
- read_file: tests/test_command_output.py — Inspect existing tests for the command output store
- read_file: src/forgel/sandbox.py — Inspect sandbox setup and test-run command paths
- read_file: src/forgel/controller.py — Inspect controller command execution and preservation
- read_file: src/forgel/coding_agent.py — Inspect coding-agent command execution preserve setup
- read_file: src/forgel/orchestrator.py — Inspect orchestrator command runner preserve pass-through
- search_files: def _cap|_cap\(|_cap_observation @ src/forgel — Check that no character cut remains on command output paths
- read_file: src/forgel/coding_agent.py — Inspect coding-agent cap and preserved evidence helpers
- search_files: def preserve|page_count|PAGE_CHARS @ src/forgel — Locate page-size definition and preserve call sites
- search_files: command-output|CommandOutputStore|\.artifacts\(\)|\.latest\(\)|preserve @ tests — Find tests touching preserved command output to extend without breaking assertions
- read_file: tests/test_watchdog.py — Inspect existing preservation tests for watchdog
- read_file: tests/test_sandbox.py — Inspect sandbox preservation tests
- read_file: tests/test_coding_agent.py — Inspect coding-agent command output preservation test
- read_file: tests/test_task_qa.py — Inspect QA preservation test
- read_file: tests/test_controller.py — Inspect controller preservation test
- read_file: src/forgel/coding_agent.py — Check whether coding-agent observation cap still cuts
- read_file: src/forgel/controller.py — Check controller observation cap implementation
- read_file: src/forgel/coding_agent.py — Inspect coding-agent execute run handling
- read_file: src/forgel/repo_init.py — Check repository-init command path uses the watched runner with preservation
- read_file: src/forgel/orchestrator.py — Check orchestrator paths pass the preservation store
- read_file: src/forgel/task_qa.py — Check QA test-running path passes the preservation store
- read_file: src/forgel/adopt.py — Check adoption command path passes the preservation store
- read_file: tests/test_sandbox.py — Inspect sandbox test fixtures and fake command behaviors
- search_files: BEGIN-MARKER|tail|complete_output|long @ tests/test_repo_init.py — Find existing long-output tests for repository setup path
- search_files: def test_|def _task|class .*Test @ tests/test_task_qa.py — Locate QA test helpers and test style
- search_files: def test_.*output|BEGIN-MARKER|_tool_observation @ tests/test_controller.py — Locate controller test style for run observations
- search_files: def test_|run_command|outputs @ tests/test_repo_init.py — Inspect repo-init tests for command execution coverage
- read_file: tests/test_task_qa.py — Read QA long output and preservation tests
- read_file: tests/test_controller.py — Read controller run observation test setup
- read_file: tests/test_coding_agent.py — Read coding-agent command output test setup
- edit_file: src/forgel/command_output.py — Describe durable storage of any long command output, not only failures
- edit_file: src/forgel/command_output.py — Let the store keep successful outputs longer than one page as well as failures
- edit_file: src/forgel/command_output.py — Keep the read docstring accurate for stored records of any command
- edit_file: src/forgel/watchdog.py — Document durable preservation of long successful output in the runner
- edit_file: src/forgel/watchdog.py — Preserve successful long command output through the same store hook
- edit_file: src/forgel/watchdog.py — Update the stopped-command call site to the renamed preservation hook
- edit_file: src/forgel/watchdog.py — Update the hung-command call site to the renamed preservation hook
- edit_file: src/forgel/watchdog.py — Update the finished-command call site to the renamed preservation hook
- edit_file: src/forgel/sandbox.py — Let a successful sandbox start keep output longer than one page too
- read_file: tests/test_watchdog.py — Inspect watchdog test helper to add a successful long-command test
- read_file: tests/test_controller.py — Inspect controller test class setup
- read_file: tests/test_coding_agent.py — Inspect coding-agent test imports and fixtures
- read_file: tests/test_task_qa.py — Check expected status for a passing QA test command
- read_file: tests/test_task_qa.py — Check QA test setup and task helper
- read_file: tests/test_controller.py — Check controller test setup and layout fixture
- read_file: tests/test_repo_init.py — Inspect repo-init test structure to add a successful long-command storage test
- search_files: class RepoInitAgent|def __init__|self.outputs @ src/forgel/repo_init.py — Check RepoInitAgent constructor for output store injection
- edit_file: tests/test_command_output.py — Cover storing successful long output and skipping short successful output
- edit_file: tests/test_watchdog.py — Cover a successful long command keeping a complete durable record
- edit_file: tests/test_sandbox.py — Exercise a successful long sandbox command through the real watched runner
- edit_file: tests/test_sandbox.py — Assert the durable record of a successful long sandbox command holds the tail
- edit_file: tests/test_sandbox.py — Assert a successful sandbox start with long output leaves the whole record
- search_files: def _read_only_command @ src/forgel/controller.py — Check allowed controller commands for the success test
- read_file: src/forgel/controller.py — Read controller read-only command rules
- read_file: src/forgel/controller.py — Read rest of controller read-only command validation
- read_file: src/forgel/repo_init.py — Confirm RepoInitAgent constructor parameters for the test
- edit_file: tests/test_coding_agent.py — Cover durable record of a successful long coding-agent command
- edit_file: tests/test_task_qa.py — Cover durable record of a successful long test-running command
- edit_file: tests/test_controller.py — Cover durable record of a successful long controlling-agent command
- edit_file: tests/test_repo_init.py — Import the command output store for the repository setup test
- edit_file: tests/test_repo_init.py — Cover durable record of a successful long repository-setup command
- run: ['python3', '-m', 'unittest', 'tests.test_command_output', 'tests.test_watchdog.WatchedCommandTest.test_a_successful_long_command_keeps_its_complete_output', 'tests.test_watchdog.WatchedCommandTest.test_a_successful_short_command_leaves_no_artifact', 'tests.test_watchdog.WatchedCommandTest.test_a_failed_command_keeps_its_complete_output_as_an_artifact', '-v'] — Verify the store and watchdog preservation behavior for successful and failed commands
- run: ['python3', '-m', 'unittest', 'tests.test_sandbox.DockerSandboxTest.test_a_successful_sandbox_command_keeps_its_complete_output', 'tests.test_sandbox.DockerSandboxTest.test_a_successful_start_with_long_output_keeps_it_whole', 'tests.test_sandbox.DockerSandboxTest.test_a_failed_sandbox_command_preserves_its_complete_output', 'tests.test_sandbox.DockerSandboxTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic', 'tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project', 'tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project', 'tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole', 'tests.test_task_qa.TaskQATest.test_a_successful_test_command_keeps_its_complete_output', 'tests.test_task_qa.TaskQATest.test_a_failed_test_command_keeps_its_complete_output', 'tests.test_controller.ControllerTest.test_a_successful_controller_run_keeps_its_complete_output', 'tests.test_controller.ControllerTest.test_a_failed_controller_run_keeps_its_complete_output', 'tests.test_repo_init.RepoInitAgentTest.test_a_successful_long_command_keeps_its_complete_output', '-q'] — Verify durable storage of long successful output on sandbox, coder, QA, controller and repo-setup paths
- search_files: ^class .*Test @ tests/test_sandbox.py — Find the correct sandbox session test class name
- run: ['python3', '-m', 'unittest', 'tests.test_sandbox.SessionTest.test_a_successful_sandbox_command_keeps_its_complete_output', 'tests.test_sandbox.SessionTest.test_a_successful_start_with_long_output_keeps_it_whole', 'tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_preserves_its_complete_output', 'tests.test_sandbox.SessionTest.test_a_sandbox_that_refuses_to_start_keeps_the_whole_diagnostic', 'tests.test_sandbox.SessionTest.test_a_failed_sandbox_command_keeps_the_whole_diagnostic', '-q'] — Run sandbox success and failure preservation tests with the right class
- run: ['python3', '-m', 'unittest', 'tests.test_controller', 'tests.test_command_output', 'tests.test_watchdog', 'tests.test_sandbox', 'tests.test_task_qa', 'tests.test_coding_agent.CodingAgentTest.test_a_command_output_is_delivered_whole', 'tests.test_coding_agent.CodingAgentTest.test_a_failed_command_keeps_its_complete_output_in_the_project', 'tests.test_coding_agent.CodingAgentTest.test_a_successful_long_command_is_kept_in_the_project', 'tests.test_repo_init', 'tests.test_adopt'] — Run the declared task test command with the new test included
- search_files: keep_failed_output @ . — Confirm no stale reference to the renamed preservation hook remains
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Confirm the changed modules compile cleanly
- run: ['python3', '-c', "import json, re\npaths = set()\nfor line in open('docs/program/agent/20261223163325_stop-cutting-command-output-by-character.transcript.jsonl', encoding='utf-8'):\n    row = json.loads(line)\n    target = row.get('target') or ''\n    m = re.match(r'(?:edit_file|write_file)[^:]*: (.+)', target)\n    if m:\n        paths.add(m.group(1).strip())\nprint('\\n'.join(sorted(paths)))"] — List files edited in earlier attempts of this task for the completion report
- recall — Check which files the earliest attempts of this task edited for the completion list
- recall — Confirm whether any file edits happened in the remaining early steps
- run: ['python3', '-m', 'unittest', 'tests.test_coding_agent', '-q'] — Verify the coding-agent module still passes with successful long-command records enabled
