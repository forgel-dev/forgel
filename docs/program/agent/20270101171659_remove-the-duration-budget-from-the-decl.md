# Agent Run: Remove the duration budget from the declared end-to-end runs, the gate rules and the documentation

- Task: `20270101171659_remove-the-duration-budget-from-the-decl`
- Status: `done`
- Repository: `main`
- Steps: 39
- Finished: 2027-01-01T17:30:29+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Reset timing remains measured and printed as an informational observation only; its value never decides a pass or failure.
- Numeric bounds that merely bound a long wait for a behaviour (for example a forwarded operation or a daemon start) are left unchanged; they are not run-duration budgets of a declared run.
- FORGEL.md was left unchanged per the repository instruction not to edit it on the agent's own initiative; the written end-to-end rules for people were updated in AGENTS.md, the gate description in tests/e2e/README.md, and the block description in docs/prompts.md.
- Spend, cost, token, context and complexity budgets are unrelated to run duration and were left untouched.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 39
- Estimated input tokens (all calls): 3628281
- Provider input/output tokens: 4249290 / 28361
- Provider cache hit/miss tokens: 4129024 / 120266
- Estimated prompt at the end: 128791 tokens
- State: not needed

## Specification (`docs/program/specs/20270101171659_remove-the-duration-budget-from-the-decl.md`)

# Task Spec: Remove the duration budget from the declared end-to-end runs, the gate rules and the documentation

## Document Information

| Field | Value |
|-------|-------|
| Feature | Remove the duration budget from the declared end-to-end runs, the gate rules and the documentation |
| Project | — |
| Task | `20270101171659_remove-the-duration-budget-from-the-decl` |
| Plan | `20270101144603_engine-owned-runtime-settings-and-config` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T17:17:01+00:00 |
| Source | Plan `20270101144603_engine-owned-runtime-settings-and-config` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Declared end-to-end runs and the release gate judge elapsed time: the real-terminal client end-to-end run carries a hard duration budget and a limit on the share of the run that its state reset may take, with a check that fails the run when either is exceeded; the other declared end-to-end runs carry a duration-based reset-share failure check; and the written gate description presents the run and its reset as bounded by a duration budget. A run therefore fails on how long it or its reset took instead of on real behaviour, while the owner has forbidden any duration or time budget anywhere: duration protection is already provided by the runtime's liveness supervision, and an added duration limit is redundant and harmful.

**Outcome:** No declared end-to-end run, no state reset and no release audit fails or holds work because a run or its reset exceeded a duration or share limit; the hard duration budget, the reset-share limit and the checks that failed runs on them are gone from every declared end-to-end run; the duration-budget wording is gone from the written gate description; the rule that no duration or time budget may be introduced anywhere is carried in the end-to-end rules block every role receives and in the written gate documentation, and the process's own automated checks of the delivered rules confirm that delivery; every declared scenario, every other check and the qualitative expectation that a state reset's cost stays proportionate to its goal remain intact.

## Product Intent

The product judges work on behaviour and real defects, never on elapsed time: work keeps moving while real defects are fixed instead of failing a run or a release for taking long, and every role that plans, specifies, implements, verifies, reviews or audits work knows that no duration or time budget may be introduced anywhere. Protection against a genuinely stuck run already exists, so a second duration limit adds nothing and only produces false failures.

## User Experience

A release whose real-terminal end-to-end run is long, or whose per-scenario state reset takes a noticeable part of the run, is not failed for taking long; the run reports its scenarios and their behavioural outcomes and the work carries on while real defects are worked off. Reading the written gate description, the owner sees no promise of a duration budget or of a reset-share limit, and instead sees the rule that no duration or time limit may be imposed, together with the qualitative expectation that a state reset stays proportionate to the goal it serves. The roles that plan, write requirements, implement, verify, review and audit receive the same rule, so they stop proposing or accepting duration limits in requirements, acceptance criteria, specifications, checks, gates or code.

## Roadmap

—

## Goals

- No declared end-to-end run fails, and no release audit holds work, because a run or its state reset exceeded a duration or share limit.
- The written gate description no longer names a duration budget or a reset-share limit, while the qualitative proportionality expectation remains.
- Every role that plans, writes requirements, implements, verifies, reviews, audits or controls work receives the rule that no duration or time budget may be introduced anywhere, confirmed by the process's own checks of the delivered rules.
- Every declared scenario, every delivered behaviour and every other check stays intact.

## Non-Goals

- Changing, redefining, removing or weakening any declared end-to-end scenario or any other check inside the declared runs
- Changing the runtime's liveness supervision or adding any other duration protection
- Introducing a new gate, rule or automated check beyond stating the prohibition
- Recording the owner's prohibition as its own product decision entry (delivered by a separate task; here it is carried as the owner's replan request)
- Changing the Forgel Code client or any delivered client behaviour
- Adding, requiring or accepting any automated check that reads a written documentation or rules text
- Changing spend, cost, token or complexity budgets, which are unrelated to run duration

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Every declared end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal it serves — qualitative, without a numeric threshold. | D-122 and D-142 (recorded user decision log) |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-023, D-123 and D-143 (recorded user decision log) |
| — | No hard limits or retry counters that interrupt the development loop may be introduced. | D-085, D-087, D-100, D-102 and D-104 (recorded user decision log) |
| — | The owner's current replan request forbids introducing any duration or time budget or limit anywhere — in requirements, acceptance criteria, specifications, tests, gates or code — and asks that the hard duration budget, the reset-share limit and the checks that failed the declared runs on them be deleted together with the duration-budget wording in the gate documentation, while every scenario and every delivered behaviour stays. Cited here as the owner's replan request; its own decision entry is delivered by a separate task. | Owner replan request, items 2 and 3 (recorded paraphrase of the current message) |
| — | Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | D-019, D-020, D-051 and D-071 (recorded user decision log) |

## Functional Requirements

