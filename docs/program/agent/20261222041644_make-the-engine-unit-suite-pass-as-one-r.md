# Agent Run: Make the engine unit suite pass as one run

- Task: `20261222041644_make-the-engine-unit-suite-pass-as-one-r`
- Status: `done`
- Repository: `main`
- Steps: 92
- Finished: 2026-12-22T14:03:51+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 92
- Estimated input tokens (all calls): 13393444
- Provider input/output tokens: 16861990 / 97190
- Provider cache hit/miss tokens: 16424192 / 437798
- Estimated prompt at the end: 173070 tokens
- State: not needed

## Specification (`docs/program/specs/20261222041644_make-the-engine-unit-suite-pass-as-one-r.md`)

# Task Spec: Make the engine unit suite pass as one run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the engine unit suite pass as one run |
| Project | — |
| Task | `20261222041644_make-the-engine-unit-suite-pass-as-one-r` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-22T12:43:26+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

After this release's changes are applied, the engine's complete unit test suite does not pass when it is run as a single whole-suite run. A failing unit gate makes the release untrustworthy, and a passing result obtained by weakening tests would hide real regressions.

**Outcome:** With this release's changes in place, the engine's complete unit test suite passes when run together in one whole-suite run, all existing unit test expectations remain intact, and no test is weakened, removed, skipped or deselected to produce that pass.

## Product Intent

Keep the engine's unit gate trustworthy for the work of this release: the full unit suite must be green as a whole, and that green result must demonstrate preserved behaviour rather than a reduced bar.

## User Experience

A maintainer running the engine's unit gate sees the complete suite pass in one run, with every existing test still enforcing its original expectation. A reviewer can confirm from the change that the pass came from fixing the causes of failure, not from relaxing tests.

## Roadmap

—

## Goals

- The engine's complete unit test suite passes as one whole run.
- The pass reflects preserved test coverage and expectations, with no test weakened or removed.
- The engine's unit gate is trustworthy again for this release.

## Non-Goals

- Adding, changing or removing end-to-end scenarios or the declared end-to-end verification surface.
- Weakening, skipping, deselecting, removing or relaxing any existing unit test to make the suite pass.
- Adding product features or changing behaviour unrelated to the failures of the unit suite.
- Changes outside the engine itself, including the interactive terminal client and any other part of the product.
- Introducing hard limits or repeat counters that interrupt the development loop.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-100: Every model-using agent gets native tool calling by analogy with the coding agent, and no hard limit or counter of repeated attempts may be introduced that interrupts the development loop. | Owner message, project user-decision log |
| — | D-085: No hard limits or retry counters that interrupt the development loop may be introduced. | Owner message, project user-decision log |

## Functional Requirements

- **FR-1**: With this release's changes in place, the engine's complete unit test suite passes when the whole suite is run together as a single run.
- **FR-2**: No existing unit test is removed, skipped, deselected, weakened, or has its expected outcome relaxed in order to obtain the whole-suite pass.
- **FR-3**: The whole-suite pass is produced by the engine's normal unit gate and covers every existing and release-added unit test in that one run rather than a partial or selected subset.

## User Stories

- As a maintainer of Forgel, I want the engine's complete unit test suite to pass in one whole-suite run so that the release gate can be trusted.
- As a reviewer, I want assurance that no existing unit test expectation was weakened to obtain the pass so that a green run reflects real behaviour.

## Acceptance Criteria

- **AC-1**: The engine's unit gate passes when the complete unit test suite is run together with this release's changes present.
- **AC-2**: Review of the change confirms that no existing unit test expectation was weakened, removed, skipped, deselected or relaxed to obtain the pass.
- **AC-3**: The passing result comes from one whole-suite unit run in which no unit test is excluded or deselected.

## Work Packages

### 1. Whole-suite unit gate passes as one run
- With this release's changes in place, the engine's complete unit test suite passes when the whole suite is run together as a single run.
- The whole-suite pass is produced by the engine's normal unit gate and covers every existing and release-added unit test in that one run rather than a partial or selected subset.
- The engine's unit gate passes when the complete unit test suite is run together with this release's changes present.
- The passing result comes from one whole-suite unit run in which no unit test is excluded or deselected.

### 2. Existing test expectations stay intact
- No existing unit test is removed, skipped, deselected, weakened, or has its expected outcome relaxed in order to obtain the whole-suite pass.
- Review of the change confirms that no existing unit test expectation was weakened, removed, skipped, deselected or relaxed to obtain the pass.

## End-to-end Scope

—

## Scope Boundaries

- Restore a clean, whole-suite unit test result for the engine with this release's changes present.
- Resolve the causes of whole-suite failures in product behaviour or in shared test setup while preserving existing test expectations.
- Confirm the complete unit suite through the engine's normal unit gate and preserve all existing test coverage.
- Adding, changing or removing end-to-end scenarios or the declared end-to-end verification surface.
- Weakening, skipping, deselecting, removing or relaxing any existing unit test to make the suite pass.
- Adding product features or changing behaviour unrelated to the failures of the unit suite.
- Changes outside the engine itself, including the interactive terminal client and any other part of the product.
- Introducing hard limits or repeat counters that interrupt the development loop.

## Risks

- A superficial fix could deselect, skip or weaken tests and still report a pass; review must reject that.
- Order-dependent or shared-state failures may pass on one run and fail on another; the interaction itself must be fixed rather than the observed order.
- Adjusting product behaviour to satisfy outdated unit expectations may conflict with the behaviour this release intends to deliver.
- Fixing the unit suite may touch shared runtime behaviour that other verification levels also exercise, even though this task declares no change to the end-to-end surface.
- Suite outcomes that depend on local conditions such as time, locale or machine state can produce a misleading pass unless that dependence is removed.

## Open Questions

- None.

## Assumptions

- The complete unit test suite means every unit test of the engine, including tests added by the current release, run together under the engine's standard unit gate.
- The unit suite runs without requiring external services or network access.
- The whole-suite failures originate in this release's changes or in shared test setup and state interactions that can be corrected inside the engine.
- Not weakened means no removal, skip, deselection, reduced assertion, loosened expected value, or substitution of an existing expectation with a weaker one.

## Related Documents

- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — 2026-12-22 — Initial specification for making the engine unit suite pass as one whole run.
- 1.0.1 — 2026-12-22 — Removed implementation detail from non-goals and constraints, and grouped requirements and acceptance into work packages.
- 1.0.2 — 2026-12-22 — Added titles to the work packages.


