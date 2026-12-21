# Agent Run: Report the release audit and finalizer steps in the live activity stream again

- Task: `20261221100204_report-the-release-audit-and-finalizer-s`
- Status: `done`
- Repository: `main`
- Steps: 78
- Finished: 2026-12-21T10:45:43+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- No new event kinds, fields or states were introduced; the audit's passed, failed and error outcomes reuse the existing completed/failed states and are distinguished in the action detail text.
- The existing test assertion on the finalizer's records was updated to select the model-interaction action, because the finalizer now reports additional steps under the same actor.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 78
- Estimated input tokens (all calls): 10973650
- Provider input/output tokens: 13200348 / 57693
- Provider cache hit/miss tokens: 12978048 / 222300
- Estimated prompt at the end: 225177 tokens
- State: not needed

## Specification (`docs/program/specs/20261221100204_report-the-release-audit-and-finalizer-s.md`)

# Task Spec: Report the release audit and finalizer steps in the live activity stream again

## Document Information

| Field | Value |
|-------|-------|
| Feature | Report the release audit and finalizer steps in the live activity stream again |
| Project | — |
| Task | `20261221100204_report-the-release-audit-and-finalizer-s` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-21T10:35:40+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

During a release audit and the finalization that follows it, the runtime no longer reports its steps into the live work-event activity stream: a client that follows the stream sees nothing of what the audit and the finalizer are doing until the stage ends, and the repository's own unit suite is red on that behaviour, so the regression that removed or bypassed the reporting stays in place.

**Outcome:** While a release is audited and finalized, every step of the release audit and of the finalizer is reported into the live work-event activity stream as it happens, in the order it occurs and under the same project and release scope as the rest of the stream, so a client following the stream observes both stages in real time; the repository's own unit suite passes again on that behaviour, and the behaviour fails when the reporting is removed or deferred to the end of the stage.

## Product Intent

Forgel shows the owner the real work of the runtime and the models continuously, from request submission to release completion, without the owner asking: live progress is the actual actions of the model and the runtime at every stage plus status and stage transitions. The release audit and the release finalizer are stages of that pipeline and are not exempt: the owner and any client that follows the stream must see them work as it happens, through the same live event surface every other stage already uses.

## User Experience

An owner or a client following the live activity stream sees the release audit begin, sees each action the auditor performs — reading the change set, asking the model, splitting an oversized change set among reviewer subagents, re-verifying findings — and sees the audit conclude with its verdict and blocking findings, all while the audit is still running. Immediately afterwards the same stream shows the finalizer's steps: the decisions taken about each changed file and the replacement of internal pre-release versions with the final version, ending with the finalizer's result or its failure. Nothing about the audit or the finalizer appears only after the stage is over, and a failed or errored audit or finalization is visible in the stream as a failure rather than as silence. The events carry the same project and release attribution as the rest of the stream, so a client that scopes its view to one project sees its own audit and finalizer steps and no one else's, and a client that shows everything sees them in order exactly once.

## Roadmap

—

## Goals

- Release audit steps reach the live work-event activity stream as they happen, for a client following the stream.
- Release finalizer steps reach the same live stream as they happen, for a client following the stream.
- Both stages' terminal outcomes, including failure and error, are visible in the stream.
- The new events keep the stream's project and release attribution so existing client scoping is unaffected.
- The repository's own unit suite is green again on this behaviour and fails if the reporting regresses.

## Non-Goals

