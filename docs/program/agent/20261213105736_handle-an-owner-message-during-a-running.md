# Agent Run: Handle an owner message during a running release without interrupting the iteration

- Task: `20261213105736_handle-an-owner-message-during-a-running`
- Status: `done`
- Repository: `main`
- Steps: 170
- Finished: 2026-12-13T14:03:56+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The 'is a working cycle running' guard keeps its meaning for the ingest side (a message that arrives while the engine works is kept); only the boundary take-up acts, and it does so without consulting that guard, because the engine's lease and the project's work in progress outlive the cycle that just closed.
- A waiting message is still taken up one by one in arrival order within the boundary pass, and the same pass continues with the project's remaining work.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 170
- Estimated input tokens (all calls): 15577209
- Provider input/output tokens: 21566707 / 90642
- Provider cache hit/miss tokens: 21354752 / 211955
- Estimated prompt at the end: 95586 tokens
- State: not needed

## Specification (`docs/program/specs/20261213105736_handle-an-owner-message-during-a-running.md`)

# Task Spec: Handle an owner message during a running release without interrupting the iteration

## Document Information

| Field | Value |
|-------|-------|
| Feature | Handle an owner message during a running release without interrupting the iteration |
| Project | — |
| Task | `20261213105736_handle-an-owner-message-during-a-running` |
| Plan | `20261213103833_size-a-large-product-request-by-volume-i` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T10:57:36+00:00 |
| Source | Plan `20261213103833_size-a-large-product-request-by-volume-i` |
| Author | Forgel requirements writer |

## Research

—

## Overview

While a release runs, the owner has no reliable way to say something the engine will act on: a message that arrives in the middle of a working cycle is either left waiting until the release ends or ends up disturbing the cycle that was already running. The owner is therefore not an operative participant while work runs, and speaking at the wrong moment either loses the request or wastes the work in progress.

**Outcome:** A message the owner sends while a working cycle is in progress is kept safely the moment it arrives and is taken up at the next cycle boundary, in the order it was sent and exactly once. The cycle that was running when it arrived finishes with the same outcome, the same verification result and the same changes it would have had if the message had never been sent, nothing it already did is undone or repeated, and after the message is taken up the release continues with the work it still holds.

## Product Intent

The owner wants the chat to be an operative channel over the running work: nothing the owner says waits for the running iteration to end, and nothing the owner says cuts the running iteration short. Asking a question or requesting a change while a release runs must be safe for the work in progress and must never be deferred until the release is over.

## User Experience

The owner types into chat while the release is running, without stopping anything and without waiting for the release to finish. The message is accepted immediately; the step that was running at that moment carries on and finishes as if the message had not been written. As soon as that working step closes, the engine takes the owner's message up and acts on it, and the release carries on with the work it still holds. Nothing the owner typed is lost if the engine stops and starts again in between, and nothing is acted on twice.

## Roadmap

—

## Goals

- An owner message sent while work runs is kept safely the moment it arrives.
- That message is taken up at the next working cycle boundary, in arrival order and exactly once.
- The cycle that was running when the message arrived finishes with the same outcome it would have had without it, with nothing undone and nothing repeated.
- The requested action is decided against the recorded result of that cycle.
- The release continues with its remaining work after the message is taken up.

## Non-Goals

- Interrupting or aborting a running cycle because a message arrived; interrupting stays a separate, deliberate owner action.
- What the chat agent answers about the roadmap, the release, the task and the flow of control, and which actions it can perform.
- How the volume of a request is sized and how the roadmap is recorded and edited.
- The client's rendering, project modes, question rendering, command surface and terminal behaviour.
- Release versioning, tagging and publication.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | At any moment during a release the owner can ask for the current status and request any changes. | D-060, owner message item 2 |
| — | An owner message is handled in the main loop on the nearest iteration, and the iteration in progress is not interrupted. | D-061, owner message item 2 |
| — | The owner will not repair a misbehaving product by hand; the delivered behaviour must work as shipped. | D-024 and D-027, standing owner expectation about delivered behaviour |

## Functional Requirements

