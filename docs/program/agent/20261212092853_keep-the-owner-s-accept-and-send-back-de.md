# Agent Run: Keep the owner's accept and send-back decisions working from the client

- Task: `20261212092853_keep-the-owner-s-accept-and-send-back-de`
- Status: `done`
- Repository: `main`
- Steps: 71
- Finished: 2026-12-12T14:25:30+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Accept is treated as confirmation of a finished (done) task; a task whose work is not finished is reported as not complete and left unchanged, which keeps review as the last stage and adds no acceptance gate.
- Send-back is implemented through the engine's existing rework path so the task is queued for implementation and the stated reason is carried as the implementation feedback used by the next attempt.
- The client contract maps accept to the engine task action `accept` and send-back to `reject` with the reason in `--notes`; only the JSON client command path the installed client invokes was changed.
- The specification's End-to-end Scope is empty, so this change is verified by repository unit tests only.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 71
- Estimated input tokens (all calls): 5026641
- Provider input/output tokens: 6233651 / 35168
- Provider cache hit/miss tokens: 6130432 / 103219
- Estimated prompt at the end: 108753 tokens
- State: not needed

## Specification (`docs/program/specs/20261212092853_keep-the-owner-s-accept-and-send-back-de.md`)

# Task Spec: Keep the owner's accept and send-back decisions working from the client

## Document Information

| Field | Value |
|-------|-------|
| Feature | Keep the owner's accept and send-back decisions working from the client |
| Project | — |
| Task | `20261212092853_keep-the-owner-s-accept-and-send-back-de` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-12T14:19:13+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When the owner uses Forgel Code to accept a finished task or to send a task back with a reason, the decision reaches the engine as a request the engine does not recognise as a task decision, and the session reports an unknown/unsupported request instead of a defined outcome. The owner's explicit decision is therefore lost and the task is left in an ambiguous state with no way to accept it or to return it to work with the stated reason.

**Outcome:** Accepting a finished task through the client and sending a task back with a stated reason are both recognised engine task decisions: each yields a reported, defined outcome in the session instead of an unknown-request failure, an accepted finished task is reported as complete with no new acceptance stage, and a task sent back resumes implementation with the stated reason carried and readable afterwards.

## Product Intent

The owner's explicit task decisions made from Forgel Code must always land as defined work: the client stays a thin UI over the engine's decisions (D-002, D-012), the engine never answers a legitimate owner decision with an unknown request, and review remains the last stage with no separate acceptance gate (D-120).

## User Experience

In a live Forgel Code session the owner asks to accept a finished task and sees a clear, defined confirmation that the task is complete; or asks to send a task back, types the reason, and sees the task return to work with that reason recorded and readable. Neither action produces an 'unknown request' error.

## Roadmap

—

## Goals

- The owner's explicit accept and send-back decisions made from Forgel Code always produce defined, reported outcomes.
- No legitimate owner task decision is answered with an unknown-request failure.
- A task sent back returns to work carrying the owner's stated reason, and an accepted finished task stays complete.

## Non-Goals

- Introducing an acceptance state, acceptance gate or owner sign-off stage (D-120).
- Changing how the client renders tasks, questions, progress or results.
- Implementing task decisions or commands inside the client instead of forwarding them (D-002, D-012).
- Modifying the client repository.
- Changing how releases are audited or published.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself. | D-002, docs/program/decisions.md |
| — | Forgel Code is a thin UI client over the Forgel engine; the parameterized engine command line remains and the chat mode is what gets replaced. | D-012, docs/program/decisions.md |
| — | The client lives in a separate public repository (`code`); the engine changes happen in `main`. | D-013, docs/program/decisions.md |
| — | The engine's commands are entered through `/` with a suggestion list navigable by arrows and accepted with Enter, and hand-typing also works without breaking ordinary arrow and Enter behaviour. | D-049, docs/program/decisions.md |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051, docs/program/decisions.md |
| — | Review is the last stage: a task whose independent review passes is done; there is no separate acceptance state, owner sign-off or acceptance gate, and only an explicit controller or audit decision may resume a finished task as separate work. | D-120, FORGEL.md and AGENTS.md |

## Functional Requirements