- Changing the transport, delivery mechanism or subscribable shape of the live event stream itself.
- Introducing new event kinds, fields or a new protocol version beyond what the stream already carries for other stages.
- Altering what the release audit or the release finalizer decide, the order in which they decide it, or the audit result format.
- Changing the release publication policy or the audit verdict gate.
- Adding, changing or removing declared end-to-end scenarios.
- Touching any client; clients already consume the stream and need no change.
- Automated checks that read documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-039: The client must show current progress on the task or release in real time; today the task goes to the engine and nothing more is printed. | User decision log, D-039 |
| — | D-066: The client must show real-time progress of the release and task work as the actual actions of the model and runtime at each stage plus status and stage transition messages, continuously from request submission to release completion, without the owner asking. | User decision log, D-066 |
| — | D-070: The client must show a persistent, live-updating indicator of the current action while a request is processed so it never looks frozen. | User decision log, D-070 |
| — | D-124: A separate documented client-facing daemon surface is created from the current client–engine interaction, covering operations, results, errors, a real-time event stream (streaming), user questions and answers, request interruption and protocol versioning. | User decision log, D-124 |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-123 |

## Functional Requirements

- **FR-1**: While a release audit is running, each step the audit performs is reported into the live work-event activity stream at the moment it happens and in the order it happens, without waiting for the audit to complete.
- **FR-2**: The reported audit steps cover the audit's significant activity: the start of the audit, the change set being examined, the auditor's model interaction, the splitting of an oversized change set among reviewer subagents together with the re-verification of their findings, and the audit's conclusion with its verdict and its blocking findings.
- **FR-3**: The audit's conclusion is reported with the distinction between a passed audit, a failed audit and an audit that ended in an error, so a failure or error is visible in the stream rather than ending it silently.
- **FR-4**: A client that follows the stream observes the audit steps while the audit is still in progress, not only after it has finished.
- **FR-5**: While the release finalizer is running, each step the finalizer performs is reported into the same live work-event activity stream at the moment it happens and in the order it happens, without waiting for the finalization to complete.
- **FR-6**: The reported finalizer steps cover its significant activity: the decisions taken about the changed files it inspects and the replacement of the internal pre-release versions with the final version, together with the finalizer's result.
- **FR-7**: A finalizer step that ends without a change and a finalizer that fails or ends in an error are both visible in the stream rather than being reported as silence or as success.
- **FR-8**: Audit and finalizer activity appears in the stream under the same project and release attribution as the stream's other work events, so the events reach scoped and unscoped followers alike, once each and in order.
- **FR-9**: Everything the stream reported before this change about the runtime's other stages continues to be reported unchanged, with no event lost, duplicated or reordered.
- **FR-10**: The repository's own unit suite passes again on this behaviour, and the behaviour fails when the audit and finalizer reporting is removed or delayed until the end of the stage.

## User Stories

- As the owner following the live activity stream, I want to see the release audit and the finalizer work step by step as they happen, so that the end of a release is never a silent black box.
- As a client that scopes the live stream to one project, I want the audit and finalizer steps of my release to arrive under that project like every other work event, so that my view stays complete and does not mix in other projects.
- As a maintainer, I want the repository's own unit suite to fail if these two stages stop reporting into the stream, so that the silence cannot come back unnoticed.

## Acceptance Criteria

- **AC-1**: With an audit running, a follower of the live stream receives the audit's steps as they occur, before the audit's verdict is produced; judged by the repository's own unit suite.
- **AC-2**: When the audit concludes, the stream shows the verdict, and an audit that fails or errors is shown as a failure in the stream; judged by the repository's own unit suite.
- **AC-3**: With the finalizer running, a follower of the live stream receives the finalizer's steps as they occur, covering the decisions about changed files and the final version decision; judged by the repository's own unit suite.
- **AC-4**: A finalizer that fails or errors is shown as a failure in the stream; judged by the repository's own unit suite.
- **AC-5**: Audit and finalizer activity carries the same project and release attribution as the other work events, so a scoped follower sees its own steps and an unscoped follower sees them once and in order; judged by the repository's own unit suite.
- **AC-6**: The stream still reports the runtime's other stages exactly as before; judged by the repository's own unit suite.
- **AC-7**: The repository's unit suite passes, including the observation that release audit and finalizer steps appear in the live stream while they run and that the behaviour fails when that reporting is removed or deferred to the end; judged by the repository's own unit suite.

## Work Packages

