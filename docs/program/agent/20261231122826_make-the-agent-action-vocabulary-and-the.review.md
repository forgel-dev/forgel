# Task Review: Make the agent action vocabulary and the controlling agent's operations match what is handled

- Task: `20261231122826_make-the-agent-action-vocabulary-and-the`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-31T14:21:28+00:00

## Summary

The change makes the engine's offered action vocabulary match what it actually carries out. In the conversation agent the never-handled `reject` action is removed from AGENT_ACTIONS, CHAT_ACTION_SPECS and the native declaration, the prompts and classification guidance no longer name `reject` or `deploy`, and the unreachable reject leftovers in chat.py are deleted while the rework send-back path is untouched. In the controlling agent every stop (task_progress, task_failure, release_failed_task, release_audit, dependency_blocked) declares and offers exactly the operations the runtime carries out; the text prompt lists only that stop's operations; an operation outside the stop's offering is refused explicitly with the operation named before any ledger event, task, finding or release change, and is never silently mapped to rework because task_action/release_action now map explicitly instead of defaulting. All call sites — daemon handle_failure and _apply_progress_decision, the release trainer's failed-task and audit stops, the planner dependency stop and the coder progress checkpoint — handle the refusal leaving state untouched. Task acceptance stays absent everywhere, release approvals, reconciliation, file-proposal decisions and acceptance-criteria meaning are unchanged, and documentation states only the delivered behaviour. QA and the task test command pass, no test was removed or weakened, and new tests hold offered actions equal to carried-out actions per stage and prove the state-unchanged refusal.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/agent.py`
- `src/forgel/chat.py`
- `src/forgel/controller.py`
- `src/forgel/daemon.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/release_train.py`
- `tests/test_agent.py`
- `tests/test_agent_native.py`
- `tests/test_chat_router.py`
- `tests/test_controller.py`
- `tests/test_controller_native.py`
- `tests/test_daemon.py`
- `tests/test_release_train.py`
- `src/forgel/coding_agent.py`
- `tests/test_coding_agent.py`

## Requirements

- AC1: For the conversation agent, the actions offered to the model are exactly the actions with a working outcome, and an offered action returned by the model is carried out rather than refused — verified by the repository test gate.: pass — CHAT_ACTION_SPECS equals AGENT_ACTIONS (22 actions), the native declaration offers exactly those actions plus research and context_page, and chat.CommandRouter._execute_action dispatches each of them; every runtime operation named in the prompt resolves in runtime_ops.run_operation. test_agent_native asserts the set equality and that each offered action is carried out.
- AC2: The task-reject decision is absent from the actions offered and from the guidance the agent receives, while sending a task back with findings still works — verified by the repository test gate.: pass — `reject` is removed from AGENT_ACTIONS, CHAT_ACTION_SPECS, chat DRAIN_ACTIONS and the prompt bullet; the runtime task_rework operation and the existing rework path still return work with findings (test_chat_router covers both).
- AC3: The guidance the conversation agent receives no longer names deploy as a control instruction it may perform — verified by the repository test gate; and by review, every action that guidance names as one the agent may choose exists and is carried out.: pass — `deploy` is gone from CLASSIFY_PROMPT and both agent prompts; by review, every action listed in SYSTEM_PROMPT and NATIVE_AGENT_SYSTEM_PROMPT is in AGENT_ACTIONS and handled in _execute_action, and every named runtime operation exists in runtime_ops.
- AC4: A model answer naming an action the engine does not offer changes nothing and yields a reply stating that the request was not carried out — verified by the repository test gate.: pass — parse_answer drops unknown action names so nothing executes, and chat replies with chat_action_not_allowed ('The request was not carried out: I can't perform that action...'). test_chat_router.test_an_unoffered_chat_action_is_refused_and_changes_nothing proves task, result and ledger are untouched for accept/deploy/reject with that reply.
- AC5: At every stop, every decision operation offered to the controlling agent is one the engine carries out, and no task-accept operation is offered or accepted — verified by the repository test gate.: pass — Each stop list (_PROGRESS_OPERATIONS, _TASK_FAILURE_OPERATIONS, _RELEASE_OPERATIONS, _RELEASE_AUDIT_OPERATIONS, _DEPENDENCY_OPERATIONS) was checked against the handlers in daemon.handle_failure/_apply_progress_decision, release_train's failed-task and audit stops, the planner dependency decision and coding_agent's checkpoint; release_* operations moved to release_audit where they act and `accept` appears in none of them. test_controller_native and test_daemon assert offered sets and validity per operation.
- AC6: A controlling-agent decision naming an operation not offered at that stop — including an obsolete task-accept operation — leaves task and release state, findings and history untouched and produces an explicit refusal naming the operation, without sending the task back — verified by the repository test gate.: pass — controller.decide raises ControllerOperationRefused (message names the operation and the stage) before _record_decision, so no ledger event or state change occurs; task_action/release_action raise instead of defaulting to rework; daemon, release_train, planner and coding_agent catch it and leave task, release, findings and history untouched. Covered by test_controller, test_daemon, test_release_train and test_coding_agent.
- AC7: Each decision operation the controlling agent legitimately chooses keeps its present effect — verified by the repository test gate.: pass — The explicit operation-to-action maps reproduce the previous effects (continue/finish/reject/release_* to rework at task stops; cancel/stop/block to block and release_finalize/fix to fix at release stops; review stays review). test_daemon loops every task_failure operation, test_release_train loops every OPERATIONS member on both release stops, and test_controller_native checks each stage's decision actions.
- AC8: Nothing reachable through any command, action or reply was removed or weakened, and the removed leftovers were unreachable — verified by review together with a passing repository test gate.: pass — Removed items were the never-carried-out `reject` action, the post-return unreachable task lookup in chat._task, the now-unused chat_unknown_task locale key and the dead task_respec/task_cancel spellings in the controller stage note. The live task command, live task actions and the rework send-back path are unchanged, and the automated check reports no test removals.
- AC9: Nothing offers, performs or answers about accepting or rejecting a task as a decision — verified by the repository test gate.: pass — `accept` appears in no controller stop list, chat action spec, agent action or prompt; the task command usage still lists cancel|retry|review, and tests confirm 'accept' is refused with no state change (test_chat_router, test_controller, test_controller_native).
- AC10: Release approval and rejection gates, reconciliation decisions, file-proposal acceptance and rejection, and the meaning of acceptance criteria are unchanged — verified by review with their existing checks passing.: pass — approvals.py, file_changes.py, proposals.py and sync.py are untouched, the release `/reject` approval command and the client task-reject send-back remain, and 'acceptance criteria' in the prompts keeps its original meaning; the repository test gate passes.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The pass verdict is consistent with the recorded evidence: QA passed, the task test command exited 0, and the verdict's per-criterion notes match the shown diff (removal of reject/deploy from chat actions and prompts, explicit controller operation refusal, and documentation updates).
- Evidence relied on: {"checks": [{"command": "python3 -m unittest tests.test_controller tests.test_controller_native tests.test_agent tests.test_agent_native tests.test_chat_router tests.test_daemon tests.test_release_train tests.test_coding_agent", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: ['AC1: For the conversation agent, the actions offered to the model are exactly the actions with a working outcome, and an offered action returned by the model is carried out rather than refused — verified by the repository test gate.', 'AC2: The task-reject decision is absent from the actions offered and from the guidance the agent receives, while sending a task back with findings still works — verified by the repository test gate.', 'AC3: The guidance the conversation agent receives no longer names deploy as a control instruction it may perform — verified by the repository test gate; and by review, every action that guidance names as one the agent may choose exists and is carried out.', 'AC4: A model answer naming an action the engine does not offer changes nothing and yields a reply stating that the request was not carried out — verified by the repository test gate.']", "**AC-2**: ['AC5: At every stop, every decision operation offered to the controlling agent is one the engine carries out, and no task-accept operation is offered or accepted — verified by the repository test gate.', 'AC6: A controlling-agent decision naming an operation not offered at that stop — including an obsolete task-accept operation — leaves task and release state, findings and history untouched and produces an explicit refusal naming the operation, without sending the task back — verified by the repository test gate.', 'AC7: Each decision operation the controlling agent legitimately chooses keeps its present effect — verified by the repository test gate.']", "**AC-3**: ['AC8: Nothing reachable through any command, action or reply was removed or weakened, and the removed leftovers were unreachable — verified by review together with a passing repository test gate.']", "**AC-4**: ['AC9: Nothing offers, performs or answers about accepting or rejecting a task as a decision — verified by the repository test gate.', 'AC10: Release approval and rejection gates, reconciliation decisions, file-proposal acceptance and rejection, and the meaning of acceptance criteria are unchanged — verified by review with their existing checks passing.']"], "qa_status": "pass"}

## Test Removals

- none