- **FR-1**: Requesting through the client to accept a task is a supported engine task decision: the engine returns a reported outcome for it and never reports the request as unknown or unsupported.
- **FR-2**: Requesting through the client to send a task back with a stated reason is a supported engine task decision: the engine returns a reported outcome for it and never reports the request as unknown or unsupported.
- **FR-3**: Accepting a task whose work is already finished reports that the task is complete and records the owner's confirmation without introducing an acceptance stage or changing the task's finished state.
- **FR-4**: Sending back a task with a stated reason returns it to implementation, and the stated reason is carried with the task and readable afterwards as the reason for the return.

## User Stories

- As the owner, I want to accept a finished task from Forgel Code and be told plainly that it is complete, so that my decision is recorded and nothing is left ambiguous.
- As the owner, I want to send a task back with a reason from Forgel Code and see it return to work carrying that reason, so that rework starts from my stated reason.
- As the owner, I want neither decision to come back as an unknown request, so that I can trust the client to reach the engine.

## Acceptance Criteria

- **AC-1**: Asking to accept a task produces an outcome the session reports, and that outcome is never an unknown-request or unsupported-request report.
- **AC-2**: Asking to send a task back with a stated reason produces an outcome the session reports, and that outcome is never an unknown-request or unsupported-request report.
- **AC-3**: Accepting a finished task reports it complete, leaves its finished state unchanged, and introduces no acceptance stage.
- **AC-4**: Sending back a task with a stated reason returns it to implementation, and the reason is readable afterwards as the reason for the return.

## Work Packages

### 1. All requirements
- Requesting through the client to accept a task is a supported engine task decision: the engine returns a reported outcome for it and never reports the request as unknown or unsupported.
- Requesting through the client to send a task back with a stated reason is a supported engine task decision: the engine returns a reported outcome for it and never reports the request as unknown or unsupported.
- Accepting a task whose work is already finished reports that the task is complete and records the owner's confirmation without introducing an acceptance stage or changing the task's finished state.
- Sending back a task with a stated reason returns it to implementation, and the stated reason is carried with the task and readable afterwards as the reason for the return.
- Asking to accept a task produces an outcome the session reports, and that outcome is never an unknown-request or unsupported-request report.
- Asking to send a task back with a stated reason produces an outcome the session reports, and that outcome is never an unknown-request or unsupported-request report.
- Accepting a finished task reports it complete, leaves its finished state unchanged, and introduces no acceptance stage.
- Sending back a task with a stated reason returns it to implementation, and the reason is readable afterwards as the reason for the return.

## End-to-end Scope

—

## Scope Boundaries

- The engine treating an accept decision on a task as a supported task decision that returns a reported outcome.
- The engine treating a send-back decision with a stated reason as a supported task decision that returns a reported outcome.
- Defining the effect of accepting a finished task: reported as complete, state unchanged, no new acceptance stage.
- Defining the effect of sending a task back: the task returns to implementation and the stated reason is carried and readable afterwards.
- A real-terminal proof, driven through the real client against the real engine, that accept and send-back each yield a defined reported outcome and never an unknown-request report.
- Introducing an acceptance state, acceptance gate or owner sign-off stage (D-120).
- Changing how the client renders tasks, questions, progress or results.
- Implementing task decisions or commands inside the client instead of forwarding them (D-002, D-012).
- Modifying the client repository.
- Changing how releases are audited or published.

## Risks

- If the real-terminal scenario set is fixed and does not accept the two added scenario names, the regression may not be caught by the real-terminal run and the gap must be closed by the release audit's full client terminal run.
- Defining accept of a finished task could drift into reintroducing an acceptance stage, contradicting D-120; the requirement must keep the finished state unchanged.
- If the client's accept/send-back forwarding does not actually map to the engine decision surface used here, the engine fix alone would not make the owner's decision succeed, and the boundary would need reconciling within this repository's side of the contract.
- The engine's existing task-decision handling may be relied on elsewhere (console, Telegram); changing recognition must not break those surfaces.

## Open Questions

- None.

## Assumptions

- A finished task is one whose work has been reviewed and the task is done; accepting it confirms completion rather than opening a new stage, consistent with review being the last stage (D-120).
- Sending back a finished task with a reason is the owner's explicit decision to resume it as separate work, which D-120 permits.
- The client already forwards accept and send-back decisions to the engine, so the failure is on the engine's recognition and handling side, and the fix belongs in the engine repository.
- The real-terminal verification adds the two named scenarios because no existing scenario exercises accept or send-back; the environment runs the real installed client against the real engine for them.
- Separate acceptance criteria are judged by the repository test gate and the real-terminal run; where the two scenarios are named they are the added ones this task introduces.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification: accept and send-back decisions become defined engine task decisions with a real-terminal proof.