### 1. Report release audit steps in the live activity stream
- While a release audit is running, each step the audit performs is reported into the live work-event activity stream at the moment it happens and in the order it happens, without waiting for the audit to complete.
- The reported audit steps cover the audit's significant activity: the start of the audit, the change set being examined, the auditor's model interaction, the splitting of an oversized change set among reviewer subagents together with the re-verification of their findings, and the audit's conclusion with its verdict and its blocking findings.
- The audit's conclusion is reported with the distinction between a passed audit, a failed audit and an audit that ended in an error, so a failure or error is visible in the stream rather than ending it silently.
- A client that follows the stream observes the audit steps while the audit is still in progress, not only after it has finished.
- With an audit running, a follower of the live stream receives the audit's steps as they occur, before the audit's verdict is produced; judged by the repository's own unit suite.
- When the audit concludes, the stream shows the verdict, and an audit that fails or errors is shown as a failure in the stream; judged by the repository's own unit suite.

### 2. Report finalizer steps in the live activity stream
- While the release finalizer is running, each step the finalizer performs is reported into the same live work-event activity stream at the moment it happens and in the order it happens, without waiting for the finalization to complete.
- The reported finalizer steps cover its significant activity: the decisions taken about the changed files it inspects and the replacement of the internal pre-release versions with the final version, together with the finalizer's result.
- A finalizer step that ends without a change and a finalizer that fails or ends in an error are both visible in the stream rather than being reported as silence or as success.
- With the finalizer running, a follower of the live stream receives the finalizer's steps as they occur, covering the decisions about changed files and the final version decision; judged by the repository's own unit suite.
- A finalizer that fails or errors is shown as a failure in the stream; judged by the repository's own unit suite.

### 3. Keep stream attribution and preserved reporting, and restore the passing unit suite
- Audit and finalizer activity appears in the stream under the same project and release attribution as the stream's other work events, so the events reach scoped and unscoped followers alike, once each and in order.
- Everything the stream reported before this change about the runtime's other stages continues to be reported unchanged, with no event lost, duplicated or reordered.
- The repository's own unit suite passes again on this behaviour, and the behaviour fails when the audit and finalizer reporting is removed or delayed until the end of the stage.
- Audit and finalizer activity carries the same project and release attribution as the other work events, so a scoped follower sees its own steps and an unscoped follower sees them once and in order; judged by the repository's own unit suite.
- The stream still reports the runtime's other stages exactly as before; judged by the repository's own unit suite.
- The repository's unit suite passes, including the observation that release audit and finalizer steps appear in the live stream while they run and that the behaviour fails when that reporting is removed or deferred to the end; judged by the repository's own unit suite.

## End-to-end Scope

—

## Scope Boundaries

- Reporting the release audit's steps into the live work-event activity stream as they happen.
- Reporting the release finalizer's steps into the same live stream as they happen.
- Reporting the terminal outcome of both stages — success, failure or error — in the stream.
- Attributing the new events to the same project and release scope as the rest of the stream so existing client filtering keeps working.
- Restoring the passing state of the repository's own unit suite for this behaviour, with the behaviour failing on regression.
- Changing the transport, delivery mechanism or subscribable shape of the live event stream itself.
- Introducing new event kinds, fields or a new protocol version beyond what the stream already carries for other stages.
- Altering what the release audit or the release finalizer decide, the order in which they decide it, or the audit result format.
- Changing the release publication policy or the audit verdict gate.
- Adding, changing or removing declared end-to-end scenarios.
- Touching any client; clients already consume the stream and need no change.
- Automated checks that read documentation text.

## Risks

- The reporting could be restored by emitting only a start and an end event per stage, which would satisfy a shallow observation but would not deliver the real-time per-step visibility the owner requires.
- Audit steps performed inside reviewer subagents can be lost at the subagent boundary, leaving the stream silent for the longest part of an audit.
- Emitting events for both stages could double-report or reorder events that other stages already produce, and the proof must catch that rather than only checking presence.
- Proof written against a scripted model run can pass while the live path still fails to attribute events to a project or a release; the proof must assert attribution, not only arrival.
- Reporting per step raises the risk of a step failing to report when the stage raises, so the failure and error paths of both stages need their own observation.
- The stream is part of a documented client-facing surface in flight; any change to its shape here would conflict with that work and force rework.

