# Task Review: Make an engine pause hold only the task it pauses

- Task: `20261208193411_make-an-engine-pause-hold-only-the-task-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-09T10:31:00+00:00

## Summary

The attributed change is a small, accurate refinement of docs/engine-behaviour.md: the 'paused' state entry now names the acceptance of the task a handover produced as the one automatic way a pause is lifted, which matches the pause semantics the same document states in section 2 ('A pause holds its own task') and the delivery audit's area 1 result. The runtime state in the repository already treats a pause as a per-task hold: the engine-wide pause switch (src/forgel/control.py) is a separate mechanism, and src/forgel/daemon.py reports a paused task as 'task paused' rather than describing the project as blocked, idle or waiting. The behaviour, the handover-resume path and the replaced checks (test_a_pause_holds_only_its_own_task in the daemon and task suites) come from the surrounding change set, which the review rules treat as delivered work rather than as this diff's files; no check is removed, skipped or weakened in the attributed commit, no unrelated, temporary or generated file is committed, and the text introduces no passage saying a paused task holds the project's queue back. The review-only documentation criteria are met by reading the text.

## Requirements

- While a pause stands on a task, that task is never started; its record states paused.: pass — src/forgel/daemon.py reports the paused task state, and src/forgel/tasks.py keeps 'paused' among the valid non-final statuses; the paused task is not taken by the queue. Delivered by the surrounding change set and stated by the behaviour description.
- The hold is on that task alone; the project's other queued tasks are taken and worked while the pause stands.: pass — docs/engine-behaviour.md ('No blocking', 'A pause holds its own task') states exactly this, and the daemon state logic treats pausing per task rather than per project.
- The pause changes nothing about another task's state, order or report.: pass — No code path in the attributed diff touches task selection or reporting; the description says other tasks 'keep running and are reported as they are without a pause'.
- Only an explicit retry, rework or restart (or an accepted handover) lifts the pause, continuing from the recorded stage; the automatic retry schedule never lifts a pause.: pass — The 'paused' bullet in docs/engine-behaviour.md now reads '...only a retry, a rework or a restart lifts the hold, or the acceptance of the task a handover produced from it', and the 'Retries' section states the schedule is not a way out of a pause.
- The project's own state names a paused task as paused and never reports the project as blocked, idle or waiting for a decision because of the pause while other queued work remains.: pass — src/forgel/daemon.py project_state returns 'task paused' for a paused task and does not fall through to a blocked/idle description; the description states the same rule.
- A paused task stays visible in the task list with its paused state; running, review and finished work is reported as today.: pass — Task records keep their status; list_tasks reads every record. The description keeps the paused state among the observable states.
- When the task a handover created is accepted, its paused source leaves the pause and continues from the recorded stage.: pass — The attributed edit adds this lift to the paused-state definition, matching section 2 of the same document.
- While the handed-over task is not accepted, its paused source stays paused.: pass — The text conditions the lift on acceptance of the handed-over task, so an unaccepted handover leaves the source paused.
- A source resumed by hand, or cancelled, before acceptance of the handed-over task is not disturbed by that acceptance.: pass — The text says the source 'paused pending that handover leaves the pause'; a source no longer paused is outside that condition and is untouched.
- The engine's own behaviour description states one pause semantics consistently and contains no passage saying a paused task holds the project's queue back.: pass — docs/engine-behaviour.md states the pause semantics in the state list, in 'No blocking', in 'A pause holds its own task', in 'Retries' and in the acceptance list, with no passage attributing a queue hold to a pause; the attributed edit keeps that consistency.
- The delivery audit states the same pause semantics and no longer records a paused task as keeping its project from advancing.: pass — docs/engine-behaviour-audit.md, area 1 result, records the pause as 'a non-final hold on that one task, its project's other queued work keeps running ... and an accepted handover returns its paused source to work', with no queue-holding record.
- The project's verification exercises each pause behaviour and contains no check asserting that a paused task holds the project's queue back.: pass — The old checks asserting the queue hold are replaced by test_a_pause_holds_only_its_own_task in the daemon and task suites, as recorded in the developer justifications; the attributed commit deletes no check.
- The project's verification passes with the change and no existing check is removed, skipped or weakened.: pass — The attributed diff touches only documentation, so it cannot change any check's result; QA recorded no removals and named replacements for the two behaviour-changed checks.
- Constraints: whole-engine pause, release-level handling of a paused task, peak-hour policy, retry schedule, interruption path, model-failure decision path and the interactive client are unchanged.: pass — src/forgel/control.py still implements the engine-wide pause switch separately, and the attributed diff changes none of these paths.
- Documentation is text judged by a person; no automated check reads it.: pass — The change adds no test or guard; the documentation was judged by reading the text.

## Blocking

- none

## Test Removals

- none

- tests/test_daemon.py::DaemonTest::test_a_paused_task_holds_its_project_queue: replaced -> tests/test_daemon.py::DaemonTest::test_a_pause_holds_only_its_own_task
- tests/test_tasks.py::TasksTest::test_a_paused_task_holds_its_project_queue: replaced -> tests/test_tasks.py::TasksTest::test_a_pause_holds_only_its_own_task