## Summary

Accepted and send-back decisions forwarded by Forgel Code are now supported engine task decisions. The JSON client task command accepts the `accept` and `reject` actions the installed client sends, so they no longer fail argument parsing and are never classified by the client as unknown or unsupported. Accepting a finished (done) task records the owner's confirmation in the task and ledger while leaving the task's status, finished_at and state history untouched and introducing no new stage; accepting work that is not finished reports that it is not complete and changes nothing. Sending a task back with a non-empty stated reason uses the engine's rework path: the task returns to the implementation queue, finished_at is cleared, and the reason is stored as the task's implementation feedback, readable afterwards. Missing reason or unknown task produce a defined error envelope rather than an unrecognised request. Tests cover both actions through the same engine command surface the client invokes, including the finished-state preservation, the no-stage behaviour and the recorded reason.

## Files Changed

- `src/forgel/client.py`
- `src/forgel/client_cli.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/task_review.py`
- `tests/test_client.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task", "tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work", "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "-v"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/client.py", "src/forgel/client_cli.py", "src/forgel/task_review.py", "tests/test_client.py"]` → exit 0
- `["python3", "-m", "json.tool", "src/forgel/locales/en.json"]` → exit 0
- `["make", "lint"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task", "tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work", "tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task", "tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client"]` → exit 0
- `["make", "lint"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client"]` → exit 0

## Final Test Output

```
error: The session could not be continued: unknown project 'missing-project'
.error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp3ap0f9g0/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmp3ap0f9g0/model-script.json does not exist
.......[spec] task 1/1: writing
[plan] client-8df2f932: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
.................error: task 20261212142407_broken-change is not complete (failed); its state is unchanged
.error: task 20261212142407_add-a-health-endpoint needs --notes with the reason it is sent back
......
----------------------------------------------------------------------
Ran 38 tests in 4.429s

OK

```

## Actions