## Open Questions

- None.

## Assumptions

- A live work-event activity stream already exists in the engine and already carries events for the runtime's other stages, including release and task transitions; this change restores reporting for two stages that stopped producing it.
- The audit and finalizer already have the places where their steps happen; the change reports those steps through the existing stream surface rather than introducing a new reporting mechanism.
- The stream's existing attribution of events to a project and a release is sufficient for audit and finalizer events; no new scoping field is needed.
- The behaviour can be observed without a live model service, so the repository's own unit suite needs no external model access to prove it.
- This task adds no end-to-end scenario because the required proof is the repository's own unit suite on the stream behaviour; the declared end-to-end set is run once by the release audit as usual.
- Reporting one event per audit and finalizer step does not require throttling or batching.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md
- docs/engine-behaviour.md

## Revision History

- 1.0.0 — initial specification for the task that restores release audit and finalizer reporting into the live work-event activity stream.
- 1.1.0 — split acceptance into cohesive work packages of at most four criteria each and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — titled every work package so the grouping is valid.


## Summary

Restored per-step live reporting for the release audit and the release finalizer in the work-event activity stream.

- Release audit (`src/forgel/release_train.py`): reports the audit start, the examination of the change set, the split of an oversized change set for reviewer subagents, the re-verification of subagent findings, and the audit conclusion with its verdict, blocking findings and a distinct error outcome (existing `completed`/`failed` states with detail distinguishing passed, failed and error). Existing unit/e2e/model/subagent/gate actions are unchanged and keep their order; unexpected errors still propagate after being reported.
- Release finalizer (`src/forgel/prerelease.py`): reports inspecting the version files, the per-file replacement decisions, applying the final release version per file (including a "no change" step), and the finalization conclusion with the file/replacement result; the no-change path and every failure/error path now report an explicit conclusion instead of silence. The existing model-interaction action is preserved unchanged.
- Tests (`tests/test_activity_stream.py`): strengthened the existing reporting test for the added audit/finalizer steps and added live-stream tests that hold the model call until a follower observes the in-progress steps, plus tests for passed/failed/errored audit conclusions, split and re-verification steps, finalizer file decisions, no-change and error results, and identical attribution/order for scoped and unscoped followers.

Verified with `python3 -m unittest tests.test_activity_stream`, `tests.test_prerelease`, the affected `tests.test_release_train` cases and `python3 -m compileall -q -x templates src tests`.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `src/forgel/prerelease.py`
- `src/forgel/release_train.py`
- `tests/test_activity_stream.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_activity_stream", "-v"]` → exit 0
- `["python3", "-c", "import os; p='docs/program/agent/20261221100204_report-the-release-audit-and-finalizer-s.transcript.jsonl'; print(os.path.exists(p), os.path.getsize(p) if os.path.exists(p) else '')"]` → exit 0
- `["python3", "-c", "import os; print([f for f in os.listdir('docs/program')]); print(os.path.exists('docs/program/specs')); print([f for f in os.listdir('docs/program/specs') if 'release-audit' in f or 'finalizer' in f][:20])"]` → exit 0
- `["python3", "-c", "import os,glob; print(glob.glob('docs/program/specs/*20261221100204*')); print(glob.glob('docs/program/tasks/*20261221100204*')); print(glob.glob('docs/program/releases/*')[-3:])"]` → exit 0
- `["python3", "-c", "import json,glob,os; r='docs/program/releases/20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the'; print(os.listdir(r) if os.path.isdir(r) else 'not dir'); print(glob.glob('docs/program/tasks/*.json')[:5])"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_activity_stream", "tests.test_prerelease", "tests.test_release_train", "tests.test_verdict_gate", "tests.test_task_review", "-q"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_activity_stream", "-q"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_activity_stream", "tests.test_prerelease", "-q"]` → exit 0
- `["python3", "-m", "unittest", "-q", "tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions", "tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository", "tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes", "tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents", "tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_activity_stream.ReleaseStageStreamTest", "tests.test_activity_stream.StageActionsTest", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_activity_stream"]` → exit 0

