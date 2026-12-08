# Task Review: End a decision when the model client cannot answer

- Task: `20261208111733_end-a-decision-when-the-model-client-can`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-08T12:02:19+00:00

## Summary

The attributed change is small and targeted: the coding agent's progress-checkpoint path now treats a controller failure to produce a usable decision (ControllerError) as a terminal failure of the attempt instead of returning None and letting the run loop ask the same client again without bound. The handler sets status 'failed', a failure kind, and a summary whose text carries the underlying reason, then breaks the attempt. A focused unit test asserts the attempt ends as failed with a recorded durable failure that names the missing answer, and that the client is asked exactly once. The change preserves the existing broad Exception handler as a fallback (ordered correctly after the specific ControllerError), adds a new exception type consistent with the module's error taxonomy, removes no tests, and does not weaken any check. Unrelated worktree edits (pause semantics in docs/engine-behaviour.md, tests/test_daemon.py, tests/test_tasks.py) were correctly escalated rather than committed, so the committed diff is coherent. QA reports the environment gate and the whole suite passed to completion, which is the authoritative evidence for the suite-termination acceptance criteria; the retry bound lives in the model client's own answer-retry limit, so ending on ControllerError respects the engine's limit rather than abandoning a transient retry path.

## Requirements

- FR-1: A step whose model answer cannot be obtained ends with a recorded failure and the same request is never repeated without bound.: pass — CheckpointUnavailable is caught, sets status=failed and terminal=True, and breaks; the new test shows the client is asked exactly once.
- FR-2: An error reported by the model client is handled as the failure of the current step and recorded, not escaping unrecorded nor causing an immediate identical repeat.: pass — ControllerError is converted to CheckpointUnavailable and recorded; test asserts one request and a stored failure.
- FR-3: Repeated attempts are limited by the engine's own limit on repeated attempts; once reached the step ends as failed instead of continuing to ask.: pass — ControllerError is raised only after the model client's own answer-retry limit (BRIDGE_ATTEMPTS) is exhausted; the agent then ends the step as failed rather than re-asking.
- FR-4: The recorded failure states the real cause in actionable terms (no usable model answer / client error) rather than a generic reason.: pass — Summary and stored failure message include the checkpoint cause and the underlying reason phrase; test asserts 'no answer could be obtained' in both summary and stored failure.
- FR-5: The whole suite runs to completion once available answers are used up; nothing keeps running afterwards.: pass — QA environment gate ran the suite to exit 0 to completion; the loop that never terminated on a None decision is now broken.
- FR-6: The result is judged by what is observed now, not by the earlier recorded completion.: pass — The evidence is the current commit and the current test/environment run, not the prior record.
- FR-7: Existing passing behaviour is preserved; no existing check is removed, skipped or weakened.: pass — Specific handler is added ahead of the existing broad fallback; no tests deleted or modified to weaken them, only a new test added.
- AC-1 (review-only): The whole suite completes on its own and reports its normal result; the run is not killed before it finishes.: pass — QA reports the environment test passing with exit 0; the finite termination path now exists.
- AC-2: Nothing keeps running, spinning or waiting after available answers are used up.: pass — The terminal break on CheckpointUnavailable prevents the unbounded re-ask; suite completes.
- AC-3: A step whose answer cannot be obtained ends as failed with a recorded reason naming the missing model answer or client error.: pass — Test asserts stored status failed, failure kind set, and the recorded message names the missing answer.
- AC-4: A step whose answer cannot be obtained is attempted no more times than the engine's own limit and then stops.: pass — Client asked once in the test; the bound is the model client's own retry limit before ControllerError.
- AC-5: Steps that do obtain a usable answer, and steps that already end in their other failure states, behave as before.: pass — Successful-answer and existing failure paths are untouched; the broad Exception fallback remains for non-controller failures.
- AC-6: No existing check is deleted, skipped or weakened, and documentation is judged by reading rather than by an automated check.: pass — No test removals; the only documentation-touching file in the worktree is unrelated and escalated, not committed; no automated documentation check added.

## Blocking

- none

## Test Removals

- none

- tests/test_tasks.py::TasksTest::test_a_paused_task_holds_its_project_queue: replaced -> tests/test_tasks.py::TasksTest::test_a_pause_holds_only_its_own_task (asserts the paused task stays paused and is skipped while the project's other pending task is eligible, then that the retried task is eligible again)
- tests/test_daemon.py::DaemonTest::test_a_paused_task_holds_its_project_queue: replaced -> tests/test_daemon.py::DaemonTest::test_a_pause_holds_only_its_own_task (asserts the daemon starts the project's other pending task exactly once, never the paused task, keeps the paused task paused and reports the project state as paused)