- **FR-1**: The declared real-terminal client end-to-end run imposes no hard duration budget and no limit on the share of the run that its state reset may take, and no check inside it fails or reports a failure because the run or its state reset took too long or took too large a share of the run.
- **FR-2**: No other declared end-to-end run fails, or reports a failure of a scenario or of the run, because the time a state reset took exceeded a share of the scenario time or of the run time.
- **FR-3**: Every declared scenario and every other check of the declared end-to-end runs stays in place unchanged — including the outcome equality of a run repeated in another order, the per-scenario progress reporting and the check that no started process remains afterwards — and any timing of a reset is shown as information only, never as a pass or failure condition.
- **FR-4**: Nothing in the process requires an end-to-end run or a state reset to fit a duration budget: no rule of a gate and no rule of the release audit fails work, a run or a release because a duration or share limit was exceeded.
- **FR-5**: The end-to-end rules block delivered to every role that plans, writes requirements, implements, verifies, reviews, audits or controls the work states that no duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, checks, gates or code — because duration protection is already provided by the runtime's existing liveness supervision and any new duration limit is redundant and harmful.
- **FR-6**: That same rules block keeps the qualitative expectation that a state reset's cost stays proportionate to the goal it serves, expressed without a numeric threshold, and keeps every end-to-end rule it already carries unchanged.
- **FR-7**: The written end-to-end rules for people and the written gate description state the prohibition on duration and time budgets and no longer describe a duration budget, a reset-share limit, or a gate outcome that depends on how long a run or its state reset took.
- **FR-8**: The process's own checks of the delivered rules confirm that the prohibition is present in the block every role receives, that the proportionality expectation and all previously carried end-to-end rules are still present there, and that the block reaches every role unchanged.

## User Stories

- As an owner, I want a declared end-to-end run to fail only on real behaviour, so that a long run or a slow state reset never blocks the work while real defects are still being fixed.
- As a planner or requirements writer, I want the rules I receive to forbid duration and time budgets outright, so that I never write one into a requirement, an acceptance criterion or a check.
- As a reviewer or auditor, I want the delivered rules and the written gate description to carry the prohibition while keeping the qualitative proportionality expectation, so that I reject a duration budget instead of measuring one.
- As a reader of the written gate description, I want to see no promise of a duration budget or of a reset-share limit, so that I know the gate judges behaviour only.

## Acceptance Criteria

- **AC-1**: Review of the declared end-to-end runs confirms that the hard duration budget and the reset-share limit are gone from the real-terminal client run, that the duration-based reset-share failure check is gone from the other declared runs, and that no remaining check or reported outcome in them depends on how long a run or a state reset took.
- **AC-2**: The repository's unit suite stays green, and no automated check, gate rule or release-audit rule anywhere fails work, a declared run or a release for exceeding a duration budget or a reset share.
- **AC-3**: The declared end-to-end runs exercising the terminal client, the daemon interface and the release session still exercise their declared scenarios, report their behavioural outcomes, report no judgement or failure about duration or reset share, and keep every previously existing scenario and every other check with nothing deleted or weakened.
- **AC-4**: Reset timing, where it appears in a run's output at all, appears only as an observation whose value never decides a pass or a failure of a scenario, of a run or of the release.
- **AC-5**: Review of the process's own checks of the delivered end-to-end rules and of the block they cover shows the prohibition reaching every role, with the proportionality expectation and all previously carried end-to-end rules intact.
- **AC-6**: Review of the written end-to-end rules and of the written gate description shows the prohibition stated, shows no duration budget or reset-share limit described anywhere in them, and shows the qualitative proportionality expectation still present.
- **AC-7**: No automated check reads a written rules or documentation text; that wording is accepted by review of its text only.

## Work Packages

### 1. Duration and share judgements removed from the declared end-to-end runs
- The declared real-terminal client end-to-end run imposes no hard duration budget and no limit on the share of the run that its state reset may take, and no check inside it fails or reports a failure because the run or its state reset took too long or took too large a share of the run.
- No other declared end-to-end run fails, or reports a failure of a scenario or of the run, because the time a state reset took exceeded a share of the scenario time or of the run time.
- Every declared scenario and every other check of the declared end-to-end runs stays in place unchanged — including the outcome equality of a run repeated in another order, the per-scenario progress reporting and the check that no started process remains afterwards — and any timing of a reset is shown as information only, never as a pass or failure condition.
- Review of the declared end-to-end runs confirms that the hard duration budget and the reset-share limit are gone from the real-terminal client run, that the duration-based reset-share failure check is gone from the other declared runs, and that no remaining check or reported outcome in them depends on how long a run or a state reset took.
- The declared end-to-end runs exercising the terminal client, the daemon interface and the release session still exercise their declared scenarios, report their behavioural outcomes, report no judgement or failure about duration or reset share, and keep every previously existing scenario and every other check with nothing deleted or weakened.
- Reset timing, where it appears in a run's output at all, appears only as an observation whose value never decides a pass or a failure of a scenario, of a run or of the release.

### 2. No process rule fails work for a duration budget
- Nothing in the process requires an end-to-end run or a state reset to fit a duration budget: no rule of a gate and no rule of the release audit fails work, a run or a release because a duration or share limit was exceeded.
- The repository's unit suite stays green, and no automated check, gate rule or release-audit rule anywhere fails work, a declared run or a release for exceeding a duration budget or a reset share.

### 3. The prohibition delivered to every role and stated in the written gate rules
- The end-to-end rules block delivered to every role that plans, writes requirements, implements, verifies, reviews, audits or controls the work states that no duration or time budget or limit may ever be introduced anywhere — in requirements, acceptance criteria, specifications, checks, gates or code — because duration protection is already provided by the runtime's existing liveness supervision and any new duration limit is redundant and harmful.
- That same rules block keeps the qualitative expectation that a state reset's cost stays proportionate to the goal it serves, expressed without a numeric threshold, and keeps every end-to-end rule it already carries unchanged.
- The written end-to-end rules for people and the written gate description state the prohibition on duration and time budgets and no longer describe a duration budget, a reset-share limit, or a gate outcome that depends on how long a run or its state reset took.
- The process's own checks of the delivered rules confirm that the prohibition is present in the block every role receives, that the proportionality expectation and all previously carried end-to-end rules are still present there, and that the block reaches every role unchanged.
- Review of the process's own checks of the delivered end-to-end rules and of the block they cover shows the prohibition reaching every role, with the proportionality expectation and all previously carried end-to-end rules intact.
- Review of the written end-to-end rules and of the written gate description shows the prohibition stated, shows no duration budget or reset-share limit described anywhere in them, and shows the qualitative proportionality expectation still present.
- No automated check reads a written rules or documentation text; that wording is accepted by review of its text only.

## End-to-end Scope

—

## Scope Boundaries

- Removing the hard duration budget and the reset-share limit together with the check that failed the declared real-terminal client end-to-end run on them
- Removing the duration-based reset-share failure check from the other declared end-to-end runs
- Removing duration-budget wording from the written gate description
- Stating the prohibition on introducing any duration or time budget anywhere in the end-to-end rules block every role receives and in the written gate documentation, with the process's own automated checks confirming that delivery
- Preserving every declared scenario, every other check inside the declared runs, and the qualitative expectation that a state reset's cost stays proportionate to its goal
- Changing, redefining, removing or weakening any declared end-to-end scenario or any other check inside the declared runs
- Changing the runtime's liveness supervision or adding any other duration protection
- Introducing a new gate, rule or automated check beyond stating the prohibition
- Recording the owner's prohibition as its own product decision entry (delivered by a separate task; here it is carried as the owner's replan request)
- Changing the Forgel Code client or any delivered client behaviour
- Adding, requiring or accepting any automated check that reads a written documentation or rules text
- Changing spend, cost, token or complexity budgets, which are unrelated to run duration

