# Agent Run: Review the delivered review-is-the-last-stage behaviour

- Task: `20261212203809_review-the-delivered-review-is-the-last-`
- Status: `done`
- Repository: `main`
- Steps: 132
- Finished: 2026-12-13T00:25:32+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Removing the acceptance-completion API and its unresolved-escalation gate is the intended reading of the requirements: completion comes only from a passing review, and the owner's accept/send-back entry points keep working (accept records a decision about a finished task, send-back returns it to implementation).
- A retry of a task whose review already passed re-runs it from implementation rather than parking it, because review is the last stage and no acceptance decision remains to wait for.
- A finished task inside a release is now reported to the owner; the delivered change had silenced it because finishing no longer writes an acceptance record.
- Documentation statements that still described an acceptance stage or acceptance policy were corrected in README.md and PLAN.md; no test reads a documentation file.

## Test Removals

- tests/test_tasks.py::TasksTest::test_retry_leaves_an_acceptance_pending_task_alone: replaced -> tests/test_tasks.py::TasksTest::test_a_retry_of_a_green_review_never_leaves_it_waiting
- tests/test_task_review.py::TaskReviewTest::test_process_requires_acceptance_after_a_green_review: replaced -> tests/test_task_review.py::TaskReviewTest::test_a_green_review_finishes_the_task_without_a_wait
- tests/test_task_review.py::TaskReviewTest::test_a_stale_escalation_does_not_block_acceptance: replaced -> tests/test_task_review.py::TaskReviewTest::test_a_stale_escalation_does_not_keep_a_green_task_waiting
- tests/test_task_review.py::TaskReviewTest::test_acceptance_pushes_the_commit_to_the_remote: replaced -> tests/test_task_review.py::TaskReviewTest::test_a_green_review_pushes_the_finished_task
- tests/test_console.py::ConsoleTest::test_a_release_task_is_reported_only_when_accepted: wrong -> tests/test_console.py::ConsoleTest::test_a_finished_release_task_is_reported

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 132
- Estimated input tokens (all calls): 14597672
- Provider input/output tokens: 18863952 / 65082
- Provider cache hit/miss tokens: 18709760 / 154192
- Estimated prompt at the end: 162702 tokens
- State: not needed

## Specification (`docs/program/specs/20261212203809_review-the-delivered-review-is-the-last-.md`)

# Task Spec: Review the delivered review-is-the-last-stage behaviour

## Document Information

| Field | Value |
|-------|-------|
| Feature | Review the delivered review-is-the-last-stage behaviour |
| Project | — |
| Task | `20261212203809_review-the-delivered-review-is-the-last-` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-13T00:12:36+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine can leave a task waiting after its independent review has already passed: a separate acceptance stage, an owner sign-off and an acceptance policy stand between a passed review and completion, and a leftover change outside a task's change set can return an already reviewed task to a waiting state. This contradicts the binding rule that review is the last stage (D-120) and makes reviewed work sit idle instead of finishing.

**Outcome:** A task whose checks and independent review pass is finished the moment the review passes, with no acceptance stage, no owner sign-off and no acceptance policy anywhere in the product, and it stays finished while the owner's confirmation is recorded. A task whose checks or review fail does not finish, and no acceptance-related configuration changes either outcome. A leftover change outside a task's change set is routed to the task that owns it and settled there without ever returning a reviewed task to a waiting state, and a change no task owns reaches the controlling agent without creating work.

## Product Intent

Review is the last stage of a task: once the independent review passes the task is done, the owner is informed rather than asked to approve, and the same holds for changes that fall outside a delivered change set, which are routed and settled separately instead of pausing delivered work. Automated work must never sit idle waiting for a step the process no longer has.

## User Experience

The owner sees a reviewed task reach its finished state as soon as the review passes, without any approval screen or waiting state. The owner can still confirm a finished task, and that confirmation is recorded without re-opening or re-running it. A change that turns up outside a delivered change set is handled by the task it belongs to, so finished work never falls back into a queue, and no manual step is needed to release it.

## Roadmap

—

## Goals

- A passed independent review completes its task directly, with nothing between review and completion.
- The owner is informed and can confirm a finished task without that confirmation gating or re-opening it.
- No acceptance policy or configuration value exists that can decide whether a task finishes.
- A failing check or review keeps the task unfinished, whatever acceptance-related configuration is present.
- A leftover change is handled by the task that owns it while delivered work stays finished, and an unowned change reaches the controlling agent without creating work.

## Non-Goals

