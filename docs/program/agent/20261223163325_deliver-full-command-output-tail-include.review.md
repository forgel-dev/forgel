# Task Review: Deliver full command output, tail included, to every role that reads it

- Task: `20261223163325_deliver-full-command-output-tail-include`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-23T21:24:01+00:00

## Summary

Tests were deleted without a justification.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/agent.py`
- `src/forgel/coding_agent.py`
- `src/forgel/context_window.py`
- `src/forgel/controller.py`
- `src/forgel/planner.py`
- `src/forgel/repo_tools.py`
- `src/forgel/session_context.py`
- `src/forgel/task_review.py`
- `src/forgel/web_tools.py`
- `tests/test_coding_agent.py`
- `tests/test_context_window.py`
- `tests/test_release_train.py`
- `tests/test_repo_tools.py`
- `tests/test_session_context.py`
- `tests/test_task_review.py`
- `tests/test_task_review_native.py`
- `tests/test_web_tools.py`
- `src/forgel/coding_tools.py`
- `tests/test_controller_native.py`

## Requirements

- none

## Blocking

- Unjustified test removal: line:def test_a_long_observation_is_carried_whole(self) -> None:

## Verdict Gate

- none

## Test Removals

- line:def test_a_long_observation_is_carried_whole(self) -> None:


