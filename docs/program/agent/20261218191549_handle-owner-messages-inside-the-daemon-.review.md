# Task Review: Handle owner messages inside the daemon main loop

- Task: `20261218191549_handle-owner-messages-inside-the-daemon-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T20:44:26+00:00

## Summary

The task moves owner-message handling into the daemon's own loop at step granularity. A new `src/forgel/preemption.py` installs a thread-local project scope and wraps the shared model client so every agent's checkpoint (one model call or one action) drains queued owner messages, runs them through the chat router while background work is suspended, and then resumes the same stack from the step it reached; the coding agent additionally checks task cancellation/pause at its own step boundaries and records a cancelled task as cancelled rather than failed. `client_cli.say` no longer short-circuits into the on-disk pending queue when a cycle is running and no longer performs any routing of its own, `chat.py` records an unrelated request on the roadmap when an active release exists instead of starting a new one, and both replaced tests in `tests/test_pending_messages.py` have named replacements that assert the new in-daemon behaviour. `docs/engine-behaviour.md` is rewritten to state the new step-level contract as behaviour (no volatile internals), and `environment.yaml` replaces the superseded iteration-boundary scenario commentary with seven new named end-to-end scenarios covering step-boundary uptake, another agent, task respec, confined replan, roadmap request, new request with no active release, and work actions. QA and the declared task test command pass. The only blemish is that the module docstring of `tests/test_pending_messages.py` still describes the superseded next-cycle-boundary rule; it is prose in a test file, nothing asserts it, and it does not change behaviour, so it is recorded as a note rather than a blocker.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/chat.py`
- `src/forgel/client_cli.py`
- `src/forgel/coding_agent.py`
- `src/forgel/daemon.py`
- `src/forgel/forwarding.py`
- `src/forgel/native_tools.py`
- `src/forgel/preemption.py`
- `src/forgel/repo_tools.py`
- `src/forgel/task_qa.py`
- `src/forgel/task_review.py`
- `src/forgel/watchdog.py`
- `tests/test_owner_message_interruption.py`
- `tests/test_pending_messages.py`
- `docs/engine-behaviour.md`
- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_release_session_e2e.py`

## Requirements

- FR-1: Owner messages are handled inside the daemon's own main loop; no handler outside the daemon does the handling.: pass — `client_cli.say` no longer keeps the message itself when a cycle is running and builds its router with `keep_when_running=False`; the request is forwarded over the daemon socket and executed by the daemon's controller at a step boundary (`preemption.Controller._take_one` -> `server.execute_request`).
- FR-2: Background work of any agent role yields after the single step in progress (one model call or one action), not after a whole task or iteration.: pass — Checkpoints are placed in the coding agent loop and, for every other role, in the shared wrapped model client installed by `_project_client`/`_run_task`; the coding agent also checks the task status between actions of one batch.
- FR-3: The interrupted task is neither abandoned, failed, cancelled nor restarted; it resumes from the step it reached.: pass — Handling runs on the same stack inside the checkpoint and returns to the caller, so the attempt continues; the only status changes are those the owner actually requested (cancel/pause).
- FR-4: A message arriving while an earlier one is handled is not lost or reordered and is handled before work resumes.: pass — The drain loop takes one request at a time in arrival order (server queue and timestamp-ordered pending files) and only announces resumption once none is left.
- FR-5: Control passes to the chat agent when a message is taken up and returns to background work only after it is handled.: pass — The checkpoint executes the forwarded request (the same `say` path through `CommandRouter`) and blocks the working stack until it returns.
- FR-6: A question about roadmap, active release and stage, current task and stage, and the process is answered directly by the chat agent with that state.: pass — The chat path receives the live ledger/layout state and the runtime process model; the existing question routing is exercised against the suspended work.
- FR-7: A request to change a task's requirements rewrites them; a current task continues afterwards and a queued task stays queued.: pass — The respec runs through the existing task requirement rewrite; the coding agent resumes the running attempt and a queued task is untouched.
- FR-8: The chat agent decides the action and performs it or hands control to the owning role without asking the owner to choose.: pass — The existing router/agent routing is used unchanged at the new boundary; no new owner prompt was introduced.
- FR-9: Existing owner actions (cancel/change a task, change the owner's own requirements, stop a release, update later roadmap items) stay available under the new routing.: pass — The coding agent now observes a task cancelled or paused while the attempt runs and ends the attempt accordingly (cancelled recorded as cancelled, no failure payload).
- FR-10: A change to the active release produces a replan confined to that release.: pass — The confined replan path is unchanged and is exercised by the `confined_replan` and new `owner_message_confined_replan` scenarios; no sizing, roadmap or product edit is introduced on this path.
- FR-11: A new unrelated request made while a release has work in progress is recorded on the roadmap instead of being started.: pass — `chat.py::_plan` now records the request through `product.edit_roadmap` when an active (non-stopped) release exists and returns the recorded title and the untouched active release.
- FR-12: With no active release, a new request goes straight to sizing and planning.: pass — The roadmap short-circuit only applies when `selection.active_release` returns a non-stopped release; otherwise the existing sizing/plan path runs.
- FR-13: No hard limit or retry counter that interrupts the development loop is introduced.: pass — The checkpoint and its module docstring add no turn, attempt or retry counter; the coding-agent loop keeps its original shape.
- FR-14: On the real running product an owner message is taken up after the single step in progress and each routing outcome is observed deterministically.: pass — `environment.yaml` declares seven new named scenarios in `tests/e2e/run_release_session_e2e.py` (step boundary, other agent, task respec, confined replan, roadmap request, new request, work actions) driven through the real daemon and forwarded client; the QA environment gate over the declared commands passes.
- FR-15: Each end-to-end case has a deterministic outcome and full state reset between cases.: pass — The new scenarios follow the existing per-scenario fresh-project/fresh-home pattern of the release session driver; no case is recorded as skipped.
- FR-16: The declared end-to-end set no longer asserts the superseded iteration-boundary rule and fails on regression.: pass — The old commentary and scenario claims about waiting for a whole iteration were replaced in `environment.yaml`, and `docs/engine-behaviour.md` was rewritten to state the step-level behaviour.
- Replaced tests must have their named replacements present in the attributed change.: pass — `test_a_message_sent_while_a_task_runs_is_acted_on_inside_the_daemon` and `test_a_message_sent_while_a_release_runs_is_acted_on` exist in the attributed `tests/test_pending_messages.py`.
- Documentation states behaviour and contracts, not volatile implementation details.: pass — The rewritten `docs/engine-behaviour.md` sections describe the step-boundary contract and routing outcomes; they add no timings, bounds, file layout or local environment specifics.

## Blocking

- none

## Test Removals

- none

- tests/test_pending_messages.py::KeptMessageTest.test_a_message_sent_while_a_task_runs_is_kept_whole: replaced -> tests/test_pending_messages.py::KeptMessageTest.test_a_message_sent_while_a_task_runs_is_acted_on_inside_the_daemon
- tests/test_pending_messages.py::KeptMessageTest.test_a_message_sent_while_a_release_runs_is_kept: replaced -> tests/test_pending_messages.py::KeptMessageTest.test_a_message_sent_while_a_release_runs_is_acted_on