- **FR-1**: A message the owner sends while a working cycle is in progress is accepted at once, without waiting for that cycle and without changing it, and is kept with its text, its sender, the project it was sent in and the moment it arrived.
- **FR-2**: A kept message is never lost: it survives the engine stopping and starting again between its arrival and the moment it is taken up, and it is still waiting afterwards.
- **FR-3**: A waiting message is taken up when the next working cycle begins, and never later: it is not held until the release ends, until the current task is finished or until some other work is accepted.
- **FR-4**: Waiting messages are taken up in the order the owner sent them, and a later message never overtakes an earlier one.
- **FR-5**: A message is taken up exactly once; a message that was already taken up is never acted on again in a later cycle and never produces a second action.
- **FR-6**: A message that arrives during a working cycle neither stops, restarts, shortens nor aborts that cycle; the cycle reaches the same outcome it reaches when the same work runs without a message arriving.
- **FR-7**: Work the running cycle already performed — its steps, its verification result, its record and its changes — stays in force after the message arrives and after it is taken up, and is neither rolled back nor repeated.
- **FR-8**: The message is acted on only after the running cycle has finished and its result is recorded, so the action it asks for is decided against that result and never against a half-finished one.
- **FR-9**: After the message is taken up, the release continues with the work it still holds instead of stopping or being abandoned because a message arrived.

## User Stories

- As the owner, I want to type into chat while a release is running and have my message taken up at the next working step so that I do not have to wait for the whole release to end before I am heard.
- As the owner, I want the step that was running when I wrote to finish undisturbed so that my message never wastes work already in progress.
- As the owner, I want nothing I typed to disappear or to be acted on twice so that I can rely on the chat as the operative channel over the running work.

## Acceptance Criteria

- **AC-1**: A message sent while a working cycle runs is present in the project's record of waiting messages after that cycle finishes, carrying its text, its sender, its project and its arrival moment.
- **AC-2**: A message that is still waiting when the engine stops and starts again is still waiting afterwards and is taken up later.
- **AC-3**: With one message waiting when a cycle finishes, the next cycle acts on that message; nothing defers it to the end of the release.
- **AC-4**: Two messages sent during the same running cycle are taken up in the order they were sent.
- **AC-5**: A message that was taken up once is not acted on again in any later cycle.
- **AC-6**: For the same work, a cycle during which a message arrived records the same outcome as the identical cycle run without a message; it is never reported as interrupted, restarted or shortened.
- **AC-7**: No step, verification result or change of the running cycle is repeated or undone after the message is taken up.
- **AC-8**: The action a mid-cycle message asks for takes effect only after the running cycle's result is recorded, and it is decided against that recorded result.
- **AC-9**: After a mid-release message is taken up, the release still holds its remaining work and continues with it.

## Work Packages

### 1. Keep a mid-cycle message and take it up at the next cycle
- A message the owner sends while a working cycle is in progress is accepted at once, without waiting for that cycle and without changing it, and is kept with its text, its sender, the project it was sent in and the moment it arrived.
- A kept message is never lost: it survives the engine stopping and starting again between its arrival and the moment it is taken up, and it is still waiting afterwards.
- A waiting message is taken up when the next working cycle begins, and never later: it is not held until the release ends, until the current task is finished or until some other work is accepted.
- Waiting messages are taken up in the order the owner sent them, and a later message never overtakes an earlier one.
- A message sent while a working cycle runs is present in the project's record of waiting messages after that cycle finishes, carrying its text, its sender, its project and its arrival moment.
- A message that is still waiting when the engine stops and starts again is still waiting afterwards and is taken up later.
- With one message waiting when a cycle finishes, the next cycle acts on that message; nothing defers it to the end of the release.
- Two messages sent during the same running cycle are taken up in the order they were sent.

### 2. Leave the running cycle undisturbed
- A message that arrives during a working cycle neither stops, restarts, shortens nor aborts that cycle; the cycle reaches the same outcome it reaches when the same work runs without a message arriving.
- Work the running cycle already performed — its steps, its verification result, its record and its changes — stays in force after the message arrives and after it is taken up, and is neither rolled back nor repeated.
- For the same work, a cycle during which a message arrived records the same outcome as the identical cycle run without a message; it is never reported as interrupted, restarted or shortened.
- No step, verification result or change of the running cycle is repeated or undone after the message is taken up.