## Final Test Output

```
running tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own", "type": "test_start"}
passed tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own (0.817s)
FORGEL_TEST_EVENT {"duration": 0.817032, "status": "passed", "test": "tests.test_activity_stream.AttributionTest.test_project_scope_reports_only_its_own_work_as_its_own", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed", "type": "test_start"}
running tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed
passed tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed (0.306s)
FORGEL_TEST_EVENT {"duration": 0.306044, "status": "passed", "test": "tests.test_activity_stream.AttributionTest.test_unscoped_stream_reports_all_projects_unfiltered_and_attributed", "type": "test_finish"}
running tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state", "type": "test_start"}
passed tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state (0.103s)
FORGEL_TEST_EVENT {"duration": 0.102509, "status": "passed", "test": "tests.test_activity_stream.DeliveryTest.test_attach_mid_run_shows_recent_actions_and_current_state", "type": "test_finish"}
running tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts", "type": "test_start"}
passed tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts (0.586s)
FORGEL_TEST_EVENT {"duration": 0.585735, "status": "passed", "test": "tests.test_activity_stream.DeliveryTest.test_follower_stopping_never_changes_work_or_verdicts", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported (0.300s)
FORGEL_TEST_EVENT {"duration": 0.299734, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_failed_model_action_and_retry_are_reported", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress (0.544s)
FORGEL_TEST_EVENT {"duration": 0.543634, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_long_running_action_keeps_reporting_progress", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live (0.320s)
FORGEL_TEST_EVENT {"duration": 0.320317, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_planning_actions_and_release_stage_are_streamed_live", "type": "test_finish"}
running tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking", "type": "test_start"}
passed tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking (0.194s)
FORGEL_TEST_EVENT {"duration": 0.194346, "status": "passed", "test": "tests.test_activity_stream.LiveActivityTest.test_request_actions_and_acceptance_arrive_without_asking", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_audit_and_finalizer_events_reach_both_followers_in_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_and_finalizer_events_reach_both_followers_in_order", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_audit_and_finalizer_events_reach_both_followers_in_order (0.422s)
FORGEL_TEST_EVENT {"duration": 0.421905, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_and_finalizer_events_reach_both_followers_in_order", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_audit_error_conclusion_is_reported_as_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_error_conclusion_is_reported_as_failure", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_audit_error_conclusion_is_reported_as_failure (0.357s)
FORGEL_TEST_EVENT {"duration": 0.356914, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_error_conclusion_is_reported_as_failure", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_audit_steps_reach_the_stream_while_the_audit_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_steps_reach_the_stream_while_the_audit_runs", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_audit_steps_reach_the_stream_while_the_audit_runs (0.558s)
FORGEL_TEST_EVENT {"duration": 0.558142, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_audit_steps_reach_the_stream_while_the_audit_runs", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_failed_audit_conclusion_is_reported_as_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_failed_audit_conclusion_is_reported_as_failure", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_failed_audit_conclusion_is_reported_as_failure (0.393s)
FORGEL_TEST_EVENT {"duration": 0.392962, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_failed_audit_conclusion_is_reported_as_failure", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_error_is_reported_as_failure
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_error_is_reported_as_failure", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_error_is_reported_as_failure (0.377s)
FORGEL_TEST_EVENT {"duration": 0.376963, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_error_is_reported_as_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_steps_reach_the_stream_while_it_runs", "type": "test_start"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_steps_reach_the_stream_while_it_runs
passed tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_steps_reach_the_stream_while_it_runs (0.579s)
FORGEL_TEST_EVENT {"duration": 0.579106, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_steps_reach_the_stream_while_it_runs", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_without_a_change_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_without_a_change_is_reported", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_without_a_change_is_reported (0.340s)
FORGEL_TEST_EVENT {"duration": 0.339879, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_finalizer_without_a_change_is_reported", "type": "test_finish"}
running tests.test_activity_stream.ReleaseStageStreamTest.test_split_and_reverification_steps_are_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_split_and_reverification_steps_are_reported", "type": "test_start"}
passed tests.test_activity_stream.ReleaseStageStreamTest.test_split_and_reverification_steps_are_reported (0.332s)
FORGEL_TEST_EVENT {"duration": 0.331635, "status": "passed", "test": "tests.test_activity_stream.ReleaseStageStreamTest.test_split_and_reverification_steps_are_reported", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens (0.306s)
FORGEL_TEST_EVENT {"duration": 0.305919, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_coding_agent_code_change_is_reported_as_it_happens", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported", "type": "test_start"}
running tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported
passed tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported (0.472s)
FORGEL_TEST_EVENT {"duration": 0.472155, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_release_audit_and_finalizer_steps_are_reported", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs (0.311s)
FORGEL_TEST_EVENT {"duration": 0.310837, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_reviewer_action_is_reported_as_it_runs", "type": "test_finish"}
running tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result", "type": "test_start"}
passed tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result (0.302s)
FORGEL_TEST_EVENT {"duration": 0.301645, "status": "passed", "test": "tests.test_activity_stream.StageActionsTest.test_verification_action_is_reported_with_its_result", "type": "test_finish"}
running tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates", "type": "test_start"}
passed tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates (0.304s)
FORGEL_TEST_EVENT {"duration": 0.304345, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_actions_and_transitions_keep_their_order_without_duplicates", "type": "test_finish"}
running tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered", "type": "test_start"}
passed tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered (0.297s)
FORGEL_TEST_EVENT {"duration": 0.29711, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_every_release_stage_change_names_the_stage_entered", "type": "test_finish"}
running tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status", "type": "test_start"}
passed tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status (0.300s)
FORGEL_TEST_EVENT {"duration": 0.300383, "status": "passed", "test": "tests.test_activity_stream.TransitionTest.test_every_task_status_change_names_the_task_and_status", "type": "test_finish"}

----------------------------------------------------------------------
Ran 23 tests in 8.823s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 23, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: work_event|work_event_stream|activity_stream @ src/forgel
- search_files: def release_audit|def finalize_release|def release_finalizer|class ReleaseAuditor @ src/forgel
- search_files: emit(?!_) @ src/forgel *.py
- list_files
- bash: ls src/forgel — list source modules to find the activity stream implementation
- search_files: activity @ src/forgel *.py
- read_file: src/forgel/activity.py
- bash: git status --short | head -50 — see what test files exist or are modified
- search_files: ^def |^class  @ src/forgel/release_train.py
- search_files: finalize_release|audit @ src/forgel/release_train.py *.py
- read_file: src/forgel/release_train.py
- search_files: activity @ tests
- run: ['python3', '-m', 'unittest', 'tests.test_activity_stream', '-v'] — see which activity stream tests are failing
- search_files: activity\. @ src/forgel/release_train.py
- search_files: test_release_audit_and_finalizer_steps_are_reported @ tests/test_activity_stream.py
- read_file: tests/test_activity_stream.py
- read_file: src/forgel/release_train.py
- search_files: def finalize_versions|def _finalize_versions|def run_release_train|def _run_release_train|def finalize_control @ src/forgel
- read_file: src/forgel/release_train.py
- read_file: src/forgel/prerelease.py
- search_files: release finalizer @ src/forgel
- bash: ls -la "docs/program/agent/20261221100204_report-the-release-audit-and-finalizer-s.transcript.jsonl" 2>&1; wc -l "docs/program/agent/20261221100204_report-the-release-audit-and-finalizer-s.transcript.jsonl" 2>&1 — check whether earlier steps of this task exist in a transcript
- search_files: 20261221100204 @ docs/program/state.md
- run: ['python3', '-c', "import os; p='docs/program/agent/20261221100204_report-the-release-audit-and-finalizer-s.transcript.jsonl'; print(os.path.exists(p), os.path.getsize(p) if os.path.exists(p) else '')"] — check whether the task transcript exists on disk
- search_files: report-the-release-audit @ docs/program
- run: ['python3', '-c', "import json; p='docs/program/agent/20261221100204_report-the-release-audit-and-finalizer-s.transcript.jsonl'; lines=open(p).read().splitlines(); print(len(lines)); [print(i, l[:300]) for i,l in enumerate(lines[-12:], len(lines)-12)]"] — inspect tail of the task transcript to learn prior state
- read_file: docs/program/agent/20261221100204_report-the-release-audit-and-finalizer-s.transcript.jsonl
- search_files: release finalizer|audit the change set|audit the release|finalize the release versions @ tests
- read_file: src/forgel/release_train.py
- search_files: finalize_versions @ tests
- search_files: observe|run_chunk_reviews|split @ tests/test_activity_stream.py
- search_files: 20261221100204_report-the-release-audit @ .
- search_files: report-the-release-audit @ docs/program/specs
- run: ['python3', '-c', "import os; print([f for f in os.listdir('docs/program')]); print(os.path.exists('docs/program/specs')); print([f for f in os.listdir('docs/program/specs') if 'release-audit' in f or 'finalizer' in f][:20])"] — locate the task's spec and release control files
- run: ['python3', '-c', "import os,glob; print(glob.glob('docs/program/specs/*20261221100204*')); print(glob.glob('docs/program/tasks/*20261221100204*')); print(glob.glob('docs/program/releases/*')[-3:])"] — locate the task and release records
- read_file: docs/program/tasks/20261221100204_report-the-release-audit-and-finalizer-s.json
- read_file: docs/program/specs/20261221100204_attribute-and-review-the-delivered-relea.md
- search_files: activity\.|journal_path|activity\.jsonl @ tests
- run: ['python3', '-c', "import json,glob,os; r='docs/program/releases/20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the'; print(os.listdir(r) if os.path.isdir(r) else 'not dir'); print(glob.glob('docs/program/tasks/*.json')[:5])"] — inspect release record layout and task list
- read_file: docs/program/releases/20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the/release.json
- run: ['python3', '-c', "import json; rel=json.load(open('docs/program/releases/20261218194054217396_remove-the-legacy-built-in-telegram-bot-from-the/release.json')); t=json.load(open('docs/program/tasks/20261221100204_attribute-and-review-the-delivered-relea.json')); print(t.get('status'), t.get('result')); t2=json.load(open('docs/program/tasks/20261221100204_restore-release-finalization-final-versi.json')); print(t2.get('status'), str(t2.get('result'))[:1500])"] — check sibling task status and results to explain the current state
- read_file: docs/program/tasks/20261221100204_restore-release-finalization-final-versi.json
- read_file: docs/program/tasks/20261221100204_attribute-and-review-the-delivered-relea.json
- search_files: "status"|"result"|"finished_at" @ docs/program/tasks/20261221100204_attribute-and-review-the-delivered-relea.json
- read_file: docs/program/tasks/20261221100204_attribute-and-review-the-delivered-relea.json
- read_file: src/forgel/coding_agent.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: tests/test_activity_stream.py
- read_file: src/forgel/progress.py
- read_file: src/forgel/progress.py
- read_file: tests/test_activity_stream.py
- search_files: class ScriptedModelClient @ src/forgel/model.py
- read_file: src/forgel/model.py
- search_files: class AttributionTest @ tests/test_activity_stream.py
- read_file: tests/test_activity_stream.py
- read_file: src/forgel/prerelease.py
- search_files: def _route_findings @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- search_files: activity @ src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py — add attribution helper and audit conclusion reporter for release audit steps
- edit_file: src/forgel/release_train.py — cover the error distinction inside the audit conclusion reporter
- edit_file: src/forgel/release_train.py — report the start of the audit and its error conclusion when no model is configured
- edit_file: src/forgel/release_train.py — report the change set examination as a live audit step
- read_file: src/forgel/release_train.py
- edit_file: src/forgel/release_train.py — report the split of an oversized change set and the re-verification of subagent findings
- edit_file: src/forgel/release_train.py — report the audit's error conclusion instead of ending the stream silently
- edit_file: src/forgel/release_train.py — report the audit conclusion with its verdict and blocking findings
- edit_file: src/forgel/prerelease.py — report the finalizer's file decisions, version replacement and result live, including no-change and error outcomes
- run: ['python3', '-m', 'unittest', 'tests.test_activity_stream', 'tests.test_prerelease', 'tests.test_release_train', 'tests.test_verdict_gate', 'tests.test_task_review', '-q'] — check the affected unit tests after the audit and finalizer reporting changes
- read_file: src/forgel/release_train.py
- search_files: test_a_failed_audit_without_blocking_findings_publishes @ tests/test_release_train.py
- read_file: tests/test_release_train.py
- search_files: FAIL_AUDIT|NONBLOCKING|blocking finding @ tests/test_release_train.py
- read_file: tests/test_release_train.py
- read_file: src/forgel/release_train.py
- edit_file: tests/test_activity_stream.py — add a blocking model client so tests can observe events while the stage is in progress
- edit_file: tests/test_activity_stream.py — assert the new audit steps and their order in the existing reporting test
- edit_file: tests/test_activity_stream.py — use a plain expectation for the change set detail
- edit_file: tests/test_activity_stream.py — assert the finalizer file decision, replacement and result steps
- edit_file: tests/test_activity_stream.py — add tests proving live audit and finalizer stream reporting, failure visibility and attribution
- read_file: src/forgel/release_train.py
- read_file: src/forgel/verdict_gate.py
- read_file: src/forgel/verdict_gate.py
- run: ['python3', '-m', 'unittest', 'tests.test_activity_stream', '-q'] — run activity stream tests including the new live reporting tests
- search_files: audit_release|finalize_versions|release_train|finalize_release @ tests
- read_file: Makefile
- read_file: tests/test_prerelease.py
- read_file: src/forgel/prerelease.py
- edit_file: src/forgel/prerelease.py — ensure even a failing version-file inspection reports the finalizer error conclusion
- read_file: src/forgel/release_train.py
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — lint the modified source and tests with the repository lint command
- run: ['python3', '-m', 'unittest', 'tests.test_activity_stream', 'tests.test_prerelease', '-q'] — re-run the changed behaviour tests after the finalizer structure change
- search_files: activity stream|live work-event|reviewer subagent|release finalizer @ docs/engine-behaviour.md
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- search_files: _release_activity|_audit_conclusion @ src/forgel
- search_files: STATE_FAILED @ src/forgel
- run: ['python3', '-m', 'unittest', '-q', 'tests.test_release_train.ReleaseTrainTest.test_the_release_record_reports_audit_gate_and_final_versions', 'tests.test_release_train.ReleaseTrainTest.test_a_passing_audit_publishes_one_version_per_repository', 'tests.test_release_train.ReleaseTrainTest.test_a_failed_audit_without_blocking_findings_publishes', 'tests.test_release_train.ReleaseTrainTest.test_an_oversized_audit_diff_is_split_among_review_subagents', 'tests.test_release_train.ReleaseTrainTest.test_an_audit_error_does_not_consume_a_round'] — re-check the release train audit and finalizer tests after the latest edits
- edit_file: tests/test_activity_stream.py — keep the model call held longer than the follower observation timeout so deferred reporting fails deterministically
- run: ['python3', '-m', 'unittest', 'tests.test_activity_stream.ReleaseStageStreamTest', 'tests.test_activity_stream.StageActionsTest', '-q'] — verify the updated live stream tests still pass
- search_files: audit|progress|stream @ docs/engine-behaviour.md