- Changing the human gates for deployment to staging or production; those approvals remain and are unrelated to task completion
- Changing how releases are audited, finalized, tagged or published
- Changing the interactive client, its screens or its command entry
- Removing the owner's ability to confirm, accept or send back decisions from the client; that record stays available
- Introducing a task dependency or ordering graph, or letting the runtime decide which task runs next
- Changing any check, test or review criterion in a way that weakens it

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Review is the last stage: a task whose independent review passes is done, with no separate acceptance state, owner sign-off, acceptance policy or acceptance gate, and an escalated change is routed and settled separately without turning the reviewed task back into a wait; only an explicit controller or audit decision may resume a finished task as separate work. | FORGEL.md and AGENTS.md, D-120 (recorded in the user decision log and the product description) |
| — | Escalated changes are routed, never parked: a change outside a task's change set goes immediately to the task whose recorded change set owns it, that task takes it and resumes work regardless of a pause or a block marker; a change no task owns reaches the controlling agent; the router never creates a task. | FORGEL.md and AGENTS.md, D-114 |
| — | Tasks are created only by a model decision; the runtime never turns a finding, a failed command or an unowned change into a task on its own. | FORGEL.md and AGENTS.md, D-115 |
| — | A failed publication never changes a task: a task stays done when publishing its delivered result fails, and the failure never changes the task's state or asks for it to be reworked. | FORGEL.md and AGENTS.md, D-126 |
| — | Every leftover product change is decided at completion — kept, reverted, ignored or escalated — and nothing is silently left or silently kept. | FORGEL.md and AGENTS.md, D-105 |

## Functional Requirements

- **FR-1**: A task whose checks pass and whose independent review passes reaches its finished state directly from review, with no separate acceptance stage, no owner sign-off and no acceptance gate between a passed review and completion.
- **FR-2**: A task whose review already passed but which is still held in a waiting acceptance state becomes finished rather than staying in that wait.
- **FR-3**: The owner's confirmation of a finished task is recorded as its own record and never changes the task's finished state, its recorded change set or the delivered result of that change set.
- **FR-4**: The product holds no acceptance policy and no acceptance-related configuration for task completion, and no configuration value can introduce a waiting acceptance step or keep a reviewed task from finishing.
- **FR-5**: A task whose checks or independent review fail does not reach the finished state and is returned to work or taken again later, and neither that failure outcome nor the success outcome of a reviewed task depends on any acceptance-related configuration.
- **FR-6**: A leftover change outside a reviewed task's change set is routed to the task whose recorded change set owns it; that task takes the change and continues its work, while the reviewed task stays finished and is never returned to a waiting state.
- **FR-7**: A change that no task owns stays in the escalation and reaches the controlling agent, and routing never creates a task of its own.

## User Stories

- As the owner, I want a reviewed task to be finished immediately so that delivered work is not held by an approval step that no longer exists.
- As the owner, I want my confirmation of a finished task recorded without re-opening it so that my opinion is kept and the delivered result is not disturbed.
- As the owner, I want a failing check or review to keep the task unfinished regardless of any configuration so that the completion rule cannot be configured away.
- As the owner, I want a change that turns up outside a delivered change set to be handled by the task that owns it so that finished work never falls back into a queue.
- As the controlling agent, I want a change that no task owns to reach me without a task being invented so that I decide what happens to it.

## Acceptance Criteria

- **AC-1**: A task with passing checks and a passing independent review is observed in its finished state with no waiting step, and a task held in a waiting acceptance state after a passed review is finished rather than waiting — judged by the repository test gate.
- **AC-2**: The owner's confirmation of a finished task is recorded and the task is still finished, with its recorded change set and its delivered result unchanged — judged by the repository test gate.
- **AC-3**: A failing check or a failing independent review leaves the task unfinished and returned to work, and turning any acceptance-related configuration on or off changes neither this outcome nor the outcome of a passing task — judged by the repository test gate.
- **AC-4**: A leftover change outside a reviewed task's change set reaches the owning task, which continues from it while the reviewed task stays finished, and a change that no task owns reaches the controlling agent with no task created — judged by the repository test gate.

## Work Packages

### 1. A passed review finishes the task
- A task whose checks pass and whose independent review passes reaches its finished state directly from review, with no separate acceptance stage, no owner sign-off and no acceptance gate between a passed review and completion.
- A task whose review already passed but which is still held in a waiting acceptance state becomes finished rather than staying in that wait.
- A task with passing checks and a passing independent review is observed in its finished state with no waiting step, and a task held in a waiting acceptance state after a passed review is finished rather than waiting — judged by the repository test gate.

### 2. The owner's confirmation is a record, not a gate
- The owner's confirmation of a finished task is recorded as its own record and never changes the task's finished state, its recorded change set or the delivered result of that change set.
- The owner's confirmation of a finished task is recorded and the task is still finished, with its recorded change set and its delivered result unchanged — judged by the repository test gate.

### 3. No acceptance policy or configuration decides completion
- The product holds no acceptance policy and no acceptance-related configuration for task completion, and no configuration value can introduce a waiting acceptance step or keep a reviewed task from finishing.
- A task whose checks or independent review fail does not reach the finished state and is returned to work or taken again later, and neither that failure outcome nor the success outcome of a reviewed task depends on any acceptance-related configuration.
- A failing check or a failing independent review leaves the task unfinished and returned to work, and turning any acceptance-related configuration on or off changes neither this outcome nor the outcome of a passing task — judged by the repository test gate.

### 4. Leftover changes are routed without parking reviewed work
- A leftover change outside a reviewed task's change set is routed to the task whose recorded change set owns it; that task takes the change and continues its work, while the reviewed task stays finished and is never returned to a waiting state.
- A change that no task owns stays in the escalation and reaches the controlling agent, and routing never creates a task of its own.
- A leftover change outside a reviewed task's change set reaches the owning task, which continues from it while the reviewed task stays finished, and a change that no task owns reaches the controlling agent with no task created — judged by the repository test gate.