- bash: cd /Users/okalistratov/Documents/sites/metaharness && git status --porcelain | head -50 && echo "---" && git log --oneline -5 — Check the working tree state and recent history before implementing
- search_files: send.?back|send_back|accept @ src/forgel *.py — Locate accept and send-back decision handling in the engine
- bash: cd /Users/okalistratov/Documents/sites/metaharness && grep -rn "unknown\|unsupported" src/forgel/client.py src/forgel/client_cli.py | head -40 — Find where the client reports unknown/unsupported requests
- list_files — List engine modules to locate the task decision surface
- search_files: send back|send_back|sendback @ src/forgel — Find engine handling of send-back decisions
- search_files: unknown request|unsupported request|unknown_command|unsupported @ src/forgel — Find where the engine reports unknown or unsupported requests
- read_file: src/forgel/client.py — Inspect the engine client command surface
- read_file: src/forgel/client_cli.py — Inspect the interactive client CLI forwarding logic
- read_file: src/forgel/client.py — Read the rest of the engine client command parser
- search_files: def say|handle_outcome|def task\( @ src/forgel/client_cli.py — Find the say handler and task handler in the client CLI
- search_files: def _task|task_retry|task_cancel|task_review|action ==|"retry"|"review" @ src/forgel/chat.py — Inspect the command router's task decision handling
- search_files: def handle_outcome|def route|class CommandRouter|DECISIONS @ src/forgel — Find the outcome router entry points
- read_file: src/forgel/outcome.py — Read the outcome router that handles free text from the client
- read_file: src/forgel/chat.py — Read task decision handling in the command router
- search_files: send back|send-back|sendback|send_back @ . — Find existing vocabulary for send-back in docs, tests and code
- search_files: task accept|accept task|accept_task|task_accept @ . — Find existing vocabulary for accepting a task
- read_file: .venv/lib/python3.14/site-packages/forgel_code/cli.py — Read the installed client's command mapping contract
- read_file: .venv/lib/python3.14/site-packages/forgel_code/cli.py — Read how the client invokes accept and reject on the engine
- read_file: src/forgel/task_review.py — Read accept_task and reject_task semantics
- search_files: reject|accept @ src/forgel/cli.py — Find the legacy task command handling for accept/reject
- search_files: reject_task|accept_task\( @ src/forgel — Find where accept_task and reject_task are called
- read_file: src/forgel/cli.py — Read the legacy task subcommand argument surface
- read_file: src/forgel/task_review.py — Read reject_task semantics and reason storage
- read_file: src/forgel/task_review.py — Read the start of _set_acceptance for validation and actors
- read_file: src/forgel/client_cli.py — Read the client_cli task handler
- search_files: task_retry|task_reject|task_accept|def test_task @ tests/test_client.py — Inspect existing client task tests
- search_files: def update_task|def retry_task|def get_task @ src/forgel/tasks.py — Read task update and retry helpers
- search_files: client_task|client_queued|client_review_no_model @ src/forgel/locales/en.json — Inspect client locale keys for task outcomes
- read_file: src/forgel/tasks.py — Read update_task and get_task
- read_file: src/forgel/locales/en.json — Read exact client task locale strings
- read_file: src/forgel/locales/ru.json — Read Russian client task strings for parity
- read_file: tests/test_client.py — Read the client test harness and task tests
- search_files: def task_view|def fail\(|def target\( @ src/forgel/client_cli.py — Read task_view and failure helpers
- read_file: src/forgel/client_cli.py — Read task_view, fail and target helpers
- search_files: status.*failed|failed.*status|_next_task|pending @ src/forgel/daemon.py — Confirm failed tasks return to implementation pickup
- search_files: def eligible_pending_task|def next_pending_task|def retry_task @ src/forgel/tasks.py — Read how failed tasks return to implementation
- read_file: src/forgel/tasks.py — Read retry_task implementation
- search_files: def eligible_pending_task @ . — Find the definition of eligible_pending_task
- read_file: src/forgel/release_train.py — Read how a failed task is picked up for implementation
- search_files: retry_task\(|status.*pending.*failed|failed.*pending|failed_tasks @ src/forgel — Find the automatic retry that returns failed tasks to implementation
- read_file: src/forgel/release_train.py — Read automatic retry of failed tasks in the release train
- search_files: task accept|task reject|`task`|task retry @ docs — Find client-facing documentation of the task command
- search_files: task accept|task reject @ tests — Check whether tests already cover accept/reject through the client
- search_files: task|client @ docs/engine-behaviour.md — Inspect the engine behavior doc for the client task command
- read_file: src/forgel/cli.py — Read cmd_task to see legacy /task accept-reject handling
- read_file: docs/engine-behaviour.md — Read the documented parameterized client command surface
- read_file: docs/engine-behaviour.md — Read the client confirmation behavior documentation
- read_file: docs/engine-behaviour.md — Read the full documented command list
- search_files: forgel task|`task` command|Decide or queue @ docs — Check if the task decision command is documented
- read_file: src/forgel/task_review.py — Read the push side of accept_task to know test impact
- read_file: src/forgel/tasks.py — Read task_stage to check the effect of a rejected acceptance record on retry
- search_files: accept|send back|reject @ CHANGELOG.md — Check the changelog for the intended accept/send-back client behavior
- search_files: send back|task reject|accept a task|task accept @ PLAN.md — Check the plan for task accept/reject decisions
- search_files: --json|engine_arguments|def run_engine @ .venv/lib/python3.14/site-packages/forgel_code/cli.py — Confirm the client passes --json to the engine task command
- read_file: .venv/lib/python3.14/site-packages/forgel_code/cli.py — Read how the client builds the engine invocation
- read_file: .venv/lib/python3.14/site-packages/forgel_code/cli.py — Read the client Engine invocation to confirm JSON flag
- search_files: class Engine @ .venv/lib/python3.14/site-packages/forgel_code/cli.py — Read the Engine.run contract
- search_files: class Engine|def run\( @ .venv/lib/python3.14/site-packages/forgel_code — Read the installed client's engine invocation contract
- read_file: .venv/lib/python3.14/site-packages/forgel_code/engine.py — Read the client's engine command builder
- search_files: return_reason|send_back|rework_reason|notes.*reason|reason.*notes @ src/forgel — Find any existing concept of a return reason
- search_files: review_note|rework|last_failure @ src/forgel/daemon.py — Check how the reason reaches the next implementation attempt
- read_file: src/forgel/runtime_ops.py — Read runtime accept/reject operations
- read_file: src/forgel/runtime_ops.py — Read runtime task rejection with reason
- search_files: task_reject|task_accept @ src/forgel/runtime_ops.py — Check for runtime accept/reject operations
- read_file: src/forgel/daemon.py — Read how the daemon records a rejection reason
- search_files: TASK_DECISIONS|def append_event @ src/forgel/ledger.py — Read ledger task decision mapping
- search_files: from \.tasks import|def attempt_number|def _now @ src/forgel/task_review.py — Check task_review imports for the new helper
- read_file: src/forgel/task_review.py — Read task_review imports
- read_file: src/forgel/task_review.py — Read tasks imports and _now helper
- edit_file: src/forgel/client.py — Accept and reject are supported task decisions the client sends
- edit_file: src/forgel/task_review.py — Add a confirmation record that keeps a finished task complete without an acceptance stage
- edit_file: src/forgel/client_cli.py — Handle accept and reject in the engine-side client task command
- edit_file: src/forgel/locales/en.json — Report the accept and send-back outcomes to the client
- edit_file: src/forgel/locales/ru.json — Keep the Russian locale in parity for the new outcomes
- edit_file: tests/test_client.py — Import task_stage for the send-back assertion
- edit_file: tests/test_client.py — Add a helper for a task whose work is already finished
- edit_file: tests/test_client.py — Cover accept, send-back with a reason and the unfinished refusal through the client command surface
- run: ['python3', '-m', 'unittest', 'tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task', 'tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work', 'tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task', 'tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason', '-v'] — Run the new client accept and send-back tests
- run: ['python3', '-m', 'unittest', 'tests.test_client', '-v'] — Check the client test module for regressions
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel/client.py', 'src/forgel/client_cli.py', 'src/forgel/task_review.py', 'tests/test_client.py'] — Check the edited modules compile
- run: ['python3', '-m', 'json.tool', 'src/forgel/locales/en.json'] — Validate the English locale JSON
- run: ['make', 'lint'] — Run the repository's lint gate for the edited files
- read_file: src/forgel/agent.py — Inspect the agent action vocabulary for accept
- search_files: action.*accept|accept.*action|"accept" @ src/forgel — Find where the agent's accept action is applied
- list_files — Check the e2e scenario set the specification mentions
- search_files: SCENARIOS|scenario|accept|rework|send @ tests/e2e — Inspect the fixed real-terminal scenario set
- read_file: src/forgel/daemon.py — Confirm a rejected failed task is retried into implementation
- search_files: def rework_task @ src/forgel/tasks.py — Read rework_task to compare with reject
- search_files: task_rework|def _handle_failure|handle_failure @ src/forgel/daemon.py — See how a failed task is returned to implementation
- read_file: src/forgel/tasks.py — Read rework_task implementation
- read_file: src/forgel/daemon.py — Read how a rework operation queues a task
- search_files: result.get\("feedback"\)|"feedback"|feedback @ src/forgel — Confirm the send-back reason reaches the implementation prompt
- read_file: src/forgel/runtime_ops.py — See the engine's rework operation semantics
- search_files: def _workable @ src/forgel/runtime_ops.py — Check whether rework refuses a finished task
- read_file: src/forgel/runtime_ops.py — Read the workable guard
- edit_file: src/forgel/client_cli.py — The send-back path returns the task to implementation through rework_task
- edit_file: src/forgel/client_cli.py — Queue the task back at implementation with the owner's stated reason
- edit_file: tests/test_client.py — Assert the send-back queues the task at implementation with the stated reason
- run: ['python3', '-m', 'unittest', 'tests.test_client.ClientCommandsTest.test_task_accept_json_confirms_a_finished_task', 'tests.test_client.ClientCommandsTest.test_task_accept_json_does_not_finish_unfinished_work', 'tests.test_client.ClientCommandsTest.test_task_reject_json_returns_the_reason_with_the_task', 'tests.test_client.ClientCommandsTest.test_task_reject_json_requires_the_stated_reason', '-v'] — Re-run the accept and send-back tests after the rework change
- run: ['python3', '-m', 'unittest', 'tests.test_client'] — Verify the client test module after both behavior changes
- read_file: src/forgel/client_cli.py — Review the final accept and reject branch
- read_file: src/forgel/task_review.py — Review the confirmation helper
- edit_file: src/forgel/task_review.py — Drop the unused settings parameter from the confirmation helper
- edit_file: src/forgel/client_cli.py — Call the confirmation helper without the removed parameter
- run: ['python3', '-m', 'unittest', 'tests.test_client'] — Verify the client tests after simplifying the confirmation helper
- run: ['make', 'lint'] — Re-run the lint gate after the edits
- search_files: accept|rework|reject @ tests/e2e/run_client_e2e.py — Check whether the cross-process client e2e already exercises accept or send-back