## Risks

- The real-terminal client run may still fail on real behavioural defects owned by sibling tasks of the same release; after this change such a failure is a real finding instead of a duration judgement, yet this task's own verification run can turn red because of work outside its scope.
- A separate task records the owner's prohibition as its own product decision and delivers a decision block to the same roles; both changes touch the same delivered rules, so their wording must stay consistent and neither may narrow the other.
- Dropping the duration judgement could take neighbouring checks with it — repeated-order outcome, per-scenario progress reporting and leftover-process cleanup; each of them must be reviewed as still present.
- The proportionality expectation could be restated with a number, turning a qualitative expectation back into a duration budget.
- A later change could reintroduce a duration-based failure elsewhere in the process; the prohibition in the delivered rules, confirmed by the process's own checks of those rules, is what guards against it.
- Existing checks that referred to the removed limit must be brought into line without deleting unrelated assertions.

## Open Questions

- None.

## Assumptions

- Timing a state reset may stay measured and reported inside the declared runs as an informational observation; only its use as a pass or failure condition is removed, because the owner forbade duration budgets rather than timing observations.
- Duration protection remains solely with the runtime's existing liveness supervision, which this change does not touch.
- The written gate description meant here is the written description of the declared end-to-end gates together with the project's written end-to-end rules for people; spend, cost, token and complexity budgets are unrelated and stay untouched.
- The removed judgements in the daemon-interface run and the release-session run are aggregate run-level judgements over the scenarios a run selected, so those two runs are declared as whole units rather than narrowed to named scenarios.
- Numeric limits that merely bound a long wait or an unrelated manual harness are not duration budgets of a declared run and are left alone.

## Related Documents

- docs/program/decisions.md
- FORGEL.md
- AGENTS.md
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification for the task that removes the duration budget and the reset-share check from the declared end-to-end runs, the gate rules and the documentation.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages, removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions, and stated the documentation rule as review-only.
- 1.2.0 — each work package carries its title, with every requirement and acceptance index appearing exactly once.


## Summary

Removed the duration budget and reset-share judgements from the declared end-to-end runs and from the written rules, and added the prohibition on duration or time budgets to the delivered end-to-end rules block.

Changes:
- `tests/e2e/run_client_terminal_e2e.py`: removed `GATE_BUDGET_SECONDS` and `RESET_SHARE_LIMIT`; replaced the failing duration/reset-share check with an informational observation line. All scenarios, per-scenario progress reporting, leftover-process cleanup and other checks stay intact.
- `tests/e2e/run_daemon_api_e2e.py` and `tests/e2e/run_release_session_e2e.py`: removed `RESET_SHARE_LIMIT` and the duration-based reset-share failure check, reporting reset timing as an informational observation only; order-replay signature equality and all other checks remain.
- `src/forgel/runtime_model.py`: added the binding rule forbidding any duration or time budget or limit anywhere (requirements, acceptance criteria, specifications, checks, gates or code), citing existing liveness supervision and calling new duration limits redundant and harmful, while keeping every existing end-to-end rule including the qualitative proportionality expectation.
- `AGENTS.md`, `tests/e2e/README.md`, `docs/prompts.md`: stated the prohibition in the written end-to-end rules and gate description, removed the duration-budget and reset-share wording, and kept the qualitative proportionality expectation.
- Tests: extended `tests/test_runtime_model.py` to check the prohibition and that every role receives every end-to-end rule unchanged; added behavioral tests in `tests/test_e2e.py` and `tests/test_daemon_api_e2e.py` proving a huge reset time produces only an observation and no failing check; added `tests/test_client_terminal_gate.py` check that the real-terminal driver defines no duration budget or reset-share limit.