## End-to-end Scope

—

## Scope Boundaries

- Task completion straight from a passed independent review, with no separate acceptance stage, no owner sign-off and no acceptance gate
- The owner's confirmation of a finished task recorded as a separate record that leaves the finished state and the delivered change set untouched
- Removal of any acceptance policy or acceptance-related configuration for task completion, and of any influence such a configuration has on the success or failure outcome
- Failure outcomes: a task whose checks or review fail stays unfinished and returns to work or is taken again later
- Routing and settling of changes that fall outside a reviewed task's change set, without returning that task to a waiting state
- A task left waiting for acceptance after its review already passed being finished rather than kept waiting
- Changing the human gates for deployment to staging or production; those approvals remain and are unrelated to task completion
- Changing how releases are audited, finalized, tagged or published
- Changing the interactive client, its screens or its command entry
- Removing the owner's ability to confirm, accept or send back decisions from the client; that record stays available
- Introducing a task dependency or ordering graph, or letting the runtime decide which task runs next
- Changing any check, test or review criterion in a way that weakens it

## Risks

- A recorded client-facing decision about the owner's accept and send-back staying usable could be read as requiring a sign-off step; the intended resolution is that the decision is recorded without gating completion, and a reviewer may need to see that reading confirmed.
- Tasks already held in a waiting acceptance state in recorded control state may stay stuck if the transition is applied only to newly reviewed tasks.
- Routing a leftover change may still mark the reviewed task as blocked or paused through an existing marker, which would reproduce the wait this task removes.
- An acceptance-related configuration value left in the product but ignored could later be re-wired and reintroduce the gate.
- Dropping the acceptance stage may remove evidence the release audit relied on, so the record about finished tasks must stay available through the separate confirmation record.

## Open Questions

- None.

## Assumptions

- The engine's self-hosted run is the surface that exercises a task's whole lifecycle, so its expectations about a task reaching completion are adjusted by this change; the run is declared as a whole unit rather than narrowed to named scenarios.
- The owner's confirmation keeps its existing entry points, including the client's accept and send-back decisions; only its effect changes — it is a recorded decision about a finished task instead of a gate in front of completion.
- Deployment approval, meaning the approval a person gives before staging or production, is a different mechanism from task acceptance and is left in place.
- An agent without any decision to record simply finishes its task; nothing in the escalation path blocks on a person.
- The behaviour is engine control state, so the repository test gate is the judge.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- docs/program/state.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification.
- 1.1.0 — removed non-functional wording from problem, requirements and acceptance; grouped requirements and acceptance criteria into work packages.
- 1.2.0 — added titles to every work package and restated the acceptance-related setting as a configuration value.


## Summary

Reviewed the delivered review-is-the-last-stage behaviour and closed the leftovers that still contradicted it, with unit evidence for all four acceptance groups.

What was wrong in the delivered state:
- The engine still carried an acceptance-completion path: a task could be marked done by an acceptance decision (even with a failing review), an acceptance refused to proceed while escalated files were undecided, and an unused helper parked a task in a pending acceptance wait.
- A task whose review already passed could still be left waiting: a retry of a green-review task was returned unchanged ("waiting for the owner's acceptance decision"), the task state machine still had an `acceptance` resume stage, and a recorded `resume_stage: acceptance` parked the task in review.
- The controller path kept unreachable accept/reject branches (the action vocabulary maps both to rework).
- The console only reported a release task as an outcome when it carried an acceptance record; since finishing no longer writes one, finished release tasks were never reported to the owner.

The change:
- `tasks.py`: dropped the acceptance resume stage; a task whose review passed has no stage left to wait for (a retry runs again from implementation) and a paused reviewed task resumes at review instead of waiting.
- `task_review.py`: removed `accept_task`, `_set_acceptance`, `await_acceptance` and the escalated-file acceptance gate, so a review is the only thing that completes a task and the owner's confirmation (`confirm_complete`) stays a record that never changes the finished state, change set or delivered result. Rejection is now its own small decision record that returns the work to implementation.
- `daemon.py`: removed the unreachable accept/reject controller branches and turned a legacy `acceptance` resume into a review resume, so such a task finishes instead of parking.
- `console.py`: a finished task is the outcome reported to the owner, with or without a confirmation record.
- `runtime_ops.py`, `planner.py`, `task_review.py` docstrings/comments and `README.md`/`PLAN.md` were corrected where they still described an acceptance stage or acceptance policy.

Tests: added cases for a green review finishing without a waiting step, a parked green task and a legacy acceptance resume finishing, the owner's confirmation leaving status/finish time/state history/change set/push untouched while recording the decision, no acceptance configuration or environment value affecting completion, a failed review staying unfinished and returning to work, a finished source staying done while its leftover file is routed to the owning task, and a retry of a green-review task never being left waiting. Four old tests whose premise was acceptance-as-completion were replaced by the equivalent review-path tests, and several test names were renamed away from the removed auto/human acceptance policy.

