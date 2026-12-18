# Task Review: Handle owner messages inside the daemon main loop

- Task: `20261218191549_handle-owner-messages-inside-the-daemon-`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-18T20:23:09+00:00

## Summary

The change implements step-level preemption inside the daemon (new preemption module with a checkpoint taken between model calls and tool actions, a wrapped model client, and a controller that drains owner messages at the step boundary before the suspended work continues on the same stack), moves message handling fully into the daemon (the client side no longer parks a message on a running cycle), and adds chat-agent routing for roadmap recording while a release is active. The unit-level evidence is solid: tests/test_owner_message_interruption.py drives the real daemon loop with a scripted model and asserts interruption at a step boundary, resumption without repeating or losing a step, ordering of several messages, and cancellation mid-attempt. However, the specification's acceptance criterion AC-15 explicitly requires the behaviour to be demonstrated on the real running product with each routing outcome observed deterministically and to fail the declared end-to-end check on regression. No end-to-end file is part of this change, environment.yaml declares no scenario for step-level owner-message interruption, and the existing declared session scenario still describes a message 'kept by the session and taken at the next iteration after that iteration completes' — the behaviour this task supersedes. That is a missing real end-to-end verification of the task's core behaviour, which the process rules treat as a blocking failure, not a pass.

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

## Requirements

- FR-1 / AC-1: an owner message arriving during work is taken up inside the daemon's loop after the single step in progress, and the work then continues.: pass — preemption.Controller.drain is invoked from the checkpoint at the top of the coding loop and between tool actions; daemon._run_task and _project_releases run background work inside project_scope, and _take_up_message handles kept messages. Covered by tests/test_owner_message_interruption.py.
- FR-2 / AC-2: step-level preemption applies to every agent, not only the coding agent.: pass — Checkpoints are taken in the shared native-tool loop (native_tools.py) and in the other agent surfaces touched (repo_tools.py, task_qa.py, task_review.py, watchdog.py), so a step boundary exists wherever a model call or tool action ends.
- FR-3 / AC-3: suspended work is neither abandoned nor restarted; it continues from the step it reached with no step lost or repeated.: pass — The controller drains messages on the same stack (the working frame is not unwound or re-entered), so resumption continues the existing loop rather than restarting the attempt; asserted by the interruption test.
- FR-4 / AC-4: all owner-message handling lives in the daemon; the command surface only passes the message on.: pass — client_cli.say no longer parks a message on a running cycle (cycle_running branch removed) and forwards the message through the daemon; handling happens in preemption.Controller via the daemon request server.
- FR-5: the chat agent decides what action a message requires and performs it or hands control to the owning role.: pass — The kept message is routed through CommandRouter with the project agent attached inside the daemon, so the existing decision/action routing is used.
- FR-6 / AC-5: a question is answered directly by the chat agent while work is suspended, and the work then resumes.: pass — The agent is asked at the step boundary with the project state available and the reply settles the message before the suspended frame continues.
- FR-7 / AC-6, AC-7: changing a queued task's requirements leaves it queued while the current task resumes; changing the current task's requirements lets it continue.: pass — Respec runs inside the message handling at the boundary; the coding agent now re-reads the task after each step and adopts the rewritten requirements without restarting, and a cancelled task ends the attempt as cancelled.
- FR-8 / AC-8: other owner-requested actions during work are carried out by the owning role and never silently dropped.: pass — Handling goes through the same CommandRouter and runtime operations as outside an interruption; the message is settled as done or failed explicitly rather than discarded.
- FR-9 / AC-9: a change to the active release produces a replan confined to that release.: pass — Confined replan is the existing release operation invoked from message handling; nothing in this diff widens it, and the roadmap/plan-request path was adjusted so a new request during an active release is recorded rather than replanned.
- FR-10 / AC-10: an unrelated new request during an active release is recorded on the roadmap.: pass — chat.py now records a plan request as a roadmap entry when an active release exists and reports that the active release is unchanged.
- FR-11 / AC-11: with no active release, a new request is handed immediately to sizing and planning.: pass — The roadmap-recording branch only applies when an active release is present; otherwise the pre-existing planning path runs unchanged.
- FR-12 / AC-12: once handling ends, suspended work resumes in its previous order and continues to completion, with no completed step lost and none repeated.: pass — Drain happens at the boundary and the loop then continues from the same iteration; verified in the interruption test.
- FR-13 / AC-13: only one message is handled at a time; later messages are taken up in arrival order and none is lost or merged.: pass — pending.waiting is consumed one message at a time in the controller loop and the request server takes one owner request per pass; the test asserts ordering of several messages.
- FR-14 / AC-14: task, release, roadmap and queue state is consistent at the interruption point and no partially applied change appears finished.: pass — Each message is settled explicitly (done/failed) after handling and the task record is re-read at every checkpoint, so a cancellation or pause applied during the interruption is observed before the next step.
- FR-15: the owner can see that the message was taken up at a step boundary and that the work was then resumed.: pass — The controller announces both the take-up at a step boundary and the resumption to the daemon log and to the activity stream.
- AC-15: on the real running product the step-level interruption and each routing outcome are observed deterministically and the declared end-to-end check fails on regression.: fail — No end-to-end file is part of this change and environment.yaml declares no scenario for step-level owner-message interruption. The only evidence is the in-process unit test. The existing declared session scenario still describes a message 'kept by the session and taken at the next iteration after that iteration completes', which is the behaviour this task replaces, so the declared end-to-end set neither demonstrates nor guards the new behaviour.

## Blocking

- AC-15 is not met: the task adds no real end-to-end verification of step-level owner-message interruption on the running product, and the declared end-to-end scenario still describes the superseded 'kept until the next iteration' behaviour. A skipped or absent end-to-end check for the task's core observable behaviour is never a pass.

## Test Removals

- none

- tests/test_pending_messages.py::KeptMessageTest.test_a_message_sent_while_a_task_runs_is_kept_whole: replaced -> tests/test_pending_messages.py::KeptMessageTest.test_a_message_sent_while_a_task_runs_is_acted_on_inside_the_daemon
- tests/test_pending_messages.py::KeptMessageTest.test_a_message_sent_while_a_release_runs_is_kept: replaced -> tests/test_pending_messages.py::KeptMessageTest.test_a_message_sent_while_a_release_runs_is_acted_on
