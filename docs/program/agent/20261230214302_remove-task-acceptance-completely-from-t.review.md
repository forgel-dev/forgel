# Task Review: Remove task acceptance completely from the engine and re-point the declared real-terminal acceptance scenario

- Task: `20261230214302_remove-task-acceptance-completely-from-t`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-30T22:49:47+00:00

## Summary

Tests were deleted without a justification.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `README.md`
- `docs/daemon-api.md`
- `docs/engine-behaviour.md`
- `environment.yaml`
- `src/forgel/agent.py`
- `src/forgel/client.py`
- `src/forgel/client_cli.py`
- `src/forgel/console.py`
- `src/forgel/control_flow.py`
- `src/forgel/costs.py`
- `src/forgel/daemon.py`
- `src/forgel/escalation_routing.py`
- `src/forgel/ledger.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/release_train.py`
- `src/forgel/runtime_model.py`
- `src/forgel/task_review.py`
- `src/forgel/tasks.py`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/test_agent_native.py`
- `tests/test_chat_router.py`
- `tests/test_client.py`
- `tests/test_client_terminal_decisions.py`
- `tests/test_console.py`
- `tests/test_controller.py`
- `tests/test_controller_native.py`
- `tests/test_costs.py`
- `tests/test_daemon.py`
- `tests/test_daemon_api.py`
- `tests/test_doctor.py`
- `tests/test_runtime_model.py`
- `tests/test_storage_sessions.py`
- `tests/test_task_review.py`
- `tests/test_tasks.py`
- `tests/test_escalation_routing.py`

## Requirements

- none

## Blocking

- Unjustified test removal: line:def test_task_accept_json_does_not_finish_unfinished_work(self) -> None:
- Unjustified test removal: line:def test_a_wrapped_acceptance_report_is_recognised(self) -> None:
- Unjustified test removal: line:def test_the_engine_reports_the_acceptance_the_gate_reads(self) -> None:
- Unjustified test removal: line:def test_an_accepted_task_reports_only_the_outcome(self) -> None:
- Unjustified test removal: line:def test_an_accepted_task_in_a_release_is_reported(self) -> None:
- Unjustified test removal: line:def test_accepting_a_task_records_an_acceptance(self) -> None:
- Unjustified test removal: line:def test_rejecting_a_task_records_the_reason(self) -> None:
- Unjustified test removal: line:def test_an_accepted_handover_does_not_start_its_paused_source(
- Unjustified test removal: line:def test_an_escalated_task_is_not_accepted(self) -> None:
- Unjustified test removal: line:def test_a_task_parked_for_a_person_finishes_on_its_green_review(self) -> None:
- Unjustified test removal: line:def test_rejecting_a_review_fails_the_task(self) -> None:
- Unjustified test removal: line:def test_the_owner_confirmation_leaves_the_delivered_result_alone(
- Unjustified test removal: line:def test_a_legacy_acceptance_resume_finishes_the_task(self) -> None:
- Unjustified test removal: line:def test_an_accepted_task_left_in_review_settles_to_done(self) -> None:
- Unjustified test removal: line:def test_an_accepted_handover_does_not_lift_the_paused_source(

## Verdict Gate

- none

## Test Removals

- line:def test_task_accept_json_does_not_finish_unfinished_work(self) -> None:
- line:def test_a_wrapped_acceptance_report_is_recognised(self) -> None:
- line:def test_the_engine_reports_the_acceptance_the_gate_reads(self) -> None:
- line:def test_an_accepted_task_reports_only_the_outcome(self) -> None:
- line:def test_an_accepted_task_in_a_release_is_reported(self) -> None:
- line:def test_accepting_a_task_records_an_acceptance(self) -> None:
- line:def test_rejecting_a_task_records_the_reason(self) -> None:
- line:def test_an_accepted_handover_does_not_start_its_paused_source(
- line:def test_an_escalated_task_is_not_accepted(self) -> None:
- line:def test_a_task_parked_for_a_person_finishes_on_its_green_review(self) -> None:
- line:def test_rejecting_a_review_fails_the_task(self) -> None:
- line:def test_the_owner_confirmation_leaves_the_delivered_result_alone(
- line:def test_a_legacy_acceptance_resume_finishes_the_task(self) -> None:
- line:def test_an_accepted_task_left_in_review_settles_to_done(self) -> None:
- line:def test_an_accepted_handover_does_not_lift_the_paused_source(