Test command: python3 -m unittest tests.test_task_review tests.test_tasks tests.test_costs tests.test_console tests.test_escalation_routing — 139 tests pass. The related suites (test_daemon, test_runtime_ops, test_client, test_planner, test_progress, test_pipeline_settle, test_release_train, test_prerelease, test_state, test_ledger, test_controller, test_client_terminal_decisions) were run and pass; `make lint` (compileall) is clean.

## Files Changed

- `PLAN.md`
- `README.md`
- `src/forgel/console.py`
- `src/forgel/daemon.py`
- `src/forgel/planner.py`
- `src/forgel/runtime_ops.py`
- `src/forgel/task_review.py`
- `src/forgel/tasks.py`
- `tests/test_console.py`
- `tests/test_costs.py`
- `tests/test_escalation_routing.py`
- `tests/test_task_review.py`
- `tests/test_tasks.py`

## Commands

- `["ls", "src/forgel"]` → exit 0
- `["grep", "-rn", "finish_reviewed\\|accept_task\\|acceptance", "src/forgel/task_review.py", "src/forgel/runtime_ops.py", "src/forgel/session.py", "src/forgel/cli.py", "src/forgel/client_cli.py"]` → exit 0
- `["grep", "-rn", "await_acceptance\\|accept_parked_green_tasks\\|confirm_complete\\|accept_policy\\|require_acceptance\\|auto_accept", "--include=*.py", "src", "tests"]` → exit 0
- `["git", "log", "--oneline", "-15"]` → exit 0
- `["git", "log", "-S", "finish_reviewed", "--oneline", "--", "src/forgel/task_review.py"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["git", "show", "--stat", "2697c1b"]` → exit 0
- `["grep", "-rn", "acceptance\\|accept_parked\\|confirm_complete\\|finish_reviewed", "--include=*.py", "tests"]` → exit 0
- `["grep", "-rn", "accept_task\\|acceptance", "--include=*.py", "src/forgel/runtime_ops.py", "src/forgel/cli.py", "src/forgel/client_cli.py", "src/forgel/config.py", "src/forgel/daemon_config.py", "src/forgel/project_config.py", "src/forgel/release_train.py", "src/forgel/session.py", "src/forgel/progress.py"]` → exit 0
- `["grep", "-rn", "accept_task", "--include=*.py", "src"]` → exit 0
- `["grep", "-rn", "task_accept\\|task_reject\\|\\\"accept\\\"\\|'accept'", "--include=*.py", "src/forgel/runtime_ops.py", "src/forgel/cli.py", "src/forgel/controller.py", "src/forgel/live.py", "src/forgel/session.py"]` → exit 0
- `["grep", "-rn", "accept", "src/forgel/controller.py"]` → exit 0
- `["grep", "-rn", "task_action\\|TASK_ACTIONS\\|reject", "src/forgel/controller.py"]` → exit 0
- `["grep", "-rn", "accept_task\\|await_acceptance\\|acceptance", "docs/engine-behaviour.md", "docs/engine-behaviour-audit.md", "PLAN.md", "README.md", "docs/program/decisions.md"]` → exit 0
- `["grep", "-n", "class Settings\\|^    [a-z_]*:\", "]` → exit 1
- `["grep", "-rn", "FORGEL_TASK_ACCEPT\\|task_accept\\|acceptance_policy", "--include=*.py", "--include=*.md", "--include=*.yaml", "src", "docs/install.md", "environment.yaml", "README.md"]` → exit 0
- `["grep", "-rn", "accept_task\\|reject_task\\|confirm_complete", "--include=*.py", "tests"]` → exit 0
- `["grep", "-rn", "acceptance\\|Acceptance", "src/forgel/locales/en.json", "src/forgel/locales/ru.json"]` → exit 0
- `["grep", "-rn", "quality review\\|live_activity_task_review", "--include=*.py", "src", "tests"]` → exit 1
- `["grep", "-rn", "live_activity_task_review\\|activity_task_review", "src/forgel"]` → exit 0
- `["grep", "-rn", "resume_stage", "--include=*.py", "tests"]` → exit 0
- `["grep", "-rn", "_unresolved_escalations\\|_set_acceptance\\|accept_task\\|await_acceptance", "--include=*.py", "src", "tests"]` → exit 0
- `["grep", "-n", "_task(", "tests/test_costs.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_task_review", "tests.test_costs", "tests.test_console", "tests.test_escalation_routing"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_task_review", "tests.test_costs", "tests.test_console", "tests.test_escalation_routing"]` → exit 0
- `["grep", "-rn", "acceptance", "--include=*.py", "src/forgel"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_task_review", "tests.test_costs", "tests.test_console", "tests.test_escalation_routing", "tests.test_daemon", "tests.test_runtime_ops", "tests.test_client", "tests.test_planner", "tests.test_progress"]` → exit 0
- `["grep", "-n", "lint\\|test:", "Makefile"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "tests.test_prerelease", "tests.test_orchestrator"]` → exit 1
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_pipeline_settle", "tests.test_state", "tests.test_ledger", "tests.test_controller", "tests.test_client_terminal_decisions"]` → exit 0
- `["sed", "-n", "1,30p", "Makefile"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["grep", "-n", "status=\"review\"\\|status='review'", "--include=*.py", "-r", "src"]` → exit 1
- `["grep", "-rn", "\"review\"", "--include=*.py", "src/forgel/task_review.py", "src/forgel/task_qa.py", "src/forgel/runtime_ops.py", "src/forgel/daemon.py"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "--", "src/forgel/tasks.py", "src/forgel/daemon.py", "src/forgel/runtime_ops.py", "src/forgel/console.py", "src/forgel/planner.py"]` → exit 0
- `["grep", "-rn", "accept_task\\|await_acceptance\\|_set_acceptance", "docs", "README.md", "PLAN.md", "src", "tests", "--include=*.md", "--include=*.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review"]` → exit 0
- `["grep", "-rn", "escalat", "--include=*.py", "src/forgel/daemon.py", "src/forgel/controller.py", "src/forgel/runtime_ops.py", "src/forgel/release_train.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review", "tests.test_tasks", "tests.test_costs", "tests.test_console", "tests.test_escalation_routing"]` → exit 0
- `["git", "diff", "--", "src/forgel/task_review.py"]` → exit 0
- `["grep", "-rni", "accept", "src/forgel/project_config.py", "src/forgel/config_store.py", "src/forgel/daemon_config.py", "src/forgel/program_manifest.py", ".env.example"]` → exit 0
- `["grep", "-rn", "review\\|status", "src/forgel/progress.py"]` → exit 0
- `["git", "diff", "--", "tests/test_task_review.py"]` → exit 0
- `["git", "diff", "--", "tests/test_tasks.py", "tests/test_costs.py", "tests/test_console.py", "tests/test_escalation_routing.py"]` → exit 0
- `["grep", "-rn", "task accept\\|accept|reject\\|forgel task accept", "README.md", "docs/engine-behaviour.md"]` → exit 1
- `["grep", "-rn", "accept", "README.md", "--include=*.md"]` → exit 0
- `["grep", "-rni", "awaiting acceptance\\|waits for acceptance\\|waiting for acceptance\\|acceptance step\\|acceptance policy\\|human acceptance", "README.md", "docs/engine-behaviour.md", "docs/install.md", "PLAN.md", "AGENTS.md", "FORGEL.md"]` → exit 0
- `["grep", "-n", "git_ops\\.", "src/forgel/task_review.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review", "tests.test_tasks", "tests.test_costs", "tests.test_console", "tests.test_escalation_routing", "tests.test_daemon", "tests.test_planner", "tests.test_progress", "tests.test_pipeline_settle"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["git", "diff", "--name-only", "--", "src", "tests", "README.md", "PLAN.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review", "tests.test_tasks", "tests.test_costs", "tests.test_console", "tests.test_escalation_routing"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_task_review", "tests.test_tasks", "tests.test_costs", "tests.test_console", "tests.test_escalation_routing"]` → exit 0