### 3. Take the message up once, against the finished result
- A message is taken up exactly once; a message that was already taken up is never acted on again in a later cycle and never produces a second action.
- The message is acted on only after the running cycle has finished and its result is recorded, so the action it asks for is decided against that result and never against a half-finished one.
- A message that was taken up once is not acted on again in any later cycle.
- The action a mid-cycle message asks for takes effect only after the running cycle's result is recorded, and it is decided against that recorded result.

### 4. Continue the release after the message is taken up
- After the message is taken up, the release continues with the work it still holds instead of stopping or being abandoned because a message arrived.
- After a mid-release message is taken up, the release still holds its remaining work and continues with it.

## End-to-end Scope

—

## Scope Boundaries

- Keeping an owner message that arrives while a working cycle is in progress, with its text, its sender, its project and the moment it arrived, without blocking or disturbing that cycle.
- Taking a waiting message up at the next working cycle boundary, in the order the messages were sent and exactly once.
- Leaving the cycle that was running untouched: same outcome, same verification result, same changes, nothing rolled back and nothing repeated.
- Acting on the message only after the running cycle's result is recorded, so the requested action is decided against a finished result.
- Continuing the release with its remaining work after the message has been taken up.
- Interrupting or aborting a running cycle because a message arrived; interrupting stays a separate, deliberate owner action.
- What the chat agent answers about the roadmap, the release, the task and the flow of control, and which actions it can perform.
- How the volume of a request is sized and how the roadmap is recorded and edited.
- The client's rendering, project modes, question rendering, command surface and terminal behaviour.
- Release versioning, tagging and publication.

## Risks

- Reading 'no waiting' as 'no waiting for the cycle' can tempt an implementation to abandon the running cycle and redo it, which would break the recorded outcome of that cycle and contradict the owner's recorded decision that the running iteration is not interrupted.
- If arrival and uptake are not both recorded, a restart of the engine between them loses the owner's message entirely and the owner is silently ignored.
- If uptake happens before the running cycle's result is recorded, a requested change is decided against a half-finished result and can undo work that was about to be accepted.
- If a waiting message can be picked up by more than one cycle, the requested action can be performed twice, cancelling or replanning work the owner asked for once.
- If the boundary is only reachable at the end of the release, the owner waits for the whole release despite the message being kept, which fails the product intent even though nothing was lost.
- A message that arrives while a change awaits the owner's own decision must not pre-empt that decision, or work is acted on before it was confirmed.

## Open Questions

- None.

## Assumptions

- The 'next iteration of the main loop' is read as the next boundary of the engine's working cycle: as soon as the cycle in progress has finished and its result is recorded, not before.
- 'Nothing the owner says waits for the running iteration to end' is read as 'nothing waits for the release to end'; the only thing a message waits for is the cycle that was already running.
- A message keeps the project it was sent in; a message sent without a project belongs to the engine's currently active project.
- Interrupting running work stays a separate explicit owner action and is not implied by sending text.
- A message that arrives when no work is running is taken up immediately, which this task does not change.
- A message that arrives while a change still awaits the owner's own decision queues behind that decision instead of pre-empting it.
- Making the running cycle only appear undisturbed by masking the symptoms of interference is not a resolution and is not accepted; the cycle itself must be left untouched.
- Verification of the whole behaviour in a real interactive session belongs to the later proof task of this milestone; this task establishes the behaviour itself.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/engine-behaviour.md
- docs/agent-context.md

## Revision History

- 1.0.0 — initial specification: non-interrupting delivery of an owner message during a running release, taken up at the next working cycle boundary, exactly once, in arrival order, with the running cycle undisturbed and the release continuing afterwards.
- 1.1.0 — grouped requirements and acceptance into four titled cohesive work packages within the four-criterion limit; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions; no end-to-end command and no automated documentation check.


## Summary

Fixed the review defect in the owner-message take-up path: the daemon replayed a claimed message through the shared command router, whose free-text branch asks whether a working cycle is running for the project. Inside the daemon, which holds the runtime lease for the whole time it works, that guard is true whenever the project's work in progress outlives the cycle that just closed (a task in review, or a release in status running/ready/finalizing), so the message was put back into the waiting queue, stamped with a new arrival moment, settled as acted and deferred to the end of the release — breaking take-up at the next boundary, arrival order and exactly-once.