## Summary

The engine unit suite now passes as one whole-suite run, including the watchdog re-ask tests that failed the QA run.

This session fixed the remaining watchdog defect reported by QA:
- Check cadence: `watch_process` and `guard_call` scheduled the next judge check only after the verdict, so one cycle cost evidence time plus the configured interval and only 4 judge calls fit in the 1.0s re-ask scenario. The next check is now scheduled from the start of the current check cycle (`check_started + interval`), so the judge is asked on the configured cadence with freshly collected evidence on both the command and model paths.
- Finished commands are no longer judged: before asking the judge the watcher checks whether the command has already ended and returns its own exit code instead. This also keeps the exact-count answer-sequence test deterministic now that checks run at the configured cadence.
- Stack sampling runaway: on macOS `sample <pid> 1` takes ~1.5s, and `_bounded_stack` abandoned it after the remaining evidence budget while the sampler kept running and briefly paused the watched process (causing zero output growth under load). `stack_sample` now accepts a budget and its subprocess is terminated when the budget expires, so evidence collection cannot stall or skew the watched command.

The earlier-attempt work was kept intact: project e2e script registration in the test wrapper and the matching declared named-scenario count assertion, narrowing of the premature-release-failure rule in the task lifecycle, and the watchdog rule that an already-ended command is never stopped.

Verification: the declared test command `python3 -m unittest tests.test_tasks tests.test_watchdog tests.test_project_test_environment tests.test_planner tests.test_daemon_api_e2e` exited 0 (181 tests, OK, none skipped); the real whole-suite command `python3 -m unittest discover -s tests` exited 0. No existing unit test was removed, skipped, deselected, weakened or relaxed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `scratch_debug_watchdog.py`
- `src/forgel/tasks.py`
- `src/forgel/test_wrapper.py`
- `src/forgel/watchdog.py`
- `tests/test_project_test_environment.py`
- `tests/test_tasks.py`
- `tests/test_watchdog.py`

## Commands

- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-c", "import unittest, io, sys, contextlib\nloader = unittest.TestLoader()\nsuite = loader.discover('tests')\nstream = io.StringIO()\nrunner = unittest.TextTestRunner(stream=stream, verbosity=1)\nwith contextlib.redirect_stdout(io.StringIO()):\n    result = runner.run(suite)\nprint('RAN', result.testsRun, 'failures', len(result.failures), 'errors', len(result.errors), 'skipped', len(result.skipped))\nfor t, tb in result.failures + result.errors:\n    print('=====', t)\n    print(tb[-1500:])\nsys.exit(0 if result.wasSuccessful() else 1)"]` → exit 1
- `["ls", "-t", "docs/program/specs"]` → exit 0
- `["ls", "-t", "docs/program/releases"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["grep", "-n", "tasks.py\\|premature\\|pending\\|test_planner", "docs/program/agent/20261222041644_keep-every-planned-task-of-a-release-run.md"]` → exit 0
- `["grep", "-rn", "20261222041644", "docs/program/tasks/"]` → exit 0
- `["grep", "-n", "premature\\|kept_pending\\|later_release\\|single_task", "tests/test_tasks.py"]` → exit 0
- `["grep", "-n", "^PLAN\\|\"title\"\\|order", "tests/test_planner.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest", "-v"]` → exit 1
- `["env"]` → exit 0
- `["python3", "scratch_debug_watchdog.py"]` → exit 0
- `["grep", "-n", "NO_VERDICT\\|setUp\\|patch\\|_LOCK_RENEW\\|unittest.main\\|os.environ", "tests/test_watchdog.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls"]` → exit 0
- `["grep", "-n", "FORGEL_SCENARIO_START\\|FORGEL_SCENARIO_FINISH\\|SCENARIO_ORDER", "tests/e2e/run_planner_gates_native_e2e.py"]` → exit 1
- `["grep", "-rn", "run_planner_gates_native_e2e\\|PROJECT_E2E_SCRIPTS", "tests/test_project_test_environment.py"]` → exit 0
- `["grep", "-n", "SCENARIO\\|def scenario\\|def _report\\|print(\\|scenarios", "tests/e2e/run_planner_gates_native_e2e.py"]` → exit 0
- `["grep", "-n", "order", "src/forgel/tasks.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest", "tests.test_project_test_environment.DeclaredProjectEnvironmentTest", "tests.test_planner.PlannerTest.test_plan_status_follows_its_tasks", "tests.test_tasks", "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls"]` → exit 1
- `["grep", "-rn", "e2e_scenarios", "src/forgel", "tests"]` → exit 0
- `["grep", "-rln", "release_requirements_gate", "tests", "docs/program/specs"]` → exit 0
- `["grep", "-n", "Summary", "docs/program/agent/20261221160935_make-the-engine-unit-suite-pass-again.md"]` → exit 0
- `["grep", "-n", "-A", "12", "End-to-end Scope", "docs/program/specs/20261221232049_move-the-planner-gates-onto-native-tool-.md"]` → exit 0
- `["grep", "-rn", "e2e_scenarios\\|run_planner_gates", "docs/program/specs/20261221232049_move-the-planner-gates-onto-native-tool-.md"]` → exit 1
- `["grep", "-rln", "e2e_scenarios", "docs/program/agent"]` → exit 0
- `["grep", "-rn", "len(environment.e2e_scenarios)", "docs/program/agent"]` → exit 0
- `["grep", "-n", "e2e_scenarios\\|PROJECT_E2E_SCRIPTS\\|environment.yaml", "docs/program/agent/20261221232049_move-the-planner-gates-onto-native-tool-.md"]` → exit 0
- `["grep", "-n", "test_project_test_environment\\|e2e_scenarios", "docs/program/agent/20261220111927_verify-the-daemon-api-contract-and-test-.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_watchdog", "tests.test_project_test_environment.DeclaredProjectEnvironmentTest", "tests.test_planner.PlannerTest.test_plan_status_follows_its_tasks", "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest", "tests.test_watchdog.WatchedModelClientTest"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command"]` → exit 0
- `["python3", "-c", "import unittest, io, sys, contextlib\nloader = unittest.TestLoader()\nsuite = loader.discover('tests')\nstream = io.StringIO()\nrunner = unittest.TextTestRunner(stream=stream, verbosity=1)\nwith contextlib.redirect_stdout(io.StringIO()):\n    result = runner.run(suite)\nprint('RAN', result.testsRun, 'failures', len(result.failures), 'errors', len(result.errors), 'skipped', len(result.skipped))\nfor t, tb in result.failures + result.errors:\n    print('=====', t)\n    print(tb[-1500:])\nsys.exit(0 if result.wasSuccessful() else 1)"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["grep", "-rn", "last_failure\\|kept pending\\|later task of a plan", "docs/engine-behaviour.md", "docs/agent-context.md"]` → exit 1
- `["grep", "-A", "6", "^lint:", "Makefile"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_watchdog", "tests.test_project_test_environment", "tests.test_planner", "tests.test_daemon_api_e2e"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "-v"]` → exit 0
- `["python3", "-c", "import time, os, sys\nsys.path.insert(0, 'src')\nfrom forgel import watchdog\nos.environ['FORGEL_WATCHDOG_INTERVAL']='0.1'\nfor i in range(3):\n    t=time.monotonic(); s=watchdog.process_state(os.getpid()); print('process_state', round(time.monotonic()-t,3), sorted(s))\nt=time.monotonic(); print('stack', repr(watchdog.stack_sample(os.getpid())[:30]), round(time.monotonic()-t,3))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_watchdog", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_watchdog", "tests.test_project_test_environment", "tests.test_planner", "tests.test_daemon_api_e2e"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_tasks", "tests.test_watchdog", "tests.test_project_test_environment", "tests.test_planner", "tests.test_daemon_api_e2e"]` → exit 0