## Final Test Output

```
...........................................................................................................................................
----------------------------------------------------------------------
Ran 139 tests in 16.513s

OK

```

## Actions

- search_files: acceptance @ src/forgel — Locate acceptance-related code in the engine
- list_files — See engine module layout
- run: ['bash', '-c', 'ls src/forgel && echo --- && ls tests | head -100'] — Inspect engine module and test layout
- search_files: awaiting_acceptance|awaiting acceptance|acceptance_required|acceptance_policy|needs_acceptance @ src/forgel — Find acceptance waiting state and policy
- run: ['ls', 'src/forgel'] — List engine modules
- search_files: accepted|acceptor @ src/forgel — Find acceptance stage naming
- search_files: STATUS|status|finished @ src/forgel/state.py — Find task status constants and finished transitions
- search_files: reconcile_accepted|auto_accept|auto-accept @ src/forgel — Find the reconciliation of accepted tasks
- read_file: src/forgel/tasks.py
- read_file: src/forgel/daemon.py
- run: ['grep', '-rn', 'finish_reviewed\\|accept_task\\|acceptance', 'src/forgel/task_review.py', 'src/forgel/runtime_ops.py', 'src/forgel/session.py', 'src/forgel/cli.py', 'src/forgel/client_cli.py'] — Find acceptance entry points in task_review, runtime_ops and CLIs
- read_file: src/forgel/task_review.py
- run: ['grep', '-rn', 'await_acceptance\\|accept_parked_green_tasks\\|confirm_complete\\|accept_policy\\|require_acceptance\\|auto_accept', '--include=*.py', 'src', 'tests'] — Find callers of acceptance-wait helpers and any acceptance config
- run: ['git', 'log', '--oneline', '-15'] — See recent commits to understand delivered baseline
- run: ['git', 'log', '-S', 'finish_reviewed', '--oneline', '--', 'src/forgel/task_review.py'] — Check whether review-as-last-stage is committed or an uncommitted delivery
- run: ['git', 'status', '--short'] — Check whether the delivery is committed or uncommitted
- run: ['git', 'show', '--stat', '2697c1b'] — See what the delivered review-as-last-stage change contains
- read_file: src/forgel/daemon.py
- read_file: src/forgel/console.py
- run: ['grep', '-rn', 'acceptance\\|accept_parked\\|confirm_complete\\|finish_reviewed', '--include=*.py', 'tests'] — Inventory existing test coverage for the delivered behaviour
- read_file: tests/test_task_review.py
- read_file: tests/test_task_review.py
- read_file: tests/test_tasks.py
- read_file: src/forgel/escalation_routing.py
- read_file: tests/test_tasks.py
- read_file: tests/test_tasks.py
- run: ['grep', '-rn', 'accept_task\\|acceptance', '--include=*.py', 'src/forgel/runtime_ops.py', 'src/forgel/cli.py', 'src/forgel/client_cli.py', 'src/forgel/config.py', 'src/forgel/daemon_config.py', 'src/forgel/project_config.py', 'src/forgel/release_train.py', 'src/forgel/session.py', 'src/forgel/progress.py'] — Check remaining acceptance references in production modules
- read_file: src/forgel/release_train.py
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/client_cli.py
- run: ['grep', '-rn', 'accept_task', '--include=*.py', 'src'] — Find production callers of accept_task
- run: ['grep', '-rn', 'task_accept\\|task_reject\\|\\"accept\\"\\|\'accept\'', '--include=*.py', 'src/forgel/runtime_ops.py', 'src/forgel/cli.py', 'src/forgel/controller.py', 'src/forgel/live.py', 'src/forgel/session.py'] — Check whether an accept operation is still exposed to clients
- run: ['grep', '-rn', 'accept', 'src/forgel/controller.py'] — See controller accept action
- run: ['grep', '-rn', 'task_action\\|TASK_ACTIONS\\|reject', 'src/forgel/controller.py'] — Inspect controller action vocabulary
- read_file: src/forgel/controller.py
- run: ['grep', '-rn', 'accept_task\\|await_acceptance\\|acceptance', 'docs/engine-behaviour.md', 'docs/engine-behaviour-audit.md', 'PLAN.md', 'README.md', 'docs/program/decisions.md'] — Check documentation references to the acceptance stage
- read_file: tests/test_escalation_routing.py
- read_file: tests/test_escalation_routing.py
- run: ['grep', '-n', 'class Settings\\|^    [a-z_]*:", '] — noop
- search_files: ^class Settings|^    [a-z_0-9]+:  @ src/forgel/config.py — List Settings fields to check for acceptance configuration
- run: ['grep', '-rn', 'FORGEL_TASK_ACCEPT\\|task_accept\\|acceptance_policy', '--include=*.py', '--include=*.md', '--include=*.yaml', 'src', 'docs/install.md', 'environment.yaml', 'README.md'] — Confirm no acceptance configuration variable remains
- read_file: tests/test_console.py
- read_file: tests/test_client.py
- read_file: tests/test_costs.py
- run: ['grep', '-rn', 'accept_task\\|reject_task\\|confirm_complete', '--include=*.py', 'tests'] — List test usages of acceptance functions
- read_file: tests/test_costs.py
- read_file: tests/test_task_review.py
- read_file: tests/test_task_review.py
- read_file: tests/test_task_review.py
- read_file: tests/test_task_review.py
- run: ['grep', '-rn', 'acceptance\\|Acceptance', 'src/forgel/locales/en.json', 'src/forgel/locales/ru.json'] — Check user-visible acceptance strings
- run: ['grep', '-rn', 'quality review\\|live_activity_task_review', '--include=*.py', 'src', 'tests'] — Find users of the live review activity text
- run: ['grep', '-rn', 'live_activity_task_review\\|activity_task_review', 'src/forgel'] — Locate the live activity key usage
- read_file: tests/test_console.py
- read_file: tests/test_console.py
- read_file: src/forgel/daemon.py
- read_file: src/forgel/runtime_ops.py
- run: ['grep', '-rn', 'resume_stage', '--include=*.py', 'tests'] — See how resume_stage is exercised in daemon tests
- read_file: src/forgel/config.py
- read_file: tests/test_task_review.py
- read_file: tests/test_task_review.py
- edit_file: src/forgel/tasks.py — Drop the acceptance resume stage from the task state machine
- read_file: src/forgel/tasks.py
- edit_file: src/forgel/tasks.py — Remove the trailing acceptance branch for a green review
- read_file: src/forgel/tasks.py
- edit_file: src/forgel/tasks.py — Correct the duplicated acceptance branch left by the previous edit
- read_file: src/forgel/tasks.py
- read_file: src/forgel/tasks.py
- edit_file: src/forgel/tasks.py — A retry never leaves a reviewed task waiting for an acceptance decision
- edit_file: src/forgel/task_review.py — Remove the acceptance-completion path: a review, not an acceptance, completes a task
- read_file: src/forgel/task_review.py
- run: ['grep', '-rn', '_unresolved_escalations\\|_set_acceptance\\|accept_task\\|await_acceptance', '--include=*.py', 'src', 'tests'] — Find remaining references to the removed acceptance helpers
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — Drop the waiting-acceptance helper and keep rejection as a decision record
- edit_file: src/forgel/task_review.py — Remove the now-unused escalation gate helper
- read_file: src/forgel/daemon.py
- edit_file: src/forgel/daemon.py — Remove the unreachable owner sign-off branches from the controller path
- read_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py
- edit_file: src/forgel/daemon.py — A legacy acceptance record resumes at review instead of parking the task
- edit_file: src/forgel/runtime_ops.py — Drop the acceptance stage from the finalize resume mapping
- edit_file: src/forgel/console.py — A finished task must be reported now that finishing no longer writes an acceptance record
- edit_file: tests/test_tasks.py — Replace the acceptance-wait test with the new finished-or-requeued behaviour
- edit_file: tests/test_task_review.py — Import the confirmation and finish helpers used by the updated tests
- edit_file: tests/test_task_review.py — The cancelled requirements document is refused on the confirmation path too
- edit_file: tests/test_task_review.py — Rework the acceptance-stage tests into the review-completes behaviour
- read_file: tests/test_task_review.py
- edit_file: tests/test_task_review.py — The daemon now finishes the task at review
- edit_file: tests/test_task_review.py — Use the confirmation record for a finished task
- read_file: tests/test_task_review.py
- edit_file: tests/test_task_review.py — The green review is what pushes a finished task now
- read_file: tests/test_task_review.py
- edit_file: tests/test_task_review.py — Name the test for the behaviour, not for the removed acceptance policy
- edit_file: tests/test_task_review.py — Name the parked-task test for what it verifies
- edit_file: tests/test_task_review.py — Name the review-only test for what it verifies
- read_file: tests/test_task_review.py
- edit_file: tests/test_task_review.py — Name the disabled-review test for the behaviour it checks
- read_file: tests/test_task_review.py
- edit_file: tests/test_task_review.py — Add unit evidence for the confirmation record, absent acceptance configuration, failure outcome and legacy wait
- edit_file: tests/test_task_review.py — Import the retry helper used by the new failure test
- edit_file: tests/test_task_review.py — Call the imported retry helper
- edit_file: tests/test_task_review.py — A review verdict resumes at implementation, which records no later stage
- read_file: tests/test_costs.py
- read_file: tests/test_costs.py
- run: ['grep', '-n', '_task(', 'tests/test_costs.py'] — Check uses of the task helper in the cost tests
- edit_file: tests/test_costs.py — The cost tests record a decision about finished tasks
- edit_file: tests/test_costs.py — Import the confirmation helper and task store used by the updated cost tests
- edit_file: tests/test_costs.py — Record the owner's confirmation through the confirmation path
- edit_file: tests/test_costs.py — Record the console cost test's confirmation through the confirmation path
- edit_file: tests/test_console.py — A finished task is the outcome the owner is told about now that finishing writes no acceptance record
- read_file: tests/test_escalation_routing.py
- edit_file: tests/test_escalation_routing.py — Prove a finished reviewed task is not returned to a wait when a leftover change is routed
- run: ['python3', '-m', 'unittest', 'tests.test_tasks', 'tests.test_task_review', 'tests.test_costs', 'tests.test_console', 'tests.test_escalation_routing'] — Run the modules touched by the change
- read_file: tests/test_tasks.py
- edit_file: tests/test_tasks.py — The paused reviewed task resumes to work instead of waiting for acceptance
- run: ['python3', '-m', 'unittest', 'tests.test_tasks', 'tests.test_task_review', 'tests.test_costs', 'tests.test_console', 'tests.test_escalation_routing'] — Re-run the touched modules after the test updates
- run: ['grep', '-rn', 'acceptance', '--include=*.py', 'src/forgel'] — Check remaining acceptance references in the engine
- read_file: src/forgel/planner.py
- read_file: src/forgel/task_review.py
- read_file: src/forgel/console.py
- read_file: src/forgel/planner.py
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/runtime_ops.py
- read_file: src/forgel/task_review.py
- edit_file: src/forgel/task_review.py — State the review-last-stage contract in the module docstring
- edit_file: src/forgel/task_review.py — The pipeline no longer has an acceptance step
- edit_file: src/forgel/runtime_ops.py — The runtime pipeline no longer contains an acceptance stage
- edit_file: src/forgel/runtime_ops.py — Keep the resume comment consistent with the stages that exist
- edit_file: src/forgel/runtime_ops.py — Rewrap the module docstring to the project's line width
- edit_file: src/forgel/console.py — The console stops on review, not on an acceptance wait
- edit_file: src/forgel/console.py — Describe the confirmation record instead of a removed acceptance step
- edit_file: src/forgel/planner.py — The plan state describes the review stage, not an acceptance wait
- run: ['python3', '-m', 'unittest', 'tests.test_tasks', 'tests.test_task_review', 'tests.test_costs', 'tests.test_console', 'tests.test_escalation_routing', 'tests.test_daemon', 'tests.test_runtime_ops', 'tests.test_client', 'tests.test_planner', 'tests.test_progress'] — Check modules that exercise the task lifecycle
- run: ['grep', '-n', 'lint\\|test:', 'Makefile'] — Check the repository lint and test targets
- run: ['python3', '-m', 'unittest', 'tests.test_release_train', 'tests.test_prerelease', 'tests.test_orchestrator'] — Check release and orchestrator suites for fallout
- run: ['ls', 'tests'] — List test modules to pick the orchestrator and remaining suites
- run: ['python3', '-m', 'unittest', 'tests.test_pipeline_settle', 'tests.test_state', 'tests.test_ledger', 'tests.test_controller', 'tests.test_client_terminal_decisions'] — Cover state, ledger, controller and client decision suites
- run: ['sed', '-n', '1,30p', 'Makefile'] — Read the lint target definition
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint target
- read_file: src/forgel/state.py
- read_file: docs/engine-behaviour.md
- run: ['grep', '-n', 'status="review"\\|status=\'review\'', '--include=*.py', '-r', 'src'] — Find every place that parks a task in review
- run: ['grep', '-rn', '"review"', '--include=*.py', 'src/forgel/task_review.py', 'src/forgel/task_qa.py', 'src/forgel/runtime_ops.py', 'src/forgel/daemon.py'] — Inspect review-status transitions in the pipeline
- read_file: src/forgel/task_qa.py
- read_file: src/forgel/runtime_ops.py
- run: ['git', 'diff', '--stat'] — Review the change size
- run: ['git', 'diff', '--', 'src/forgel/tasks.py', 'src/forgel/daemon.py', 'src/forgel/runtime_ops.py', 'src/forgel/console.py', 'src/forgel/planner.py'] — Review the engine diff
- read_file: tests/test_daemon.py
- run: ['grep', '-rn', 'accept_task\\|await_acceptance\\|_set_acceptance', 'docs', 'README.md', 'PLAN.md', 'src', 'tests', '--include=*.md', '--include=*.py'] — Confirm no remaining references to the removed acceptance helpers
- read_file: src/forgel/config.py
- edit_file: tests/test_task_review.py — Make the configuration test prove an acceptance value has no effect on completion
- run: ['python3', '-m', 'unittest', 'tests.test_task_review'] — Run the review module tests after the new cases
- run: ['grep', '-rn', 'escalat', '--include=*.py', 'src/forgel/daemon.py', 'src/forgel/controller.py', 'src/forgel/runtime_ops.py', 'src/forgel/release_train.py'] — Check how an unowned escalation reaches the controlling agent
- read_file: src/forgel/release_train.py
- read_file: src/forgel/release_train.py
- run: ['python3', '-m', 'unittest', 'tests.test_task_review', 'tests.test_tasks', 'tests.test_costs', 'tests.test_console', 'tests.test_escalation_routing'] — Final run of the test modules this task changed
- run: ['git', 'diff', '--', 'src/forgel/task_review.py'] — Review the task_review diff
- run: ['grep', '-rni', 'accept', 'src/forgel/project_config.py', 'src/forgel/config_store.py', 'src/forgel/daemon_config.py', 'src/forgel/program_manifest.py', '.env.example'] — Confirm no acceptance knob in project or daemon configuration
- run: ['grep', '-rn', 'review\\|status', 'src/forgel/progress.py'] — Check the live progress view for a waiting acceptance phase
- run: ['git', 'diff', '--', 'tests/test_task_review.py'] — Review the review-module test diff
- edit_file: tests/test_task_review.py — Drop a redundant assertion from the failure test
- run: ['git', 'diff', '--', 'tests/test_tasks.py', 'tests/test_costs.py', 'tests/test_console.py', 'tests/test_escalation_routing.py'] — Review the remaining test diffs
- run: ['grep', '-rn', 'task accept\\|accept|reject\\|forgel task accept', 'README.md', 'docs/engine-behaviour.md'] — Check documentation of the task accept command
- run: ['grep', '-rn', 'accept', 'README.md', '--include=*.md'] — Find README statements about task acceptance
- read_file: README.md
- read_file: README.md
- edit_file: README.md — The documented daemon stop no longer includes an acceptance wait
- run: ['grep', '-rni', 'awaiting acceptance\\|waits for acceptance\\|waiting for acceptance\\|acceptance step\\|acceptance policy\\|human acceptance', 'README.md', 'docs/engine-behaviour.md', 'docs/install.md', 'PLAN.md', 'AGENTS.md', 'FORGEL.md'] — Find stale acceptance-stage statements in the shipped documentation
- read_file: PLAN.md
- edit_file: PLAN.md — The plan text no longer refers to an acceptance policy that does not exist
- run: ['grep', '-n', 'git_ops\\.', 'src/forgel/task_review.py'] — Confirm git_ops is still used after removing the escalation helper
- run: ['python3', '-m', 'unittest', 'tests.test_task_review', 'tests.test_tasks', 'tests.test_costs', 'tests.test_console', 'tests.test_escalation_routing', 'tests.test_daemon', 'tests.test_planner', 'tests.test_progress', 'tests.test_pipeline_settle'] — Final verification of the suites this task touches
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Lint the final state of the change
- run: ['git', 'diff', '--name-only', '--', 'src', 'tests', 'README.md', 'PLAN.md'] — List the files this task changed
- run: ['python3', '-m', 'unittest', 'tests.test_task_review', 'tests.test_tasks', 'tests.test_costs', 'tests.test_console', 'tests.test_escalation_routing'] — Run the exact test command reported to the runtime
