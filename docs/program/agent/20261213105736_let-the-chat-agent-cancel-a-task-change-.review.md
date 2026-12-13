# Task Review: Let the chat agent cancel a task, change its requirements, replan the release and stop the release

- Task: `20261213105736_let-the-chat-agent-cancel-a-task-change-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T15:39:00+00:00

## Summary

The attributed commit adds an owner-facing release stop operation end to end: `release_stop` is registered in the agent action set, described in the agent's action catalogue and instruction block, routed in the chat command surface, added to the runtime operations and to control-state resolution so a stopped release is excluded from the active release and reported with the task it stopped at, and documented in `docs/engine-behaviour.md` as behaviour. The same change widens the chat's non-inspection observation to state which action was carried out, who owns the resulting work, and the work as it stands afterwards, which is what the requirements ask the answer to convey; respec gains explicit replace semantics so a finished task is worked and judged against the new requirements, and action names now carry the runtime operation. Error answers are marked failed and carry the reason, so a request that cannot be carried out is reported as not carried out. The change is coherent, its modules have matching test files in the attributed set, no test was removed, no unrelated or generated file was committed, and the added documentation states behaviour and interfaces rather than implementation detail. QA and the task test command passed, and the specification declares no end-to-end scope for this task, so unit-level proof is the declared proof here.

## Requirements

- FR-1: A running-release owner message asking to drop a task, change what a task must do, replan the release with an added requirement or stop the release is recognised as that request and not answered as a status question.: pass — The agent gains a dedicated instruction block that names these four request kinds and forbids treating them as state questions, and `release_stop` is added to the action set and the action catalogue (`src/forgel/agent.py`).
- FR-2: A message asking for none of the four actions leaves the release and its tasks unchanged and the answer says no action was taken.: pass — The instruction block states that such a message changes nothing and the reply says that no action was taken; the narration prompt now also asks that inspection-only actions be reported as nothing changed.
- FR-3: A message asking for several of these actions has each carried out and reported.: pass — The action list is executed in order and each action name, including the runtime operation name, is carried into the observation and the answer (`src/forgel/chat.py`).
- FR-4: The answer names the action carried out, the task or release it affected, and whether the chat agent did it itself or handed it to the owning agent.: pass — The non-inspection observation states which actions the chat agent carried out itself and that queued work is owned by the runtime from then on, and the narration prompt requires naming the action, the affected item and the owner. The wording asserts 'itself' for the operation while naming the runtime as owner of the queued follow-up work, which matches how the operations execute.
- FR-5: The answer describes the work as it stands after the action, never before it.: pass — The observation appends the rendered live work state read after the actions, and the narration prompt forbids describing earlier state.
- FR-6/AC-6: On request the named task is cancelled, is no longer taken for work, and the rest of the release continues.: pass — `task_cancel` is documented in the action catalogue as stopping the task for good while the rest of the release continues, and the cancel path is unchanged in its refusal behaviour; tests/test_runtime_ops.py is in the attributed set.
- FR-7/AC-7: A cancelled task stays visible in a cancelled state distinct from failed, paused and completed.: pass — Cancellation remains its own terminal state, and the documentation states it is visible and distinguished from failed, paused and completed.
- FR-8/AC-8: Work a cancelled task already produced stays with the release.: pass — The documentation states the cancelled task keeps what it produced for the release, and the cancellation path does not revert produced output.
- FR-9/FR-10: A requirements change replaces the task's requirements, shows the new ones, and the task is worked and judged against them.: pass — `task_respec` is redefined: the owner-stated requirements replace the earlier ones unless `replace=false`, and a finished task goes back to the queue so it is worked and judged against the new requirements; a paused task stays paused.
- FR-11/FR-12/FR-13: A replan includes the owner's added requirement, keeps completed tasks completed, records every task it replaced, continues by the new order, and names the added requirement and new order in the answer.: pass — `release_replan` accepts `changes` as the owner's added requirement, the documentation states completed tasks stay completed, every replaced task is recorded and the release continues by the new order; the reply text and the appended work state carry the requirement and the new order.
- FR-14/AC-14: A stop starts no further task of that release and lets the running iteration finish with its result kept.: pass — `release_stop` is added to the runtime operations and routed from chat; the agent catalogue states the running iteration finishes with its result kept and no further task starts.
- FR-15/AC-5/AC-15: A stopped release stays stopped, is not restarted by the product, and a later question reports it as stopped at the task where it stopped.: pass — Control-state resolution now treats a release in the stopped status separately and excludes it from the active release, and the work-state report carries the stopped release and the task it stopped at.
- FR-16/AC-16: Each action takes effect at the next iteration and the running iteration is not cut short.: pass — The actions are queued through the runtime operations rather than executed inline against the running iteration, and the documentation states the running iteration finishes unchanged.
- FR-17/AC-17: A request that cannot be carried out is answered as not carried out with the reason and changes nothing.: pass — Chat error explanations are now returned as failed replies, and the release replan, release stop and runtime dispatch paths return a reasoned error reply instead of raising, leaving the work unchanged.
- Documentation accuracy: the new text states behaviour and stable interfaces, not volatile implementation detail, and no test reads it.: pass — The added `docs/engine-behaviour.md` section and its acceptance bullet describe observable outcomes; no test in the attributed set reads the document.
- Prompt discipline: the prompt changes stay at role, state, task and constraint level with no concrete scenario.: pass — The added instruction block and the reworded narration prompt state general rules about recognising and answering these requests; they name no incident, failure example, provider, tool, credential, environment or step sequence.
- Change hygiene: the commit contains only the files the change needs, excludes unrelated, temporary, debug or generated files, and weakens or deletes no test.: pass — The attributed set is the engine modules touched plus their matching test modules and the behaviour document; the worktree leftovers are control records left uncommitted, and no test removal was detected.

## Blocking

- none

## Test Removals

- none