## Final Test Output

```
running tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_start"}
passed tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over (0.002s)
running tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task
FORGEL_TEST_EVENT {"duration": 0.002488, "status": "passed", "test": "tests.test_tasks.CarryOverTaskTest.test_create_task_keeps_the_carry_over", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013693, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_cancelled_task_does_not_hold_the_next_waiting_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time
passed tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010755, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_delayed_retry_is_not_picked_until_its_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded
passed tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014153, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_failure_from_its_own_checks_or_review_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review
passed tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012208, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_is_kept_pending_before_checks_and_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks
passed tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012529, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_later_release_task_stays_failed_before_its_earlier_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task
passed tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014771, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_pause_holds_only_its_own_task", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013011, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_is_not_runnable_and_is_reported", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage
passed tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage (0.021s)
running tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported
FORGEL_TEST_EVENT {"duration": 0.021385, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_resumes_explicitly_at_its_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020437, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_paused_task_stays_listed_while_other_work_is_reported", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting (0.012s)
running tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task
FORGEL_TEST_EVENT {"duration": 0.012273, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_of_a_green_review_never_leaves_it_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012744, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_retry_releases_a_legacy_blocked_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance
passed tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011866, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_error_resumes_at_review_not_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation
passed tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013531, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_review_verdict_resumes_at_implementation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result
passed tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011589, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_running_task_can_be_cancelled_and_keeps_its_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_start"}
running tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed
passed tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011548, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_single_task_release_failure_is_recorded_as_failed", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012153, "status": "passed", "test": "tests.test_tasks.TasksTest.test_a_status_is_one_current_state_and_a_pause_is_a_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source", "type": "test_start"}
running tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source
passed tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source (0.013s)
running tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done
FORGEL_TEST_EVENT {"duration": 0.013265, "status": "passed", "test": "tests.test_tasks.TasksTest.test_an_accepted_handover_does_not_lift_the_paused_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012145, "status": "passed", "test": "tests.test_tasks.TasksTest.test_an_accepted_task_left_in_review_settles_to_done", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_start"}
running tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count
passed tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010088, "status": "passed", "test": "tests.test_tasks.TasksTest.test_attempt_number_reads_the_rework_count", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_cancel_a_pending_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_cancel_a_pending_task (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011535, "status": "passed", "test": "tests.test_tasks.TasksTest.test_cancel_a_pending_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_start"}
running tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts
passed tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts (0.114s)
FORGEL_TEST_EVENT {"duration": 0.113587, "status": "passed", "test": "tests.test_tasks.TasksTest.test_commit_control_commits_only_the_given_artifacts", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_create_list_and_update
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_create_list_and_update (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013165, "status": "passed", "test": "tests.test_tasks.TasksTest.test_create_list_and_update", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_start"}
running tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task
passed tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task (0.012s)
running tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task
FORGEL_TEST_EVENT {"duration": 0.012086, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_a_recently_restarted_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task (0.012s)
running tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name
FORGEL_TEST_EVENT {"duration": 0.012041, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_prefers_the_running_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011502, "status": "passed", "test": "tests.test_tasks.TasksTest.test_current_task_uses_the_last_launch_not_the_file_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_start"}
running tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued
passed tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015831, "status": "passed", "test": "tests.test_tasks.TasksTest.test_interrupted_tasks_are_requeued", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_start"}
running tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff
passed tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012794, "status": "passed", "test": "tests.test_tasks.TasksTest.test_manual_retry_clears_the_backoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_start"}
running tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance
passed tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance (0.015s)
running tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order
FORGEL_TEST_EVENT {"duration": 0.0151, "status": "passed", "test": "tests.test_tasks.TasksTest.test_no_task_stage_waits_for_an_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order (0.012s)
running tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked
FORGEL_TEST_EVENT {"duration": 0.011691, "status": "passed", "test": "tests.test_tasks.TasksTest.test_pending_tasks_follow_the_plan_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011462, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_says_when_work_is_blocked", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_project_state_tracks_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_project_state_tracks_tasks (0.014s)
running tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description
FORGEL_TEST_EVENT {"duration": 0.014132, "status": "passed", "test": "tests.test_tasks.TasksTest.test_project_state_tracks_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description (0.012s)
running tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task
FORGEL_TEST_EVENT {"duration": 0.011607, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_by_id_title_and_description", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010947, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_empty_uses_the_current_task", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_start"}
running tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference
passed tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference (0.010s)
running tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time
FORGEL_TEST_EVENT {"duration": 0.010415, "status": "passed", "test": "tests.test_tasks.TasksTest.test_resolve_task_rejects_an_ambiguous_reference", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time (0.011s)
FORGEL_TEST_EVENT {"duration": 0.011483, "status": "passed", "test": "tests.test_tasks.TasksTest.test_restart_task_records_the_restart_time", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped (0.014s)
running tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause
FORGEL_TEST_EVENT {"duration": 0.014059, "status": "passed", "test": "tests.test_tasks.TasksTest.test_retry_resumes_at_the_stage_that_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause (0.014s)
running tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance
FORGEL_TEST_EVENT {"duration": 0.014117, "status": "passed", "test": "tests.test_tasks.TasksTest.test_rework_and_restart_lift_a_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance (0.009s)
running tests.test_tasks.TasksTest.test_tasks_run_in_creation_order
FORGEL_TEST_EVENT {"duration": 0.00914, "status": "passed", "test": "tests.test_tasks.TasksTest.test_task_requires_requirements_and_acceptance", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_tasks_run_in_creation_order (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010748, "status": "passed", "test": "tests.test_tasks.TasksTest.test_tasks_run_in_creation_order", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause (0.012s)
running tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed
FORGEL_TEST_EVENT {"duration": 0.012032, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_automatic_retry_schedule_never_lifts_a_pause", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed (0.012s)
running tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back
FORGEL_TEST_EVENT {"duration": 0.011504, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_first_release_task_failure_is_recorded_as_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back (0.013s)
FORGEL_TEST_EVENT {"duration": 0.01267, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_project_state_states_the_reason_work_is_held_back", "type": "test_finish"}
running tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_start"}
passed tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable (0.012s)
FORGEL_TEST_EVENT {"duration": 0.011942, "status": "passed", "test": "tests.test_tasks.TasksTest.test_the_states_a_task_passed_through_stay_readable", "type": "test_finish"}
running tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer (0.000s)
running tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict
FORGEL_TEST_EVENT {"duration": 0.000354, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_a_judge_call_that_fails_returns_no_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_start"}
passed tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000807, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_an_answer_without_a_verdict_is_not_a_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.8e-05, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict
passed tests.test_watchdog.DiagnoserTest.test_no_client_means_no_verdict (0.000s)
running tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval
passed tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000234, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_client_is_bounded_by_the_interval", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_start"}
running tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given
passed tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000196, "status": "passed", "test": "tests.test_watchdog.DiagnoserTest.test_the_judge_returns_the_last_verdict_it_was_given", "type": "test_finish"}
running tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_start"}
passed tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped (0.178s)
FORGEL_TEST_EVENT {"duration": 0.177565, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_a_tracked_call_whose_bytes_stop_moving_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_start"}
running tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress
passed tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress (0.192s)
FORGEL_TEST_EVENT {"duration": 0.192465, "status": "passed", "test": "tests.test_watchdog.GuardedCallProgressTest.test_the_judge_sees_the_calls_own_transfer_progress", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000716, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_a_socket_without_an_owner_is_not_credited_to_a_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.0001, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000314, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_start"}
running tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps
passed tests.test_watchdog.ProcessTreeTest.test_cpu_time_is_parsed_from_ps (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process
passed tests.test_watchdog.ProcessTreeTest.test_network_bytes_are_attributed_to_their_process (0.000s)
running tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples
passed tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000954, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_observer_reports_changes_between_samples", "type": "test_finish"}
running tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_start"}
passed tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000461, "status": "passed", "test": "tests.test_watchdog.ProcessTreeTest.test_the_tree_is_recursive_and_excludes_strangers", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding (0.257s)
FORGEL_TEST_EVENT {"duration": 0.257413, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_is_judged_while_its_first_sample_is_outstanding", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends
passed tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends (0.505s)
FORGEL_TEST_EVENT {"duration": 0.504508, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_judged_alive_keeps_running_until_it_ends", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped
passed tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped (0.829s)
FORGEL_TEST_EVENT {"duration": 0.828606, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_command_that_ended_before_the_stopping_check_is_not_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge (0.126s)
FORGEL_TEST_EVENT {"duration": 0.12605, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_fast_command_runs_without_the_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason
passed tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason (0.412s)
FORGEL_TEST_EVENT {"duration": 0.412451, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_hung_command_is_stopped_with_the_judges_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call (0.753s)
FORGEL_TEST_EVENT {"duration": 0.75278, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_cannot_answer_does_not_stop_the_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command
passed tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command (0.638s)
FORGEL_TEST_EVENT {"duration": 0.637991, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_judge_that_never_answers_stops_the_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked
passed tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked (0.214s)
FORGEL_TEST_EVENT {"duration": 0.213754, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_long_output_is_bounded_and_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls
passed tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls (0.778s)
FORGEL_TEST_EVENT {"duration": 0.778395, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_valid_verdict_clears_the_count_of_unanswered_calls", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log (0.721s)
FORGEL_TEST_EVENT {"duration": 0.721401, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_a_verdict_is_written_to_the_log", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted (0.702s)
FORGEL_TEST_EVENT {"duration": 0.702483, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_answers_without_a_verdict_are_asked_again_and_never_counted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle
passed tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle (0.681s)
FORGEL_TEST_EVENT {"duration": 0.680865, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_evidence_collection_fits_one_check_cycle", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable (0.483s)
FORGEL_TEST_EVENT {"duration": 0.482998, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_five_calls_without_an_answer_stop_the_command_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks
passed tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks (1.102s)
FORGEL_TEST_EVENT {"duration": 1.102032, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command
passed tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command (1.225s)
FORGEL_TEST_EVENT {"duration": 1.224553, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack (0.257s)
FORGEL_TEST_EVENT {"duration": 0.257171, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_busiest_process_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced
passed tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced (0.415s)
FORGEL_TEST_EVENT {"duration": 0.415423, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_judge_sees_the_output_the_command_produced", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge (0.728s)
FORGEL_TEST_EVENT {"duration": 0.727936, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_before_the_judge", "type": "test_finish"}
running tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_start"}
passed tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge (0.104s)
FORGEL_TEST_EVENT {"duration": 0.10368, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_lock_is_renewed_without_a_judge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_start"}
running tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded
passed tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded (0.413s)
FORGEL_TEST_EVENT {"duration": 0.413202, "status": "passed", "test": "tests.test_watchdog.WatchedCommandTest.test_the_watch_outlives_the_judgement_and_the_verdict_is_recorded", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns (0.416s)
FORGEL_TEST_EVENT {"duration": 0.416321, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_call_judged_alive_is_judged_again_and_returns", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped
passed tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped (0.416s)
FORGEL_TEST_EVENT {"duration": 0.416015, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_hung_model_call_is_stopped", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls
passed tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls (0.666s)
FORGEL_TEST_EVENT {"duration": 0.666337, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_valid_verdict_clears_the_count_of_unanswered_judge_calls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget
passed tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget (0.416s)
FORGEL_TEST_EVENT {"duration": 0.415995, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_a_verdict_renews_the_model_call_budget", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path (0.656s)
FORGEL_TEST_EVENT {"duration": 0.655622, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_answers_without_a_verdict_are_asked_again_on_the_model_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable
passed tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable (0.458s)
FORGEL_TEST_EVENT {"duration": 0.458085, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_five_calls_without_an_answer_stop_the_model_call_as_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path (0.647s)
FORGEL_TEST_EVENT {"duration": 0.646798, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_see_fresh_evidence_on_the_model_path", "type": "test_finish"}
running tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_start"}
passed tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call (1.000s)
FORGEL_TEST_EVENT {"duration": 0.999629, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_repeated_answers_without_a_verdict_never_stop_a_model_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call
passed tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204885, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_step_gate_is_asked_before_every_call", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_start"}
running tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client
passed tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100189, "status": "passed", "test": "tests.test_watchdog.WatchedModelClientTest.test_the_wrapper_delegates_the_inner_client", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_start"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000267, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_start_fails_the_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_start"}
running tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child
passed tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child (0.059s)
FORGEL_TEST_EVENT {"duration": 0.059442, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_a_broken_adapter_translation_fails_a_successful_child", "type": "test_finish"}
running tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000125, "status": "passed", "test": "tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter", "type": "test_finish"}
passed tests.test_project_test_environment.AdapterFidelityTest.test_each_project_environment_reports_through_its_own_adapter (0.000s)
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_start"}
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic (0.024s)
FORGEL_TEST_EVENT {"duration": 0.024232, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_an_installer_failure_reports_its_real_diagnostic", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_start"}
running tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network
passed tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005179, "status": "passed", "test": "tests.test_project_test_environment.DaemonSurfaceDeterminismTest.test_the_scenario_installs_runtime_dependencies_without_network", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_start"}
running tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter
passed tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002366, "status": "passed", "test": "tests.test_project_test_environment.DeclaredProjectEnvironmentTest.test_the_declared_runs_use_the_wrapper_and_their_own_adapter", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper (0.347s)
FORGEL_TEST_EVENT {"duration": 0.346801, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_failure_is_reported_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper (1.139s)
FORGEL_TEST_EVENT {"duration": 1.139176, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_declared_driver_reports_a_scenario_live_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation (0.000s)
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.000327, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_a_project_e2e_command_is_detected_for_its_own_translation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end (1.942s)
FORGEL_TEST_EVENT {"duration": 1.941782, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_e2e_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated (0.123s)
FORGEL_TEST_EVENT {"duration": 0.122733, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_nested_wrapper_events_in_scenario_output_are_not_translated", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none (1.649s)
FORGEL_TEST_EVENT {"duration": 1.648734, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_no_new_events_appear_while_a_scenario_produces_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events (0.919s)
FORGEL_TEST_EVENT {"duration": 0.918675, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_scenario_reports_become_live_structured_events", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002158, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_control_driver_reports_each_selected_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000339, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_release_session_driver_reports_its_scenarios_and_replay", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_start"}
running tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own
passed tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own (0.120s)
FORGEL_TEST_EVENT {"duration": 0.120354, "status": "passed", "test": "tests.test_project_test_environment.ProjectE2ETranslationTest.test_the_translation_starts_no_test_on_its_own", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail (0.182s)
FORGEL_TEST_EVENT {"duration": 0.182265, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_failing_test_reports_failed_and_keeps_its_detail", "type": "test_finish"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_start"}
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress (0.970s)
FORGEL_TEST_EVENT {"duration": 0.96957, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_running_test_shows_readable_and_structured_progress", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner (0.174s)
FORGEL_TEST_EVENT {"duration": 0.174355, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_a_unit_suite_env_prefix_reaches_the_runner", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary (0.975s)
FORGEL_TEST_EVENT {"duration": 0.975413, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_live_progress_lists_finished_tests_before_the_summary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_start"}
running tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result
passed tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result (0.180s)
FORGEL_TEST_EVENT {"duration": 0.17956, "status": "passed", "test": "tests.test_project_test_environment.UnitSuiteProgressTest.test_the_unit_suite_reports_ordered_pairs_that_match_its_result", "type": "test_finish"}
running tests.test_planner.PlanCoverageTest.test_the_plan_and_coverage_share_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlanCoverageTest.test_the_plan_and_coverage_share_the_release", "type": "test_start"}
passed tests.test_planner.PlanCoverageTest.test_the_plan_and_coverage_share_the_release (0.077s)
FORGEL_TEST_EVENT {"duration": 0.076696, "status": "passed", "test": "tests.test_planner.PlanCoverageTest.test_the_plan_and_coverage_share_the_release", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_dependency_respec_carries_the_controller_reason
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_dependency_respec_carries_the_controller_reason", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_dependency_respec_carries_the_controller_reason (0.062s)
FORGEL_TEST_EVENT {"duration": 0.061916, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_dependency_respec_carries_the_controller_reason", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_mobile_project_requires_e2e", "type": "test_start"}
running tests.test_planner.PlannerTest.test_a_mobile_project_requires_e2e
passed tests.test_planner.PlannerTest.test_a_mobile_project_requires_e2e (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053861, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_mobile_project_requires_e2e", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_one_release_sizing_plans_the_whole_request
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_one_release_sizing_plans_the_whole_request", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_one_release_sizing_plans_the_whole_request (0.049s)
FORGEL_TEST_EVENT {"duration": 0.049365, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_one_release_sizing_plans_the_whole_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_plan_that_adds_an_interacting_repository_requires_e2e", "type": "test_start"}
running tests.test_planner.PlannerTest.test_a_plan_that_adds_an_interacting_repository_requires_e2e
passed tests.test_planner.PlannerTest.test_a_plan_that_adds_an_interacting_repository_requires_e2e (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048559, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_plan_that_adds_an_interacting_repository_requires_e2e", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049726, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_recorded_sizing_is_not_decided_again", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap (0.097s)
FORGEL_TEST_EVENT {"duration": 0.096921, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_replanned_release_reads_the_changed_roadmap", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_spec_failure_is_recorded_as_a_blocked_task
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_spec_failure_is_recorded_as_a_blocked_task", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_spec_failure_is_recorded_as_a_blocked_task (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042232, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_spec_failure_is_recorded_as_a_blocked_task", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_split_dry_run_specs_cover_the_first_release_only
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_split_dry_run_specs_cover_the_first_release_only", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_split_dry_run_specs_cover_the_first_release_only (0.037s)
FORGEL_TEST_EVENT {"duration": 0.037386, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_split_dry_run_specs_cover_the_first_release_only", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_split_plan_revision_stays_on_the_first_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_split_plan_revision_stays_on_the_first_release", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_split_plan_revision_stays_on_the_first_release (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050972, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_split_plan_revision_stays_on_the_first_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_split_plan_states_the_release_it_covers", "type": "test_start"}
running tests.test_planner.PlannerTest.test_a_split_plan_states_the_release_it_covers
passed tests.test_planner.PlannerTest.test_a_split_plan_states_the_release_it_covers (0.049s)
FORGEL_TEST_EVENT {"duration": 0.04917, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_split_plan_states_the_release_it_covers", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_split_request_plans_only_its_first_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_split_request_plans_only_its_first_release", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_split_request_plans_only_its_first_release (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041973, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_split_request_plans_only_its_first_release", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_split_respec_stays_on_the_first_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_split_respec_stays_on_the_first_release", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_split_respec_stays_on_the_first_release (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051325, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_split_respec_stays_on_the_first_release", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_a_stopped_task_does_not_hold_the_rest_of_its_milestone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_a_stopped_task_does_not_hold_the_rest_of_its_milestone", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_a_stopped_task_does_not_hold_the_rest_of_its_milestone (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020356, "status": "passed", "test": "tests.test_planner.PlannerTest.test_a_stopped_task_does_not_hold_the_rest_of_its_milestone", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_an_existing_interacting_project_requires_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_an_existing_interacting_project_requires_e2e", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_an_existing_interacting_project_requires_e2e (0.137s)
FORGEL_TEST_EVENT {"duration": 0.137123, "status": "passed", "test": "tests.test_planner.PlannerTest.test_an_existing_interacting_project_requires_e2e", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_an_invalid_plan_is_corrected_by_the_model
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_an_invalid_plan_is_corrected_by_the_model", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_an_invalid_plan_is_corrected_by_the_model (0.043s)
FORGEL_TEST_EVENT {"duration": 0.042955, "status": "passed", "test": "tests.test_planner.PlannerTest.test_an_invalid_plan_is_corrected_by_the_model", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_an_unavailable_dependency_stops_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_an_unavailable_dependency_stops_the_plan", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_an_unavailable_dependency_stops_the_plan (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053589, "status": "passed", "test": "tests.test_planner.PlannerTest.test_an_unavailable_dependency_stops_the_plan", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_an_unsplit_request_is_planned_as_a_whole
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_an_unsplit_request_is_planned_as_a_whole", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_an_unsplit_request_is_planned_as_a_whole (0.046s)
FORGEL_TEST_EVENT {"duration": 0.045881, "status": "passed", "test": "tests.test_planner.PlannerTest.test_an_unsplit_request_is_planned_as_a_whole", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_dry_run_creates_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_dry_run_creates_nothing", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_dry_run_creates_nothing (0.039s)
FORGEL_TEST_EVENT {"duration": 0.03926, "status": "passed", "test": "tests.test_planner.PlannerTest.test_dry_run_creates_nothing", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds (0.047s)
FORGEL_TEST_EVENT {"duration": 0.046751, "status": "passed", "test": "tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_peak_hours_defer_planning
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_peak_hours_defer_planning", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_peak_hours_defer_planning (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010709, "status": "passed", "test": "tests.test_planner.PlannerTest.test_peak_hours_defer_planning", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_can_add_a_repository_before_tasks", "type": "test_start"}
running tests.test_planner.PlannerTest.test_plan_can_add_a_repository_before_tasks
passed tests.test_planner.PlannerTest.test_plan_can_add_a_repository_before_tasks (0.042s)
FORGEL_TEST_EVENT {"duration": 0.041961, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_can_add_a_repository_before_tasks", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_plan_creates_ordered_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_creates_ordered_tasks", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_plan_creates_ordered_tasks (0.046s)
FORGEL_TEST_EVENT {"duration": 0.045686, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_creates_ordered_tasks", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_plan_research_cannot_escape_the_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_research_cannot_escape_the_repository", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_plan_research_cannot_escape_the_repository (0.563s)
FORGEL_TEST_EVENT {"duration": 0.563097, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_research_cannot_escape_the_repository", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_plan_status_follows_its_tasks
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_status_follows_its_tasks", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_plan_status_follows_its_tasks (0.051s)
FORGEL_TEST_EVENT {"duration": 0.050976, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_status_follows_its_tasks", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_works_for_an_adopted_linked_project", "type": "test_start"}
running tests.test_planner.PlannerTest.test_plan_works_for_an_adopted_linked_project
passed tests.test_planner.PlannerTest.test_plan_works_for_an_adopted_linked_project (0.768s)
FORGEL_TEST_EVENT {"duration": 0.76774, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_works_for_an_adopted_linked_project", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_plan_writes_formal_specs
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_plan_writes_formal_specs", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_plan_writes_formal_specs (0.048s)
FORGEL_TEST_EVENT {"duration": 0.047923, "status": "passed", "test": "tests.test_planner.PlannerTest.test_plan_writes_formal_specs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_planner_handles_a_batch_of_actions", "type": "test_start"}
running tests.test_planner.PlannerTest.test_planner_handles_a_batch_of_actions
passed tests.test_planner.PlannerTest.test_planner_handles_a_batch_of_actions (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042119, "status": "passed", "test": "tests.test_planner.PlannerTest.test_planner_handles_a_batch_of_actions", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_planner_records_external_dependencies
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_planner_records_external_dependencies", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_planner_records_external_dependencies (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052732, "status": "passed", "test": "tests.test_planner.PlannerTest.test_planner_records_external_dependencies", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_planner_retries_after_tool_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_planner_retries_after_tool_markup", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_planner_retries_after_tool_markup (0.041s)
FORGEL_TEST_EVENT {"duration": 0.040504, "status": "passed", "test": "tests.test_planner.PlannerTest.test_planner_retries_after_tool_markup", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052063, "status": "passed", "test": "tests.test_planner.PlannerTest.test_planning_keeps_the_recorded_later_releases_out_of_the_plan", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_planning_the_same_recorded_release_twice_keeps_one_scope
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_planning_the_same_recorded_release_twice_keeps_one_scope", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_planning_the_same_recorded_release_twice_keeps_one_scope (0.106s)
FORGEL_TEST_EVENT {"duration": 0.106222, "status": "passed", "test": "tests.test_planner.PlannerTest.test_planning_the_same_recorded_release_twice_keeps_one_scope", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_release_review_blocks_after_one_correction
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_blocks_after_one_correction", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_release_review_blocks_after_one_correction (0.060s)
FORGEL_TEST_EVENT {"duration": 0.059898, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_blocks_after_one_correction", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_can_page_a_specification", "type": "test_start"}
running tests.test_planner.PlannerTest.test_release_review_can_page_a_specification
passed tests.test_planner.PlannerTest.test_release_review_can_page_a_specification (0.015s)
running tests.test_planner.PlannerTest.test_release_review_can_revise_the_plan
FORGEL_TEST_EVENT {"duration": 0.014591, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_can_page_a_specification", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_can_revise_the_plan", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_release_review_can_revise_the_plan (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058256, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_can_revise_the_plan", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_release_review_keeps_every_context_page_it_reads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_keeps_every_context_page_it_reads", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_release_review_keeps_every_context_page_it_reads (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016103, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_keeps_every_context_page_it_reads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_respecs_only_the_defective_task", "type": "test_start"}
running tests.test_planner.PlannerTest.test_release_review_respecs_only_the_defective_task
passed tests.test_planner.PlannerTest.test_release_review_respecs_only_the_defective_task (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055913, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_respecs_only_the_defective_task", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_release_review_sees_every_spec_field
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_release_review_sees_every_spec_field", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_release_review_sees_every_spec_field (0.014s)
FORGEL_TEST_EVENT {"duration": 0.014275, "status": "passed", "test": "tests.test_planner.PlannerTest.test_release_review_sees_every_spec_field", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_sizing_happens_before_the_planner_and_is_recorded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_sizing_happens_before_the_planner_and_is_recorded", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_sizing_happens_before_the_planner_and_is_recorded (0.051s)
FORGEL_TEST_EVENT {"duration": 0.051284, "status": "passed", "test": "tests.test_planner.PlannerTest.test_sizing_happens_before_the_planner_and_is_recorded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_spec_writer_handles_a_batch_of_actions", "type": "test_start"}
running tests.test_planner.PlannerTest.test_spec_writer_handles_a_batch_of_actions
passed tests.test_planner.PlannerTest.test_spec_writer_handles_a_batch_of_actions (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016791, "status": "passed", "test": "tests.test_planner.PlannerTest.test_spec_writer_handles_a_batch_of_actions", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_spec_writer_recovers_from_tool_call_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_spec_writer_recovers_from_tool_call_markup", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_spec_writer_recovers_from_tool_call_markup (0.040s)
FORGEL_TEST_EVENT {"duration": 0.039886, "status": "passed", "test": "tests.test_planner.PlannerTest.test_spec_writer_recovers_from_tool_call_markup", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_the_coverage_matrix_is_written_for_the_release
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_coverage_matrix_is_written_for_the_release", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_the_coverage_matrix_is_written_for_the_release (0.010s)
FORGEL_TEST_EVENT {"duration": 0.010338, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_coverage_matrix_is_written_for_the_release", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_the_first_change_is_planned_without_a_unit_test_step
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_first_change_is_planned_without_a_unit_test_step", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_the_first_change_is_planned_without_a_unit_test_step (0.083s)
FORGEL_TEST_EVENT {"duration": 0.082653, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_first_change_is_planned_without_a_unit_test_step", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_the_owner_hears_the_sizing_before_any_plan_exists
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_owner_hears_the_sizing_before_any_plan_exists", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_the_owner_hears_the_sizing_before_any_plan_exists (0.052s)
FORGEL_TEST_EVENT {"duration": 0.05187, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_owner_hears_the_sizing_before_any_plan_exists", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_the_plan_carries_product_intent_and_experience
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_plan_carries_product_intent_and_experience", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_the_plan_carries_product_intent_and_experience (0.048s)
FORGEL_TEST_EVENT {"duration": 0.048294, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_plan_carries_product_intent_and_experience", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_the_planner_prompt_requires_real_e2e
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_planner_prompt_requires_real_e2e", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.009538, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_planner_prompt_requires_real_e2e", "type": "test_finish"}
passed tests.test_planner.PlannerTest.test_the_planner_prompt_requires_real_e2e (0.010s)
running tests.test_planner.PlannerTest.test_the_project_flag_skips_e2e_planning
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_project_flag_skips_e2e_planning", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_the_project_flag_skips_e2e_planning (0.050s)
FORGEL_TEST_EVENT {"duration": 0.05009, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_project_flag_skips_e2e_planning", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_the_release_gate_rejects_an_ambiguity_closed_by_assumption
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_release_gate_rejects_an_ambiguity_closed_by_assumption", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_the_release_gate_rejects_an_ambiguity_closed_by_assumption (0.015s)
FORGEL_TEST_EVENT {"duration": 0.014671, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_release_gate_rejects_an_ambiguity_closed_by_assumption", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_the_release_gate_sees_every_recorded_question_and_answer
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_the_release_gate_sees_every_recorded_question_and_answer", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_the_release_gate_sees_every_recorded_question_and_answer (0.019s)
running tests.test_planner.PlannerTest.test_too_many_tasks_are_rejected
FORGEL_TEST_EVENT {"duration": 0.019378, "status": "passed", "test": "tests.test_planner.PlannerTest.test_the_release_gate_sees_every_recorded_question_and_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_too_many_tasks_are_rejected", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_too_many_tasks_are_rejected (0.030s)
FORGEL_TEST_EVENT {"duration": 0.030186, "status": "passed", "test": "tests.test_planner.PlannerTest.test_too_many_tasks_are_rejected", "type": "test_finish"}
running tests.test_planner.PlannerTest.test_unknown_repository_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.PlannerTest.test_unknown_repository_is_rejected", "type": "test_start"}
passed tests.test_planner.PlannerTest.test_unknown_repository_is_rejected (0.030s)
FORGEL_TEST_EVENT {"duration": 0.029619, "status": "passed", "test": "tests.test_planner.PlannerTest.test_unknown_repository_is_rejected", "type": "test_finish"}
running tests.test_planner.ReviewMarkupTest.test_the_review_recovers_from_tool_call_markup
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_planner.ReviewMarkupTest.test_the_review_recovers_from_tool_call_markup", "type": "test_start"}
passed tests.test_planner.ReviewMarkupTest.test_the_review_recovers_from_tool_call_markup (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016141, "status": "passed", "test": "tests.test_planner.ReviewMarkupTest.test_the_review_recovers_from_tool_call_markup", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000621, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.004s)
FORGEL_TEST_EVENT {"duration": 0.00355, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001819, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001589, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001122, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001221, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001189, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001582, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00101, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000966, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000965, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001188, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001749, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000986, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00118, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000947, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000995, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001092, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001852, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000933, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001051, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001054, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}

----------------------------------------------------------------------
Ran 181 tests in 29.818s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 181, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: src/forgel/watchdog.py
- read_file: tests/test_watchdog.py
- read_file: tests/test_watchdog.py
- search_files: def test_ @ tests/test_watchdog.py
- search_files: ended|finished|stopping check|re-ask|fresh|output_growth @ tests/test_watchdog.py
- read_file: tests/test_watchdog.py
- read_file: tests/test_watchdog.py
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks', '-v'] — Reproduce the reported failure deterministically before changing the watchdog cadence.
- read_file: tests/test_watchdog.py
- run: ['python3', '-c', "import time, os, sys\nsys.path.insert(0, 'src')\nfrom forgel import watchdog\nos.environ['FORGEL_WATCHDOG_INTERVAL']='0.1'\nfor i in range(3):\n    t=time.monotonic(); s=watchdog.process_state(os.getpid()); print('process_state', round(time.monotonic()-t,3), sorted(s))\nt=time.monotonic(); print('stack', repr(watchdog.stack_sample(os.getpid())[:30]), round(time.monotonic()-t,3))"] — Measure evidence collection time to confirm the cadence budget consumption cause.
- search_files: stack_sample|_bounded_stack|_bounded\( @ .
- read_file: tests/test_watchdog.py
- edit_file: src/forgel/watchdog.py
- edit_file: src/forgel/watchdog.py
- edit_file: src/forgel/watchdog.py
- edit_file: src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- read_file: src/forgel/watchdog.py
- edit_file: src/forgel/watchdog.py
- edit_file: src/forgel/watchdog.py
- edit_file: src/forgel/watchdog.py
- search_files: monotonic\(\) \+ interval|check_started \+ interval @ src/forgel/watchdog.py
- run: ['python3', '-m', 'unittest', 'tests.test_watchdog', '-v'] — Run the watchdog module tests after fixing cadence and stack sampling.
- run: ['bash', '-lc', "for i in 1 2 3 4 5; do python3 -m unittest tests.test_watchdog.WatchedCommandTest.test_fresh_evidence_prevents_a_false_hung_verdict_after_re_asks tests.test_watchdog.WatchedCommandTest.test_repeated_answers_without_a_verdict_never_stop_a_running_command 2>&1 | grep -E '^(OK|FAILED|Ran|FAIL:|ERROR:)'; done"] — Check the two timing-sensitive watchdog tests are stable across repeated runs.
- run: ['python3', '-c', 'import os, sys, tempfile, time, pathlib, mock\nsys.path.insert(0, \'src\')\nfrom forgel import watchdog\nfrom forgel.watchdog import CallContext, Verdict\ncwd = pathlib.Path(tempfile.mkdtemp())\nseen = []\ntimes = []\nclass J:\n    def __init__(self): self.calls = 0\n    def __call__(self, context, evidence):\n        self.calls += 1\n        times.append(round(time.monotonic(), 3))\n        seen.append(dict(evidence))\n        if self.calls <= 4: return watchdog.UnusableVerdict(\'x\')\n        g = int(evidence.get(\'output_growth_bytes\') or 0)\n        return Verdict(hung=g <= 0, reason=\'g=%s\' % g)\ncode = \'import sys, time\\nd = time.monotonic() + 1.0\\nwhile time.monotonic() < d:\\n    sys.stdout.write("tick\\\\n")\\n    sys.stdout.flush()\\n    time.sleep(0.02)\\nprint("done")\\n\'\nenv = dict(os.environ); env.update({\'FORGEL_WATCHDOG_AFTER\':\'0.2\',\'FORGEL_WATCHDOG_INTERVAL\':\'0.1\'})\nwith mock.patch.dict(os.environ, {\'FORGEL_WATCHDOG_AFTER\':\'0.2\',\'FORGEL_WATCHDOG_INTERVAL\':\'0.1\'}):\n    code_val, out = watchdog.run_command([sys.executable, \'-c\', code], cwd=cwd, env=env, context=CallContext(kind=\'command\', caller=\'t\', detail=\'x\', cwd=str(cwd)), diagnoser=J(), log=print)\nprint(\'exit\', code_val, \'calls\', len(seen))\nprint(\'growth\', [e.get(\'output_growth_bytes\') for e in seen])\nprint(\'elapsed\', [e.get(\'elapsed_seconds\') for e in seen])\nprint(\'gaps\', [round(b-a,3) for a,b in zip(times, times[1:])])'] — Confirm the judge is asked on the configured cadence with positive output growth every check.
- run: ['python3', '-m', 'unittest', 'tests.test_tasks', 'tests.test_watchdog', 'tests.test_project_test_environment', 'tests.test_planner', 'tests.test_daemon_api_e2e'] — Run the declared task test command that QA reported failing.
- list_files — Check whether a debug scratch file remains in the repository root.
- bash: python3 -m unittest discover -s tests 2>&1 | tail -30 — Run the engine's real whole-suite unit gate command and capture its exit status and summary.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the engine's real whole-suite unit gate as one run, as QA and the task acceptance require.
- search_files: FORGEL_TEST_EVENT|FORGEL_TEST_EVENTS @ src
- search_files: EVENT_PREFIX|emit|progress @ src/forgel/test_wrapper.py
- search_files: test_start|FORGEL_RUNNER_EVENT @ .