Verification: the changed unit test modules (`tests.test_runtime_model`, `tests.test_e2e`, `tests.test_daemon_api_e2e`, `tests.test_client_terminal_gate`) passed (157 tests), and the newly added tests passed explicitly.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `AGENTS.md`
- `docs/prompts.md`
- `src/forgel/runtime_model.py`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/run_daemon_api_e2e.py`
- `tests/e2e/run_release_session_e2e.py`
- `tests/test_client_terminal_gate.py`
- `tests/test_daemon_api_e2e.py`
- `tests/test_e2e.py`
- `tests/test_runtime_model.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_runtime_model", "tests.test_e2e", "tests.test_daemon_api_e2e", "tests.test_client_terminal_gate"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_client_terminal_e2e.py", "tests/e2e/run_daemon_api_e2e.py", "tests/e2e/run_release_session_e2e.py", "src/forgel/runtime_model.py"]` → exit 2
- `["python3", "-m", "unittest", "tests.test_runtime_model.RuntimeModelTest.test_rules_forbid_duration_and_time_budgets", "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_each_e2e_rule_unchanged", "tests.test_e2e.ReleaseSessionDurationObservationTest", "tests.test_daemon_api_e2e.DurationObservationTest", "tests.test_client_terminal_gate.NoDurationBudgetTest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_runtime_model", "tests.test_e2e", "tests.test_daemon_api_e2e", "tests.test_client_terminal_gate"]` → exit 0

## Final Test Output

```
running tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000321, "status": "passed", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.2e-05, "status": "passed", "test": "tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue", "type": "test_start"}
passed tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_hand_a_replan (0.000s)
running tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work
passed tests.test_runtime_model.ReplanHandoffTest.test_the_project_agent_can_stop_or_change_running_work (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue
passed tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue (0.002s)
running tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff
FORGEL_TEST_EVENT {"duration": 0.002245, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_long_attempt_hands_over_and_can_continue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called
FORGEL_TEST_EVENT {"duration": 0.000707, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_sees_where_it_is_and_its_next_handoff", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000601, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_a_role_without_an_owned_stage_is_located_where_it_is_called", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor
passed tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points
FORGEL_TEST_EVENT {"duration": 0.000348, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_handoff_names_a_known_actor", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_each_e2e_rule_unchanged
FORGEL_TEST_EVENT {"duration": 0.000352, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_is_reachable_from_the_entry_points", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_each_e2e_rule_unchanged", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_each_e2e_rule_unchanged (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006181, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_each_e2e_rule_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007403, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_e2e_rules", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule
passed tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004827, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_the_step_level_owner_message_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule
passed tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule (0.002s)
running tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact
FORGEL_TEST_EVENT {"duration": 0.001907, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_keep_every_existing_e2e_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact (0.002s)
running tests.test_runtime_model.RuntimeModelTest.test_rules_forbid_duration_and_time_budgets
FORGEL_TEST_EVENT {"duration": 0.002007, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_named_roles_receive_both_obligations_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_forbid_duration_and_time_budgets", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_rules_forbid_duration_and_time_budgets (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies
FORGEL_TEST_EVENT {"duration": 0.000344, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_forbid_duration_and_time_budgets", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost
FORGEL_TEST_EVENT {"duration": 0.000344, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_deterministic_outcomes_and_both_remedies", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review
FORGEL_TEST_EVENT {"duration": 0.000336, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_rules_require_state_isolation_and_proportionate_cost", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000568, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_coding_agent_does_not_own_the_commit_or_the_review", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set
passed tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions
FORGEL_TEST_EVENT {"duration": 0.000563, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_completion_step_owns_only_the_change_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000651, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_controller_does_not_send_artifact_instructions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map
passed tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002106, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_e2e_flag_is_rendered_in_the_map", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision
passed tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision (0.002s)
running tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate
FORGEL_TEST_EVENT {"duration": 0.001519, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_gate_may_not_narrow_a_recorded_decision", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001182, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_covers_every_main_stage_and_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00281, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_lists_the_current_releases", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live
passed tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live (0.001s)
running tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch
FORGEL_TEST_EVENT {"duration": 0.000583, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_map_states_where_e2e_tests_live", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage
FORGEL_TEST_EVENT {"duration": 0.000331, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_owner_answers_one_clarification_batch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage (0.010s)
FORGEL_TEST_EVENT {"duration": 0.00959, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_process_model_states_review_as_the_last_stage", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request
passed tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request (0.002s)
running tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement
FORGEL_TEST_EVENT {"duration": 0.0021, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_project_agent_never_restates_a_work_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001232, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_compares_with_the_owner_statement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work", "type": "test_start"}
running tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work (0.000s)
running tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation
FORGEL_TEST_EVENT {"duration": 0.000409, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_audit_sends_every_finding_back_to_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation", "type": "test_start"}
passed tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000583, "status": "passed", "test": "tests.test_runtime_model.RuntimeModelTest.test_the_release_gate_verifies_against_the_conversation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_start"}
running tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present
passed tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present (0.002s)
running tests.test_e2e.EndToEndTest.test_pipeline_reaches_done
FORGEL_TEST_EVENT {"duration": 0.002119, "status": "passed", "test": "tests.test_e2e.DeclaredE2ETest.test_the_declared_e2e_commands_are_present", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_pipeline_reaches_done", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_pipeline_reaches_done (1.401s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
running tests.test_e2e.EndToEndTest.test_resume_is_idempotent
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.400992, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_pipeline_reaches_done", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_resume_is_idempotent", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_resume_is_idempotent (1.405s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
running tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 1.404765, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_resume_is_idempotent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change (2.918s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
running tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 2.917715, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_rollback_restores_the_external_change", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit", "type": "test_start"}
passed tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit (2.879s)
[intake] running
[intake] completed
[jurisdiction] running
[jurisdiction] completed
[recipe] running
[recipe] completed
[architecture] running
[architecture] completed
[repo_plan] running
[repo_plan] completed
[feature_plan] running
[feature_plan] completed
[spec] running
[spec] completed
[spec_review] running
[spec_review] completed
[dev] running
[dev] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
[review] running
[review] completed
[qa] running
[qa] completed
[acceptance] running
[acceptance] completed
[audit] running
[audit] completed
[approval] running
[approval] awaiting staging approval (pending)
[approval] running
[approval] completed
[done] running
[done] completed
FORGEL_TEST_EVENT {"duration": 2.87923, "status": "passed", "test": "tests.test_e2e.EndToEndTest.test_sync_starts_new_generation_after_external_edit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_a_repeated_handoff_fails_named_property", "type": "test_start"}
running tests.test_e2e.LongOutputScenarioJudgementTest.test_a_repeated_handoff_fails_named_property
passed tests.test_e2e.LongOutputScenarioJudgementTest.test_a_repeated_handoff_fails_named_property (0.241s)
running tests.test_e2e.LongOutputScenarioJudgementTest.test_handing_the_observation_whole_fails_named_property
FORGEL_TEST_EVENT {"duration": 0.240707, "status": "passed", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_a_repeated_handoff_fails_named_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_handing_the_observation_whole_fails_named_property", "type": "test_start"}
passed tests.test_e2e.LongOutputScenarioJudgementTest.test_handing_the_observation_whole_fails_named_property (0.079s)
FORGEL_TEST_EVENT {"duration": 0.079188, "status": "passed", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_handing_the_observation_whole_fails_named_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_oversized_handoff_state_fails_named_property", "type": "test_start"}
running tests.test_e2e.LongOutputScenarioJudgementTest.test_oversized_handoff_state_fails_named_property
passed tests.test_e2e.LongOutputScenarioJudgementTest.test_oversized_handoff_state_fails_named_property (0.080s)
FORGEL_TEST_EVENT {"duration": 0.079767, "status": "passed", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_oversized_handoff_state_fails_named_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_the_valid_recorded_run_passes_every_property", "type": "test_start"}
running tests.test_e2e.LongOutputScenarioJudgementTest.test_the_valid_recorded_run_passes_every_property
passed tests.test_e2e.LongOutputScenarioJudgementTest.test_the_valid_recorded_run_passes_every_property (0.043s)
FORGEL_TEST_EVENT {"duration": 0.04338, "status": "passed", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_the_valid_recorded_run_passes_every_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_withholding_the_end_of_the_output_fails_named_property", "type": "test_start"}
running tests.test_e2e.LongOutputScenarioJudgementTest.test_withholding_the_end_of_the_output_fails_named_property
passed tests.test_e2e.LongOutputScenarioJudgementTest.test_withholding_the_end_of_the_output_fails_named_property (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045225, "status": "passed", "test": "tests.test_e2e.LongOutputScenarioJudgementTest.test_withholding_the_end_of_the_output_fails_named_property", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order", "type": "test_start"}
running tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order
passed tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order (0.002s)
running tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract
FORGEL_TEST_EVENT {"duration": 0.001502, "status": "passed", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_driver_selects_the_two_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract", "type": "test_start"}
passed tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract (0.001s)
running tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps
FORGEL_TEST_EVENT {"duration": 0.001474, "status": "passed", "test": "tests.test_e2e.NativeGateScenarioTest.test_the_two_gate_scenarios_are_declared_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps", "type": "test_start"}
passed tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps (0.246s)
FORGEL_TEST_EVENT {"duration": 0.245653, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_fixture_declares_accepted_steps", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order", "type": "test_start"}
running tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order
passed tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order (0.002s)
running tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps
FORGEL_TEST_EVENT {"duration": 0.001622, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_control_scenarios_are_selected_in_any_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps", "type": "test_start"}
passed tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps (0.128s)
FORGEL_TEST_EVENT {"duration": 0.128085, "status": "passed", "test": "tests.test_e2e.ProofRunContractTest.test_the_self_hosting_fixture_declares_accepted_steps", "type": "test_finish"}
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed (0.002s)
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed
FORGEL_TEST_EVENT {"duration": 0.001579, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed (0.001s)
running tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step
FORGEL_TEST_EVENT {"duration": 0.000927, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_a_step_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000886, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_control_run_is_red_when_it_judged_no_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed", "type": "test_start"}
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed (0.001s)
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed
FORGEL_TEST_EVENT {"duration": 0.000596, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed (0.001s)
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed
FORGEL_TEST_EVENT {"duration": 0.000539, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_a_step_failed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed (0.001s)
running tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step
FORGEL_TEST_EVENT {"duration": 0.000533, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_crashed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step", "type": "test_start"}
passed tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000525, "status": "passed", "test": "tests.test_e2e.ProofRunReportTest.test_the_self_hosting_run_is_red_when_it_judged_no_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionDurationObservationTest.test_a_long_state_reset_adds_no_failing_check", "type": "test_start"}
running tests.test_e2e.ReleaseSessionDurationObservationTest.test_a_long_state_reset_adds_no_failing_check
passed tests.test_e2e.ReleaseSessionDurationObservationTest.test_a_long_state_reset_adds_no_failing_check (0.014s)
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy
FORGEL_TEST_EVENT {"duration": 0.014243, "status": "passed", "test": "tests.test_e2e.ReleaseSessionDurationObservationTest.test_a_long_state_reset_adds_no_failing_check", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy (0.541s)
FORGEL_TEST_EVENT {"duration": 0.541468, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_adopted_fixture_project_keeps_the_provider_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy", "type": "test_start"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy (0.259s)
FORGEL_TEST_EVENT {"duration": 0.259024, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_keeps_the_provider_policy", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting", "type": "test_start"}
running tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting
passed tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting (0.251s)
FORGEL_TEST_EVENT {"duration": 0.2505, "status": "passed", "test": "tests.test_e2e.ReleaseSessionFixtureTest.test_the_fixture_project_policy_overrides_the_runtime_setting", "type": "test_finish"}
running tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003909, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_a_re_asked_verdict_covers_the_criteria_it_is_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work", "type": "test_start"}
running tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work
passed tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004699, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_each_planned_task_answers_with_its_own_work", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate", "type": "test_start"}
running tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005427, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_owner_message_bridge_answers_the_review_verdict_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen", "type": "test_start"}
running tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009848, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_plan_holds_three_tasks_and_the_third_is_the_help_screen", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion", "type": "test_start"}
running tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion (0.005s)
running tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict
FORGEL_TEST_EVENT {"duration": 0.004522, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_covers_every_acceptance_criterion", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003368, "status": "passed", "test": "tests.test_e2e.ReleaseSessionPlanTest.test_the_review_verdict_gate_agrees_with_the_returned_verdict", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red
passed tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red (0.004s)
running tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red
FORGEL_TEST_EVENT {"duration": 0.003845, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_run_that_stops_after_the_second_task_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003475, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_a_step_that_could_not_be_exercised_leaves_it_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed (0.013s)
FORGEL_TEST_EVENT {"duration": 0.012849, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_green_when_every_step_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003083, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour (0.006s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out
FORGEL_TEST_EVENT {"duration": 0.00586, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out (0.003s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report
FORGEL_TEST_EVENT {"duration": 0.003111, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_is_red_when_the_session_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report (0.003s)
running tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red
FORGEL_TEST_EVENT {"duration": 0.002989, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_keeps_the_answers_of_a_green_run_out_of_the_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002858, "status": "passed", "test": "tests.test_e2e.ReleaseSessionResultTest.test_it_prints_the_recorded_answers_when_it_is_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first", "type": "test_start"}
running tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first
passed tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005319, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_later_release_cannot_stand_in_for_the_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold", "type": "test_start"}
running tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold
passed tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold (0.004s)
running tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold
FORGEL_TEST_EVENT {"duration": 0.003795, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_a_plan_that_holds_the_whole_request_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold (0.003s)
running tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit
FORGEL_TEST_EVENT {"duration": 0.002845, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_an_audit_scope_of_the_whole_request_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit", "type": "test_start"}
passed tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002702, "status": "passed", "test": "tests.test_e2e.ReleaseSessionScopeTest.test_the_first_release_holds_for_both_the_plan_and_the_audit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it", "type": "test_start"}
running tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it
passed tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006957, "status": "passed", "test": "tests.test_e2e.ReleaseSessionUnexercisedStepTest.test_a_step_that_raises_is_a_failure_naming_it", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.001296, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.005s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
FORGEL_TEST_EVENT {"duration": 0.004864, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003611, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001913, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DurationObservationTest.test_a_long_state_reset_adds_no_failing_check", "type": "test_start"}
running tests.test_daemon_api_e2e.DurationObservationTest.test_a_long_state_reset_adds_no_failing_check
passed tests.test_daemon_api_e2e.DurationObservationTest.test_a_long_state_reset_adds_no_failing_check (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006541, "status": "passed", "test": "tests.test_daemon_api_e2e.DurationObservationTest.test_a_long_state_reset_adds_no_failing_check", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.004s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.004217, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.003s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.00309, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00311, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.006s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.006378, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003539, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.003s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.00317, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.003s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003076, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006136, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003473, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003361, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005108, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression (0.005s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.005379, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression (0.023s)
FORGEL_TEST_EVENT {"duration": 0.022792, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002771, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions (0.005s)
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions
FORGEL_TEST_EVENT {"duration": 0.005471, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions (0.003s)
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions
FORGEL_TEST_EVENT {"duration": 0.003192, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions (0.003s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building
FORGEL_TEST_EVENT {"duration": 0.002601, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building (0.003s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run
FORGEL_TEST_EVENT {"duration": 0.003184, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run (0.004s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered
=== DAEMON API E2E ===
PASS ok
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"duration": 0.003771, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered (0.006s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract
FORGEL_TEST_EVENT {"duration": 0.006396, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract (0.073s)
FORGEL_TEST_EVENT {"duration": 0.073355, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack (0.009s)
FORGEL_TEST_EVENT {"duration": 0.00897, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names (0.005s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release
FORGEL_TEST_EVENT {"duration": 0.005003, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release (0.010s)
FORGEL_TEST_EVENT {"duration": 0.009512, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006108, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.006s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.005812, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.008s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.007766, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003503, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.014s)
FORGEL_TEST_EVENT {"duration": 0.013687, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003221, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003084, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.006s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.006442, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.003s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.003377, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.003s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.002985, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002835, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red (0.007s)
FORGEL_TEST_EVENT {"duration": 0.00749, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red (0.008s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red
FORGEL_TEST_EVENT {"duration": 0.008244, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red (0.005s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources
FORGEL_TEST_EVENT {"duration": 0.004788, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources (0.005s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk
FORGEL_TEST_EVENT {"duration": 0.005446, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk (0.021s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone
FORGEL_TEST_EVENT {"duration": 0.020534, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005368, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone", "type": "test_finish"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation (0.006s)
FORGEL_TEST_EVENT {"duration": 0.006023, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004652, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_start"}
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times (0.001s)
running tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers
FORGEL_TEST_EVENT {"duration": 0.000501, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_clears_progressive_holds_and_reply_times", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers (0.000s)
running tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically
FORGEL_TEST_EVENT {"duration": 0.000374, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_reset_forgets_requests_and_restores_the_answers", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_start"}
passed tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000111, "status": "passed", "test": "tests.test_client_terminal_gate.BridgeStateTest.test_the_new_messages_are_answered_deterministically", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_start"}
running tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed
passed tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed (0.000s)
FORGEL_TEST_EVENT {"duration": 9.9e-05, "status": "passed", "test": "tests.test_client_terminal_gate.DeadDisplayTest.test_a_dead_display_names_the_failure_and_what_it_observed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001058, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_answering_the_handshake_is_ready", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said (0.001s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget
FORGEL_TEST_EVENT {"duration": 0.001497, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_does_not_start_names_it_and_what_xvfb_said", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget (0.402s)
FORGEL_TEST_EVENT {"duration": 0.402291, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_ends_the_probe_within_budget", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned (0.166s)
FORGEL_TEST_EVENT {"duration": 0.165556, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_that_never_answers_is_stopped_and_cleaned", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit", "type": "test_start"}
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit (0.309s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket
FORGEL_TEST_EVENT {"duration": 0.308617, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_display_wait_returns_within_its_limit", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_local_display_names_its_unix_socket (0.000s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range (0.000s)
running tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe
FORGEL_TEST_EVENT {"duration": 0.000105, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_run_display_stays_out_of_the_ephemeral_port_range", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe", "type": "test_start"}
passed tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe (0.078s)
FORGEL_TEST_EVENT {"duration": 0.077888, "status": "passed", "test": "tests.test_client_terminal_gate.DisplayReadinessTest.test_a_started_process_output_never_fills_a_pipe", "type": "test_finish"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_start"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000745, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_a_screen_with_tasks_is_not_read_as_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_start"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00038, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_client_s_empty_task_list_panel_is_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_start"}
running tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read", "type": "test_finish"}
passed tests.test_client_terminal_gate.EmptyTaskListReadingTest.test_the_engine_s_no_tasks_statement_is_read (0.000s)
running tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_start"}
passed tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository (0.336s)
FORGEL_TEST_EVENT {"duration": 0.335984, "status": "passed", "test": "tests.test_client_terminal_gate.FixtureTest.test_the_empty_project_holds_no_task_and_has_a_repository", "type": "test_finish"}
running tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.8e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_start"}
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_a_task_without_an_action_answer_is_read_as_a_refusal (0.000s)
running tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal
passed tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal (0.000s)
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_client_terminal_gate.FreeTextReadingTest.test_an_ordinary_answer_is_not_read_as_a_refusal", "type": "test_finish"}
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_start"}
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named (0.001s)
running tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named
FORGEL_TEST_EVENT {"duration": 0.000953, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_terminal_program_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_start"}
passed tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000229, "status": "passed", "test": "tests.test_client_terminal_gate.MissingCapabilityTest.test_a_missing_x11_library_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.NoDurationBudgetTest.test_the_driver_has_no_duration_budget_or_reset_share_limit", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5e-05, "status": "passed", "test": "tests.test_client_terminal_gate.NoDurationBudgetTest.test_the_driver_has_no_duration_budget_or_reset_share_limit", "type": "test_finish"}
running tests.test_client_terminal_gate.NoDurationBudgetTest.test_the_driver_has_no_duration_budget_or_reset_share_limit
passed tests.test_client_terminal_gate.NoDurationBudgetTest.test_the_driver_has_no_duration_budget_or_reset_share_limit (0.000s)
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_start"}
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared (0.240s)
FORGEL_TEST_EVENT {"duration": 0.239638, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_leftover_process_is_found_and_cleared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_start"}
running tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children
passed tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children (0.269s)
FORGEL_TEST_EVENT {"duration": 0.269165, "status": "passed", "test": "tests.test_client_terminal_gate.ProcessCleanupTest.test_a_terminated_session_ends_the_leader_and_its_children", "type": "test_finish"}
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough (0.001s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining
FORGEL_TEST_EVENT {"duration": 0.000756, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_remaining_count_without_the_position_is_not_enough", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.6e-05, "status": "passed", "test": "tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_a_total_alone_is_not_the_position_and_remaining (0.000s)
running tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain
passed tests.test_client_terminal_gate.QuestionListProgressTest.test_the_live_list_states_the_position_and_how_many_remain (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused (0.000s)
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step
FORGEL_TEST_EVENT {"duration": 0.000307, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_start"}
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000847, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_every_declared_scenario_is_an_executable_step", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001958, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_declaration_matches_the_gate_scenarios_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is
passed tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001254, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioDeclarationTest.test_the_release_scenarios_are_declared_and_no_unstable_one_is", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_start"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in (0.000s)
FORGEL_TEST_EVENT {"duration": 6.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_a_selection_sets_the_order_it_runs_in", "type": "test_finish"}
running tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set
passed tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.5e-05, "status": "passed", "test": "tests.test_client_terminal_gate.ScenarioSelectionTest.test_an_empty_selection_is_the_whole_declared_set", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_start"}
running tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals
passed tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals (0.005s)
FORGEL_TEST_EVENT {"duration": 0.00538, "status": "passed", "test": "tests.test_client_terminal_gate.StateResetTest.test_the_snapshot_restores_changes_additions_and_removals", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_start"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears (0.000s)
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_returns_as_soon_as_the_screen_appears", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_start"}
running tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly
passed tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly (0.204s)
FORGEL_TEST_EVENT {"duration": 0.203622, "status": "passed", "test": "tests.test_client_terminal_gate.TerminalWaitBoundTest.test_a_wait_that_times_out_returns_the_last_screen_promptly", "type": "test_finish"}

----------------------------------------------------------------------
Ran 157 tests in 13.057s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 157, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: budget|reset_share|reset share|max_seconds|duration @ tests/e2e — Locate duration budget and reset-share checks in declared e2e runs
- search_files: budget|reset share|reset_share @ src/forgel — Locate duration budget rules in source and runtime model
- search_files: budget @ tests/e2e/README.md — Locate duration budget wording in gate documentation
- search_files: budget @ docs — Locate duration budget wording in docs
- search_files: reset.*(share|ratio|budget)|(share|ratio|budget).*reset @ tests/e2e — Find reset-share failure checks in declared e2e runs
- search_files: RUN_MAX_SECONDS|RESET_SHARE|MAX_RESET|max_run|reset_seconds|reset_time @ tests/e2e — Find duration constants and reset timing variables
- read_file: tests/e2e/README.md — Read the gate description section around duration budget
- read_file: tests/e2e/run_client_terminal_e2e.py — Read duration budget constants in client terminal run
- read_file: tests/e2e/run_client_terminal_e2e.py — Read reset timing and run verdict logic in client terminal run
- read_file: tests/e2e/run_daemon_api_e2e.py — Read reset-share check in daemon API run
- read_file: tests/e2e/run_release_session_e2e.py — Read reset-share check in release session run
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the end of the client terminal run verdict
- search_files: GATE_BUDGET_SECONDS|RESET_SHARE_LIMIT|duration budget|reset share|reset_seconds @ src/forgel — Check if runtime model or gates reference budget or reset share
- search_files: duration budget|reset.*share|share.*reset|reset_seconds|GATE_BUDGET @ tests — Find unit tests that assert duration budget or reset share
- search_files: End-to-end verification rules|e2e_rules|END_TO_END|proportionate @ src/forgel — Find the delivered end-to-end rules block
- search_files: proportionate|e2e_rules|end-to-end rules|duration @ tests — Find tests of the delivered rules block
- search_files: duration|time budget|proportionate @ AGENTS.md — Inspect written end-to-end rules in AGENTS.md
- search_files: duration|time budget|proportionate @ tests/e2e/README.md — Inspect gate documentation wording
- search_files: duration|budget|proportionate @ FORGEL.md — Check FORGEL.md for duration budget wording
- read_file: src/forgel/runtime_model.py — Read the end-to-end rules block in runtime model
- read_file: src/forgel/runtime_model.py — Read the rules block structure in runtime model
- read_file: tests/test_runtime_model.py — Read the existing runtime model rules tests
- read_file: AGENTS.md — Read the written end-to-end rules in AGENTS.md
- search_files: duration|time budget|timeout.*e2e|e2e.*budget @ src/forgel — Find any gate or audit rule failing on duration
- search_files: budget|duration|share|proportionate @ environment.yaml — Check environment contract for duration budgets
- search_files: e2e_rules|E2E_RULES|end-to-end.*rules|End-to-end verification rules @ src/forgel — Confirm how E2E_RULES reaches every role
- search_files: end-to-end @ docs — Find written end-to-end rules in docs
- search_files: time budget|time limit|duration budget|duration limit|no duration @ . — Find all references to duration/time budget in repository text
- read_file: docs/prompts.md — Read prompts docs section about the rules block
- search_files: proportionate|E2E_RULES|e2e rules|end-to-end rules @ tests — Find tests checking delivered rules coverage
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect helper returning reset_seconds in client terminal run
- read_file: tests/e2e/run_daemon_api_e2e.py — Read daemon API run constants
- read_file: tests/e2e/run_release_session_e2e.py — Read release session run constants
- read_file: tests/e2e/README.md — Read README sections mentioning reset proportionality
- read_file: tests/e2e/README.md — Read README gate description near line 911
- read_file: FORGEL.md — Read FORGEL.md end-to-end rules wording
- read_file: docs/engine-behaviour.md — Read engine behaviour e2e gate section
- search_files: reset stays proportionate|duration budget|time budget|duration or time @ docs/engine-behaviour.md — Check engine behaviour docs for gate duration wording
- search_files: run_client_terminal_e2e|client terminal gate|declared.*e2e|e2e gate @ docs — Find written gate description sections in docs
- search_files: proportionate @ . — Find all proportionality wording in repository
- search_files: no duration|duration.*prohibit|prohibit.*duration|time budget @ . — Check whether prohibition already exists anywhere
- search_files: state reset:|duration budget|reset stays proportionate|RESET_SHARE|GATE_BUDGET @ tests *.py — Find unit tests referencing the removed checks
- search_files: E2E_RULES|process_model\( @ src/forgel — Check whether any other module filters or reuses E2E_RULES
- search_files: Reset timing|timing|reset.*cost|cost.*reset @ tests/e2e/README.md — Check gate documentation for reset timing mentions
- read_file: tests/test_e2e_policy.py — Inspect existing e2e policy tests
- read_file: tests/test_client_terminal_gate.py — Inspect client terminal gate tests
- read_file: tests/test_e2e.py — Inspect e2e tests for declared runs
- search_files: end-to-end|End-to-End|proportionate|budget @ src/forgel/templates/hello-web/AGENTS.md — Check template instructions for e2e rules
- search_files: end-to-end|End-to-End|proportionate|budget @ src/forgel/templates/hello-web/FORGEL.md — Check template FORGEL for e2e rules
- search_files: end-to-end rules|End-to-End Verification Rules|proportionate @ src/forgel — Find generated or embedded instruction texts carrying e2e rules
- search_files: elapsed|scenario_seconds|reset_seconds|deadline|MAX_SECONDS|LIMIT @ tests/e2e — Check other declared e2e scripts for duration comparisons
- search_files: <= *[0-9.]+.*elapsed|elapsed *<=|took .*limit|within .*budget @ tests/e2e — Find numerical duration limits in e2e scripts
- read_file: tests/e2e/README.md — Read README remark on speed and elapsed time
- edit_file: tests/e2e/run_client_terminal_e2e.py — Remove the hard duration budget and reset-share limit constants
- edit_file: tests/e2e/run_daemon_api_e2e.py — Remove the reset-share limit constant from the daemon API run
- edit_file: tests/e2e/run_release_session_e2e.py — Remove the reset-share limit constant from the release session run
- edit_file: tests/e2e/run_client_terminal_e2e.py — Report reset timing as an observation without a pass or failure judgement
- edit_file: tests/e2e/run_daemon_api_e2e.py — Report reset timing as an observation without a pass or failure judgement
- edit_file: tests/e2e/run_release_session_e2e.py — Report reset timing as an observation without a pass or failure judgement
- edit_file: src/forgel/runtime_model.py — Add the prohibition on duration and time budgets to the delivered e2e rules
- edit_file: AGENTS.md — State the prohibition on duration and time budgets in the written end-to-end rules
- edit_file: tests/e2e/README.md — Remove duration-budget and reset-share wording from the written gate description and state the prohibition
- edit_file: docs/prompts.md — Document the new prohibition alongside the rules block description
- edit_file: tests/test_runtime_model.py — Define the expected duration-prohibition fragments for the delivered rules tests
- edit_file: tests/test_runtime_model.py — Extend the every-role rules test to cover the duration prohibition
- edit_file: tests/test_runtime_model.py — Add tests confirming the prohibition reaches every role with all existing rules and proportionality intact
- read_file: src/forgel/runtime_model.py — Verify process_model always renders the end-to-end rules block
- search_files: DEFAULT_ROLE|ROLES *[:=] @ src/forgel/runtime_model.py — Confirm role constants used by the test
- read_file: tests/test_daemon_api_e2e.py — Inspect how daemon API e2e unit tests load the driver
- search_files: run_release_session_e2e|RESET_SHARE|state reset @ tests test_*.py — Find existing unit tests loading the other e2e drivers
- search_files: AGENTS\.md|FORGEL\.md|e2e/README @ tests test_*.py — Check whether any unit tests read instruction or documentation files
- read_file: tests/test_e2e.py — Inspect existing unit tests for release-session report and scenario runner
- search_files: def test_.*reset|state reset|proportionate @ tests/test_daemon_api_e2e.py — Check daemon API e2e unit tests for reset-share assertions
- search_files: def test_.*reset|state reset|proportionate|budget @ tests/test_client_terminal_gate.py — Check client terminal gate unit tests for reset-share assertions
- search_files: def _report_start|_REPORTED|def progress_coverage_facts @ tests/e2e/run_daemon_api_e2e.py — Inspect report bookkeeping in daemon API e2e driver
- search_files: def scenario_|SCENARIO_RUNNERS|_run_scenarios @ tests/test_daemon_api_e2e.py — Find existing unit tests driving scenario runner list
- read_file: tests/test_daemon_api_e2e.py — Read the end of daemon API e2e unit tests for patterns
- read_file: tests/test_daemon_api_e2e.py — Inspect existing _run_scenarios test in daemon API e2e unit tests
- read_file: tests/e2e/run_daemon_api_e2e.py — Read scenario progress bookkeeping in daemon API driver
- search_files: def report\( @ tests/e2e/run_release_session_e2e.py — Locate report function in release session driver
- search_files: SCENARIOS =|SCENARIOS: @ tests/e2e/run_release_session_e2e.py — Check declared release session scenarios
- read_file: tests/test_daemon_api_e2e.py — Read the end of daemon API e2e unit tests
- read_file: tests/test_e2e.py — Read the end of e2e unit tests
- read_file: tests/test_client_terminal_gate.py — Read the end of client terminal gate unit tests
- edit_file: tests/test_e2e.py — Import mock for testing the release session's reset observation
- edit_file: tests/test_e2e.py — Add a behavioral test that a huge reset time never fails the release session run
- edit_file: tests/test_daemon_api_e2e.py — Add a behavioral test that a huge reset time never fails the daemon API run
- edit_file: tests/test_client_terminal_gate.py — Import the real-terminal driver module for the duration-budget test
- edit_file: tests/test_client_terminal_gate.py — Add a unit test that the real-terminal driver carries no duration budget or reset-share limit
- run: ['python3', '-m', 'unittest', 'tests.test_runtime_model', 'tests.test_e2e', 'tests.test_daemon_api_e2e', 'tests.test_client_terminal_gate'] — Run the changed unit tests
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_client_terminal_e2e.py', 'tests/e2e/run_daemon_api_e2e.py', 'tests/e2e/run_release_session_e2e.py', 'src/forgel/runtime_model.py'] — Check the edited scripts compile
- search_files: GATE_BUDGET_SECONDS|RESET_SHARE_LIMIT|duration budget|its share|limit \{allowed|within its share @ . — Confirm removed limits and wording are gone from product code and docs
- search_files: state reset: the .*stays within|reset between scenarios is not its dominant @ . — Confirm the duration-based failure checks are gone
- search_files: No duration or time budget or limit @ . — Confirm prohibition presence in rules, docs and tests
- read_file: src/forgel/runtime_model.py — Verify ROLES covers every role receiving the rules block
- read_file: src/forgel/runtime_model.py — Read remaining role names in the model
- read_file: Makefile — Inspect test and lint commands
- search_files: \belapsed\b|scenario_seconds|reset_seconds @ tests/e2e/run_daemon_api_e2e.py — Confirm timing variables remain used after the checks were replaced
- search_files: \belapsed\b|scenario_seconds|reset_seconds @ tests/e2e/run_release_session_e2e.py — Confirm timing variables remain used after the checks were replaced
- read_file: tests/e2e/run_daemon_api_e2e.py — Inspect elapsed checks in daemon API run to confirm they are not run duration budgets
- read_file: tests/e2e/run_daemon_api_e2e.py — Inspect elapsed checks in http access scenarios
- read_file: tests/e2e/run_release_session_e2e.py — Inspect version elapsed check in release session run
- search_files: version_elapsed @ tests/e2e/run_release_session_e2e.py — Check how version elapsed is judged in release session run
- search_files: End-to-End Verification Rules|End-to-end verification rules @ . — Find every written copy of the end-to-end rules for people
- search_files: stated duration budget|duration budget|reset-share|reset share @ . — Final check for remaining duration budget wording
- run: ['python3', '-m', 'unittest', 'tests.test_runtime_model.RuntimeModelTest.test_rules_forbid_duration_and_time_budgets', 'tests.test_runtime_model.RuntimeModelTest.test_every_role_receives_each_e2e_rule_unchanged', 'tests.test_e2e.ReleaseSessionDurationObservationTest', 'tests.test_daemon_api_e2e.DurationObservationTest', 'tests.test_client_terminal_gate.NoDurationBudgetTest'] — Run the newly added tests explicitly
- read_file: tests/e2e/README.md — Confirm tests/e2e/README.md is the written gate description