Change: the router now separates ingest from take-up. `CommandRouter` gains `keep_when_running` (default true) and only the ingest side consults it; the daemon's boundary take-up constructs the router with `keep_when_running=False`, so it acts on the claimed message once, against the result the finished cycle recorded, instead of keeping it again. Nothing else in the cycle changed: the running cycle's record, verification result and changes stay in force, and the same daemon pass continues the project's remaining work.

Tests: two new cases in `tests/test_pending_messages.py` drive the take-up from a process that holds the runtime lease while the project has work in progress (a task under review; and a running release with two messages). They assert the message leaves the waiting queue, is asked of the model once, is recorded as acted once, keeps arrival order, and is not re-taken by a later cycle. Both fail against the previous daemon code (message re-queued) and pass with the fix; the 11 existing cases plus the daemon, client, chat runtime, live, console, telegram, questions, proposed changes, project resolution, runtime ops, i18n and session-context suites pass, and the project lint target (compileall) is clean.

## Files Changed

- `src/forgel/chat.py`
- `src/forgel/daemon.py`
- `tests/test_pending_messages.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["wc", "-l", "src/forgel/pending.py", "src/forgel/chat.py", "src/forgel/daemon.py", "src/forgel/orchestrator.py", "src/forgel/controller.py", "src/forgel/release_train.py", "src/forgel/contract.py"]` → exit 0
- `["grep", "-rn", "pending", "--include=*.py", "src/forgel"]` → exit 0
- `["grep", "-rn", "pending", "--include=test_*.py", "tests"]` → exit 0
- `["grep", "-rn", "queued\\|pending\\|owner message\\|iteration", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-rn", "def handle_outcome\\|class CommandRouter\\|daemon_enabled", "--include=*.py", "src/forgel"]` → exit 0
- `["grep", "-n", "def _message\\|def _dispatch\\|def _message_", "src/forgel/chat.py"]` → exit 0
- `["grep", "-rn", "queue_message\\|list_messages\\|take_message", "--include=*.py", "src", "tests"]` → exit 0
- `["grep", "-n", "^def \\|^class ", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-n", "def write_json", "-A", "20", "src/forgel/artifacts.py"]` → exit 0
- `["grep", "-rn", "defer\\|queued", "--include=test_*.py", "tests/test_client.py", "tests/test_client_terminal_resume.py", "tests/test_chat_runtime.py"]` → exit 0
- `["grep", "-rn", "say(", "--include=test_*.py", "tests"]` → exit 0
- `["grep", "-n", "record(\\|def record\\|status=\"running\"\\|checkpoint", "src/forgel/orchestrator.py"]` → exit 0
- `["grep", "-n", "ledger\\.\\(record\\|log\\)\\|def run\\|self.ledger", "src/forgel/orchestrator.py", "-m", "40"]` → exit 0
- `["grep", "-n", "client_say_requires\\|client_say\\|queued", "src/forgel/locales/en.json"]` → exit 0
- `["ls", "src/forgel/locales"]` → exit 0
- `["grep", "-n", "requests\\|pending\\|program", ".gitignore"]` → exit 1
- `["grep", "-n", "def \\|keys\\|parity", "tests/test_i18n.py"]` → exit 0
- `["grep", "-n", "def handle\\|def __init__", "src/forgel/agent.py"]` → exit 0
- `["grep", "-n", "class ScriptedModelClient", "-A", "60", "src/forgel/model.py"]` → exit 0
- `["grep", "-n", "FORGEL_MODEL_MODE\\|ScriptedModelClient\\|FORGEL_MODEL_SCRIPT", "-r", "src/forgel/model.py"]` → exit 0
- `["grep", "-n", "client_say_requires\\|client_queued\\|client_task_requeued\\|chat_run_queued", "src/forgel/locales/en.json", "src/forgel/locales/ru.json"]` → exit 0
- `["grep", "-n", "ensure_daemon", "-r", "src/forgel"]` → exit 0
- `["grep", "-rn", "action_args", "tests/test_chat_runtime.py", "-m", "20"]` → exit 0
- `["grep", "-n", "def _selected", "-A", "40", "src/forgel/chat.py"]` → exit 0
- `["grep", "-n", "def ledger_key", "-A", "20", "src/forgel/session.py"]` → exit 0
- `["grep", "-n", "^from \\.\\|^from forgel\\|^import", "src/forgel/daemon.py"]` → exit 0
- `["grep", "-n", "^from \\.", "src/forgel/chat.py"]` → exit 0
- `["grep", "-n", "^## \\|^### ", "docs/engine-behaviour.md"]` → exit 0
- `["grep", "-n", "def set_session\\|def get_session\\|def clear_session", "-A", "8", "src/forgel/ledger.py"]` → exit 0
- `["grep", "-n", "def parse_result\\|def _parse\\|\"kind\"\\|kind ==", "src/forgel/agent.py", "-m", "40"]` → exit 0
- `["grep", "-n", "def process_releases", "-A", "40", "src/forgel/release_train.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "-v"]` → exit 0
- `["grep", "-n", "\"say\"", "-A", "12", "src/forgel/cli.py"]` → exit 1
- `["grep", "-rn", "say", "src/forgel/cli.py", "-m", "20"]` → exit 0
- `["grep", "-rn", "client_cli.say\\|\"text\"\\|add_argument(\"--text\"", "src/forgel/cli.py", "-m", "10"]` → exit 1
- `["grep", "-rn", "client_cli", "src/forgel/cli.py"]` → exit 1
- `["grep", "-rn", "client_cli", "src/forgel/entry.py"]` → exit 1
- `["grep", "-n", "peak_hours", "src/forgel/config.py", "src/forgel/model_adapters.py"]` → exit 0
- `["grep", "-n", "def _task(", "-A", "60", "src/forgel/chat.py"]` → exit 0
- `["grep", "-rn", "cancel", "tests/test_client.py"]` → exit 1
- `["grep", "-n", "def commit_task", "-A", "25", "src/forgel/git_ops.py"]` → exit 1
- `["grep", "-rn", "def commit_task", "src/forgel"]` → exit 0
- `["grep", "-rn", "_call(\"task\"", "tests"]` → exit 1
- `["grep", "-n", "def commit_control", "-A", "20", "src/forgel/tasks.py"]` → exit 0
- `["grep", "-n", "def mark_cancelled", "-A", "25", "src/forgel/specs.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pending_messages", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_pending_messages", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_i18n", "tests.test_console", "tests.test_project_resolution"]` → exit 1
- `["grep", "-n", "lint", "-A", "3", "Makefile"]` → exit 0
- `["grep", "-rn", "line-length\\|line_length", "pyproject.toml"]` → exit 0
- `["grep", "-n", "def acquire_daemon_lock", "-A", "45", "src/forgel/ledger.py"]` → exit 0
- `["grep", "-n", "def daemon_lock_owner", "-A", "25", "src/forgel/ledger.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pending_messages", "tests.test_client", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pending_messages", "-v"]` → exit 0
- `["grep", "-rn", "take_message\\|_project_is_working", "src", "tests"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_i18n", "tests.test_console", "tests.test_project_resolution", "tests.test_live", "tests.test_runtime_ops", "tests.test_session_context"]` → exit 0
- `["grep", "-n", "def live", "-A", "80", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-n", "acquire_daemon\\|run_daemon\\|daemon_enabled\\|CommandRouter\\|handle", "src/forgel/console.py"]` → exit 0
- `["grep", "-n", "^from \\.", "src/forgel/release_train.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pending_messages", "-v"]` → exit 0
- `["grep", "-n", "project_resolution", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-n", "DAEMON_STALE_SECONDS\\|cycle_running", "src/forgel/client_cli.py", "src/forgel/chat.py", "src/forgel/daemon.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pending_messages", "tests.test_daemon", "tests.test_client", "tests.test_chat_runtime", "tests.test_i18n", "tests.test_telegram", "tests.test_questions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live", "tests.test_console", "tests.test_proposed_changes", "tests.test_project_resolution", "tests.test_runtime_ops"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pending_messages", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pending_messages"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pending_messages", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pending_messages.KeptMessageTest.test_the_boundary_acts_while_the_engine_holds_the_runtime_lease", "tests.test_pending_messages.KeptMessageTest.test_two_kept_messages_keep_their_order_at_the_boundary_during_release"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_pending_messages", "tests.test_daemon", "tests.test_client", "tests.test_chat_runtime", "tests.test_i18n", "tests.test_telegram", "tests.test_questions"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_live", "tests.test_console", "tests.test_proposed_changes", "tests.test_project_resolution", "tests.test_runtime_ops", "tests.test_session_context"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pending_messages"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pending_messages"]` → exit 0

## Final Test Output

```
.............
----------------------------------------------------------------------
Ran 13 tests in 3.298s

OK

```

## Actions

- read_file: src/forgel/pending.py — Need the pending queue API to fix take-up
- read_file: src/forgel/chat.py — Need the _message branch and cycle_running usage
- search_files: cycle_running|pending\.|_message @ src/forgel/chat.py — Locate the guard and the message branch
- search_files: pending|_take_up_message|cycle_running @ src/forgel/daemon.py — Locate the take-up path in the daemon
- read_file: src/forgel/chat.py — Read the _message branch
- read_file: src/forgel/daemon.py — Read the take-up path
- read_file: src/forgel/daemon.py — Understand cycle_running semantics
- read_file: tests/test_pending_messages.py — See the existing tests for this task
- search_files: queue_message|pending\. @ src — Find every ingest site of the waiting queue
- read_file: src/forgel/client_cli.py — Check client say ingest path
- read_file: src/forgel/client_cli.py — Read the say ingest path in the client
- read_file: src/forgel/daemon.py — Read the rest of run_once to know what else a cycle does
- read_file: src/forgel/project_resolution.py — Check work_in_progress definition
- edit_file: src/forgel/chat.py — Add the flag that separates ingest from take-up
- edit_file: src/forgel/chat.py — Keep the guard only on the ingest side
- edit_file: src/forgel/daemon.py — The boundary take-up must act on the message, not keep it again
- read_file: src/forgel/release_train.py — Check process_releases behavior for a running release
- search_files: ^def process_releases @ src/forgel/release_train.py — Check what a running release does in a cycle
- read_file: src/forgel/release_train.py — Read process_releases
- edit_file: tests/test_pending_messages.py — Cover the take-up path while the engine holds its lease
- run: ['python3', '-m', 'unittest', 'tests.test_pending_messages', '-v'] — Run the task's tests with the fix and the new cases
- edit_file: src/forgel/daemon.py — Temporarily drop the flag to confirm the new tests catch the defect
- run: ['python3', '-m', 'unittest', 'tests.test_pending_messages.KeptMessageTest.test_the_boundary_acts_while_the_engine_holds_the_runtime_lease', 'tests.test_pending_messages.KeptMessageTest.test_two_kept_messages_keep_their_order_at_the_boundary_during_release'] — Confirm the new tests fail without the fix
- edit_file: src/forgel/daemon.py — Restore the fix that the tests verify
- search_files: waiting queue|kept owner message|boundary @ docs/engine-behaviour.md — Check the documented behaviour for accuracy
- read_file: docs/engine-behaviour.md — Read the documented section
- edit_file: src/forgel/daemon.py — Document why the take-up router does not keep the message again
- run: ['python3', '-m', 'unittest', 'tests.test_pending_messages', 'tests.test_daemon', 'tests.test_client', 'tests.test_chat_runtime', 'tests.test_i18n', 'tests.test_telegram', 'tests.test_questions'] — Verify the change and neighbouring suites
- run: ['python3', '-m', 'unittest', 'tests.test_live', 'tests.test_console', 'tests.test_proposed_changes', 'tests.test_project_resolution', 'tests.test_runtime_ops', 'tests.test_session_context'] — Check remaining suites that touch the router and daemon
- bash: awk 'length > 88 {print FILENAME":"FNR": "length}' src/forgel/daemon.py src/forgel/chat.py tests/test_pending_messages.py — Check the project's line-length lint on changed files
- run: ['python3', '-c', "import pathlib\nfor name in ('src/forgel/daemon.py','src/forgel/chat.py','tests/test_pending_messages.py'):\n    for number, line in enumerate(pathlib.Path(name).read_text().splitlines(), 1):\n        if len(line) > 88:\n            print(name, number, len(line))"] — Verify no line exceeds the lint limit
- search_files: lint @ Makefile — Find the lint command
- read_file: Makefile — Read the lint target
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the project's lint target
- read_file: src/forgel/daemon.py — Confirm the final take-up code
- run: ['python3', '-m', 'unittest', 'tests.test_pending_messages'] — Final run of the task's tests
