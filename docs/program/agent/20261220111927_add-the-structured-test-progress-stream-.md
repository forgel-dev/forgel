# Agent Run: Add the structured test-progress stream, the single test wrapper and the adapter-first rule

- Task: `20261220111927_add-the-structured-test-progress-stream-`
- Status: `done`
- Repository: `main`
- Steps: 15
- Finished: 2026-12-20T11:22:36+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The existing wrapper, stream and process-rule implementation from the carry-over is kept as delivered; only the missing removal-fails check was added.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 15
- Estimated input tokens (all calls): 1924313
- Provider input/output tokens: 2078457 / 12787
- Provider cache hit/miss tokens: 1905792 / 172665
- Estimated prompt at the end: 174351 tokens
- State: not needed

## Specification (`docs/program/specs/20261220111927_add-the-structured-test-progress-stream-.md`)

# Task Spec: Add the structured test-progress stream, the single test wrapper and the adapter-first rule

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add the structured test-progress stream, the single test wrapper and the adapter-first rule |
| Project | — |
| Task | `20261220111927_add-the-structured-test-progress-stream-` |
| Plan | `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-20T11:19:27+00:00 |
| Source | Plan `20261220104242_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Tests at every stage report only an overall result once they finish, so a liveness judgement cannot see that a long-running test command is still alive while it runs, and there is no single place where a test environment's own reporting is turned into observable progress. The rule that a test environment is first given an adapter to such a stream does not appear in the process rules the roles read, so nothing tells them how to bring an environment onto it and no presets exist to fall back on.

**Outcome:** One structured, real-time test-progress stream exists: running any test through the single wrapper yields ordered progress about each started and finished test, with its status and duration and a closing summary, observable while the run is still in progress and usable by the liveness judgement without knowing the wrapped environment. All stages invoke tests only through that wrapper, which combines the structured stream with the liveness judgement. The adapter-first rule is carried by the process rules every relevant role receives, the project's canonical instructions state it as text, and the process rules' own checks fail when a role's rules lose it. No ready-made per-environment adapters or presets are offered.

## Product Intent

The runtime needs one uniform way to observe test execution: tests at any stage stream structured progress events in real time to the liveness judgement instead of accumulating buffered output, a test environment is expected to be given an adapter to the wrapper first, no presets are shipped, and an environment with no ready setup is built in the required form.

## User Experience

Every test run at every stage reports live progress as structured events, so the liveness judgement follows progress as it happens rather than waiting for a finished result. A test environment is expected to be given an adapter first, and no ready-made adapters or presets are offered. Each role that plans, specifies, implements, verifies or audits reads the rule in its process rules, and when the rule is missing for a role the project's own checks fail instead of passing silently.

## Roadmap

—

## Goals

- One internal, real-time, structured test-progress stream usable by the liveness judgement for every test run.
- One wrapper as the only test invocation path at every stage, combining the structured stream with the liveness judgement.
- The adapter-first rule delivered to every role that plans, writes requirements, implements, verifies, reviews or audits, and stated as text in the project's canonical agent instructions.
- No ready-made per-environment adapters or presets.

## Non-Goals

- Preparing an adapter for this project's own test environment and moving the project's own declared test commands onto the wrapper — a separate task of this release.
- Correcting how the liveness judgement treats a missing verdict and an absent answer (re-asking on a missing verdict, stopping after five calls without any answer, identical on the command and the model path) — a separate task of this release.
- The documented client-facing contract, the real-time work event stream offered to clients, user questions, answers and interruption, and the removal of the built-in messaging channel — separate tasks of this release.
- Ready-made per-environment adapters or presets for any particular test environment.
- Making the test-progress stream part of the client-facing interface.
- Changing end-to-end scenarios or their outcomes, or weakening, skipping or removing existing tests.
- Automated checks that read explanatory text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-129: Any test at any stage (inside a task, QA, audit, e2e) runs only through one internal test-progress wrapper that emits structured real-time progress events suitable for the watchdog. | Owner message, replan request item 1; recorded user decision log D-129 |
| — | D-130: Test environment setup rule: the first step is an adapter for the wrapper; tests stream progress in real time without a buffered accumulation and are converted into the internal format simultaneously; no presets — a missing test environment is created in the required form. | Owner message, replan request item 2; recorded user decision log D-130 |
| — | D-131: A single wrapper invokes any tests at any stage (task work, QA, audit, e2e), and the project's own test environment is reconfigured to an adapter for it. | Owner message, replan request items 3 and 4; recorded user decision log D-131 |
| — | D-132: All existing tasks of the current release are kept; the watchdog fix is added as a new task rather than replacing existing work. | Owner message, latest replan request; recorded user decision log D-132 |
| — | D-123: Automated checks that read explanatory text are forbidden; correctness of that text is established by a person reading it. | Owner messages on the rule prohibiting documentation tests; recorded user decision log D-123 |
| — | D-122: e2e rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Owner message introducing the binding e2e rules; recorded user decision log D-122 |

## Functional Requirements

- **FR-1**: R0 — While a run of tests is still in progress, progress about each test becomes observable as it happens: one entry when a test starts, identifying the test with a running status, and one entry when it finishes, identifying the test, its final status (passed, failed, skipped or terminated) and its elapsed duration; the run closes with a summary carrying passed, failed, skipped and terminated counts and the overall outcome. Each entry is self-contained and readable without the rest of the output.
- **FR-2**: R1 — Progress is not withheld until the run ends: an observer of the output produced during a run sees entries for tests already started or finished before the run completes, and the stream is emitted in execution order as the run proceeds.
- **FR-3**: R2 — The progress is suitable for a liveness judgement: from output observed while a command still runs, a consumer can tell that test progress has occurred, how many tests have finished, and which tests most recently started or finished with their status and duration, and can recognise completion when the summary is present — without any knowledge of the wrapped test environment. An environment that reports every test and an environment that reports only an overall result yield the same shape of entry.
- **FR-4**: R3 — The wrapper preserves the wrapped run's outcome: a passing run, a failing run, a run that was terminated or ran out of allowed time, and a run that executed no tests are each distinguishable, and none of the non-passing cases is reported as success.
- **FR-5**: R4 — One wrapper is the only path through which tests are invoked at every stage — inside a task, in independent verification, in the release audit and in end-to-end verification; the wrapper launches everything the run needs inside itself, reports progress in the internal structured form through the adapter, and hands its progress-carrying output to the liveness judgement so the judgement reads the live stream rather than only a closing result.
- **FR-6**: R5 — The canonical process rules delivered with every prompt carry the test-progress rule: a test environment is first brought onto the wrapper by creating an adapter that translates that environment's own reporting into the structured progress stream; the adapter is the single place where that environment's output is translated; tests run through the wrapper expose progress as it happens without accumulated buffering; no ready-made per-environment adapters or presets are offered, and where no ready test environment exists a task is created to build one in the required form.
- **FR-7**: R6 — The rule reaches every role that plans, writes requirements, implements, verifies, reviews or audits — the planner, the requirements writer, the implementing agent, independent verification, the reviewer, the release audit and the controlling agent — as part of the process rules that role receives with its own prompt; the process rules' own checks fail when any of these roles' rules omit it.
- **FR-8**: R7 — The project's canonical agent instructions carry the same rule as plain wording: an adapter comes first, the adapter is the single translation point, progress is exposed as it happens without buffering, no presets are offered, and a missing environment is built in the required form. These instructions are read and accepted by a person; nothing reads them automatically.
- **FR-9**: R8 — No ready-made per-environment adapters or presets are offered: the adapter is the only environment-specific part, so bringing a new environment onto the wrapper requires writing only its adapter and leaves the wrapper and its consumers unchanged.

## User Stories

- As the owner, I want every test run at every stage to report per-test progress as it happens, so the liveness judgement can follow a running test command instead of waiting for a finished result.
- As a role that plans, specifies, implements, verifies, reviews or audits, I want the adapter-first test-progress rule in my process rules, so I bring a test environment onto the single wrapper in the required form instead of looking for a preset.
- As the runtime, I want one wrapper to be the only test invocation path, so every stage exposes the same structured progress and the liveness judgement reads one shape.

## Acceptance Criteria

- **AC-1**: A0 — A wrapped run of a small suite yields, in execution order, a start entry and a finish entry for each test carrying the test's identity, final status and measured duration, followed by a summary whose counts match the tests run; each entry is readable on its own. Judged by the repository test gate.
- **AC-2**: A1 — Output observed in the middle of a run already contains entries for the tests started and finished up to that moment, and entries appear in execution order rather than only at the end. Judged by the repository test gate.
- **AC-3**: A2 — Given output observed mid-run, a liveness consumer determines that progress occurred, counts finished tests and sees the most recent entries with status and duration; given finished output it recognises completion from the summary; the same shape of entry appears for an environment reporting each test and for one reporting only an overall outcome. Judged by the repository test gate.
- **AC-4**: A3 — A passing run, a failing run, a terminated or timed-out run and a run with no executed tests each produce a distinct reported outcome, and no non-passing case is reported as success. Judged by the repository test gate.
- **AC-5**: A4 — Tests at every stage — inside a task, in independent verification, in the release audit and in end-to-end verification — are launched only by the single wrapper, and no stage path runs tests outside it. Judged by the repository test gate.
- **AC-6**: A5 — The liveness judgement receives the wrapper's progress-carrying output for a running command and can form its judgement from progress observed while the command is still running. Judged by the repository test gate.
- **AC-7**: A6 — The process rules delivered to the planner, the requirements writer, the implementing agent, independent verification, the reviewer, the release audit and the controlling agent each contain the adapter-first test-progress rule. Judged by the repository test gate on the process rules' own checks.
- **AC-8**: A7 — Removing the test-progress rule from the process rules makes their own checks fail for the affected roles instead of passing silently. Judged by the repository test gate.
- **AC-9**: A8 — The project's canonical agent instructions state the rule: an adapter comes first, the adapter is the single translation point, progress is exposed as it happens without buffering, no presets are offered, and a missing environment is built in the required form. A reader accepts or returns this wording by reading it; nothing reads it automatically.
- **AC-10**: A9 — No adapter or preset is shipped for any particular test environment, and a new environment is brought onto the wrapper by writing only its adapter with the wrapper and its consumers unchanged. Judged by the repository test gate and by reading the change.

## Work Packages

### 1. Structured real-time test progress
- R0 — While a run of tests is still in progress, progress about each test becomes observable as it happens: one entry when a test starts, identifying the test with a running status, and one entry when it finishes, identifying the test, its final status (passed, failed, skipped or terminated) and its elapsed duration; the run closes with a summary carrying passed, failed, skipped and terminated counts and the overall outcome. Each entry is self-contained and readable without the rest of the output.
- R1 — Progress is not withheld until the run ends: an observer of the output produced during a run sees entries for tests already started or finished before the run completes, and the stream is emitted in execution order as the run proceeds.
- R2 — The progress is suitable for a liveness judgement: from output observed while a command still runs, a consumer can tell that test progress has occurred, how many tests have finished, and which tests most recently started or finished with their status and duration, and can recognise completion when the summary is present — without any knowledge of the wrapped test environment. An environment that reports every test and an environment that reports only an overall result yield the same shape of entry.
- R3 — The wrapper preserves the wrapped run's outcome: a passing run, a failing run, a run that was terminated or ran out of allowed time, and a run that executed no tests are each distinguishable, and none of the non-passing cases is reported as success.
- A0 — A wrapped run of a small suite yields, in execution order, a start entry and a finish entry for each test carrying the test's identity, final status and measured duration, followed by a summary whose counts match the tests run; each entry is readable on its own. Judged by the repository test gate.
- A1 — Output observed in the middle of a run already contains entries for the tests started and finished up to that moment, and entries appear in execution order rather than only at the end. Judged by the repository test gate.
- A2 — Given output observed mid-run, a liveness consumer determines that progress occurred, counts finished tests and sees the most recent entries with status and duration; given finished output it recognises completion from the summary; the same shape of entry appears for an environment reporting each test and for one reporting only an overall outcome. Judged by the repository test gate.
- A3 — A passing run, a failing run, a terminated or timed-out run and a run with no executed tests each produce a distinct reported outcome, and no non-passing case is reported as success. Judged by the repository test gate.

### 2. One wrapper as the only test invocation path, fed to the liveness judgement
- R4 — One wrapper is the only path through which tests are invoked at every stage — inside a task, in independent verification, in the release audit and in end-to-end verification; the wrapper launches everything the run needs inside itself, reports progress in the internal structured form through the adapter, and hands its progress-carrying output to the liveness judgement so the judgement reads the live stream rather than only a closing result.
- R8 — No ready-made per-environment adapters or presets are offered: the adapter is the only environment-specific part, so bringing a new environment onto the wrapper requires writing only its adapter and leaves the wrapper and its consumers unchanged.
- A4 — Tests at every stage — inside a task, in independent verification, in the release audit and in end-to-end verification — are launched only by the single wrapper, and no stage path runs tests outside it. Judged by the repository test gate.
- A5 — The liveness judgement receives the wrapper's progress-carrying output for a running command and can form its judgement from progress observed while the command is still running. Judged by the repository test gate.
- A9 — No adapter or preset is shipped for any particular test environment, and a new environment is brought onto the wrapper by writing only its adapter with the wrapper and its consumers unchanged. Judged by the repository test gate and by reading the change.

### 3. Adapter-first rule in the process rules and the project instructions
- R5 — The canonical process rules delivered with every prompt carry the test-progress rule: a test environment is first brought onto the wrapper by creating an adapter that translates that environment's own reporting into the structured progress stream; the adapter is the single place where that environment's output is translated; tests run through the wrapper expose progress as it happens without accumulated buffering; no ready-made per-environment adapters or presets are offered, and where no ready test environment exists a task is created to build one in the required form.
- R6 — The rule reaches every role that plans, writes requirements, implements, verifies, reviews or audits — the planner, the requirements writer, the implementing agent, independent verification, the reviewer, the release audit and the controlling agent — as part of the process rules that role receives with its own prompt; the process rules' own checks fail when any of these roles' rules omit it.
- R7 — The project's canonical agent instructions carry the same rule as plain wording: an adapter comes first, the adapter is the single translation point, progress is exposed as it happens without buffering, no presets are offered, and a missing environment is built in the required form. These instructions are read and accepted by a person; nothing reads them automatically.
- A6 — The process rules delivered to the planner, the requirements writer, the implementing agent, independent verification, the reviewer, the release audit and the controlling agent each contain the adapter-first test-progress rule. Judged by the repository test gate on the process rules' own checks.
- A7 — Removing the test-progress rule from the process rules makes their own checks fail for the affected roles instead of passing silently. Judged by the repository test gate.
- A8 — The project's canonical agent instructions state the rule: an adapter comes first, the adapter is the single translation point, progress is exposed as it happens without buffering, no presets are offered, and a missing environment is built in the required form. A reader accepts or returns this wording by reading it; nothing reads it automatically.

## End-to-end Scope

—

## Scope Boundaries

- The internal structured test-progress stream emitted while a test run is still in progress: per-test start and finish progress with status and duration, and a closing summary with counts and overall outcome.
- The single wrapper that is the only test invocation path at every stage and that combines the structured stream with the liveness judgement it feeds.
- The adapter as the single translation point from a test environment's own reporting into the structured stream.
- The adapter-first test-progress rule in the process rules delivered with every prompt to the roles that plan, write requirements, implement, verify, review and audit.
- The same rule stated as text in the project's canonical agent instructions, accepted by reading it.
- The process rules' own checks failing when any of those roles loses the rule.
- Preparing an adapter for this project's own test environment and moving the project's own declared test commands onto the wrapper — a separate task of this release.
- Correcting how the liveness judgement treats a missing verdict and an absent answer (re-asking on a missing verdict, stopping after five calls without any answer, identical on the command and the model path) — a separate task of this release.
- The documented client-facing contract, the real-time work event stream offered to clients, user questions, answers and interruption, and the removal of the built-in messaging channel — separate tasks of this release.
- Ready-made per-environment adapters or presets for any particular test environment.
- Making the test-progress stream part of the client-facing interface.
- Changing end-to-end scenarios or their outcomes, or weakening, skipping or removing existing tests.
- Automated checks that read explanatory text.

## Risks

- An incomplete migration leaves a stage invoking tests directly, so its progress never reaches the liveness judgement; acceptance checks for such a bypass.
- A wrapped environment or output channel that buffers its reporting withholds progress entries until the run ends, defeating the real-time purpose; entries must become observable as they occur.
- One entry shape must serve environments that report every test and environments that report only an overall result, otherwise consumers start special-casing environments.
- The rule must not be written as prompt prose tied to one observed case; prompt rules forbid scenarios, incidents and named environments and review rejects such a change.
- The code-owned process rule and the wording in the project instructions can drift; the wording is accepted only by reading it, so the two must be reviewed together.
- Offering no ready-made adapters means a new environment cannot run immediately and its adapter must be created first; that is the owner's explicit decision, but it is a usability cost to acknowledge.
- The internal progress stream will be consumed by the liveness judgement and possibly by clients later, so changing its shape later becomes a compatibility concern.
- Distinguishing a run that executed no tests, an interrupted run and a passing run is easy to get wrong, and misclassifying them would report a false outcome.
- Routing every stage's test invocation through one wrapper may break stage behaviour that assumed direct execution.

## Open Questions

- None.

## Assumptions

- The single wrapper is part of the engine and is available to every stage that runs tests; how an environment attaches to it is its adapter, not a preset.
- A generic way to report an environment that gives only an overall result is part of the wrapper's entry shape and is not a per-environment preset, because it is not tied to any named environment.
- The process rules are code-owned runtime state rather than free prompt prose, and they are stated generally, without a concrete scenario, incident, named tool or step sequence.
- The roles that must receive the rule are those the owner named — planner, requirements writer, implementing agent, verification, reviewer, release audit and controlling agent — and the canonical block may reach other roles as well.
- The project's own test environment adapter and the switch of the project's declared test commands onto the wrapper are delivered by the following task of the same release, not by this one.
- A liveness judgement already exists in the runtime and consumes progress output; this task makes the wrapper emit and hand over that progress, while the correction of its verdict rules is a separate task.
- The process rules' own checks are ordinary checks of the engine and do not read explanatory text.

## Related Documents

- docs/prompts.md
- docs/liveness.md
- AGENTS.md
- FORGEL.md
- environment.yaml

## Revision History

- 1.0.0 — initial specification of the structured test-progress stream, the single wrapper and the adapter-first rule for this task.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — work packages given explicit titles.
- 1.3.0 — separated the wording requirement from automated checking: the canonical instructions are accepted by reading the text only.


## Summary

The carried-over test-progress stream, single wrapper, liveness hand-off and adapter-first process rules were already present in the repository. This attempt closed the remaining acceptance gap for A7 by adding a test that proves the process-rule check fails for every listed role (planner, requirements writer, coding agent, QA, reviewer, release audit, controlling agent) when any test-progress rule is removed from the shared rules block. Verified with the repository test gate for the affected module: 17 tests pass.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `tests/test_test_progress.py`

## Commands

- `["python3", "-m", "unittest", "tests.test_test_progress", "-v"]` → exit 0
- `["grep", "-rn", "TEST_PROGRESS_RULES\\|Test progress rules\\|test_wrapper\\|adapter-first\\|adapter comes first", "src", "tests", "AGENTS.md", "docs/prompts.md"]` → exit 0
- `["grep", "-n", "Test progress\\|test-progress\\|adapter\\|wrapper\\|preset\\|buffering", "AGENTS.md", "docs/prompts.md"]` → exit 0
- `["grep", "-rn", "process_model\\|TEST_PROGRESS_RULES", "tests"]` → exit 0
- `["grep", "-rn", "ready-made\\|presets\\|adapter", "src/forgel/runtime_model.py", "tests/test_runtime_model.py"]` → exit 0
- `["grep", "-n", "^def \\|^class \\|_problems\\|validate\\|required", "src/forgel/runtime_model.py"]` → exit 0
- `["grep", "-rn", "E2E_BOUND_ROLES", "src", "tests"]` → exit 0
- `["tail", "-n", "40", "docs/program/agent/20261220111927_add-the-structured-test-progress-stream-.transcript.jsonl"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["grep", "-rn", "E2E_RULES\\|REQUIREMENT_RULES\\|process rules", "src/forgel"]` → exit 0
- `["grep", "-rn", "test_progress\\|TEST_PROGRESS", "src/forgel", "docs/liveness.md", "docs/prompts.md", "AGENTS.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_test_progress", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_test_progress"]` → exit 0

## Final Test Output

```
running tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_start"}
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021196, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_every_listed_role_receives_the_test_progress_rule", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_start"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role (0.013s)
FORGEL_TEST_EVENT {"duration": 0.013292, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_removing_the_rule_fails_the_process_rule_check_for_every_role", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.3e-05, "status": "passed", "test": "tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_start"}
running tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example
passed tests.test_test_progress.ProcessRuleDeliveryTest.test_the_delivered_rule_names_no_environment_tool_or_example (0.000s)
running tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests
passed tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002993, "status": "passed", "test": "tests.test_test_progress.ProjectEnvironmentSwitchTest.test_the_project_suite_runs_through_the_wrapper_and_keeps_its_tests", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper (0.285s)
FORGEL_TEST_EVENT {"duration": 0.285135, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_orchestrator_e2e_environment_runs_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper (0.262s)
FORGEL_TEST_EVENT {"duration": 0.261922, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_qa_local_runs_checks_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper (0.274s)
FORGEL_TEST_EVENT {"duration": 0.273532, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_coder_runs_test_commands_through_the_wrapper", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_start"}
running tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper
passed tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper (0.294s)
FORGEL_TEST_EVENT {"duration": 0.294031, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_controller_runs_test_commands_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_start"}
passed tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper (0.260s)
FORGEL_TEST_EVENT {"duration": 0.259791, "status": "passed", "test": "tests.test_test_progress.StageWrapperTest.test_the_release_audit_runs_the_unit_suite_through_the_wrapper", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test (0.206s)
FORGEL_TEST_EVENT {"duration": 0.205703, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_a_run_reports_start_finish_and_summary_for_each_test", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status
passed tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status (0.563s)
FORGEL_TEST_EVENT {"duration": 0.56296, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_abnormal_runs_report_their_real_status", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_start"}
running tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going
passed tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going (1.441s)
FORGEL_TEST_EVENT {"duration": 1.44104, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_finish_entries_arrive_while_the_run_is_still_going", "type": "test_finish"}
running tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_start"}
passed tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape (0.572s)
FORGEL_TEST_EVENT {"duration": 0.572296, "status": "passed", "test": "tests.test_test_progress.TestProgressStreamTest.test_two_wrapped_environments_share_the_same_event_shape", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end (2.278s)
FORGEL_TEST_EVENT {"duration": 2.278253, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_live_progress_reaches_the_liveness_judgement_before_the_end", "type": "test_finish"}
running tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_start"}
passed tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue (0.650s)
FORGEL_TEST_EVENT {"duration": 0.649987, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_repeated_runs_are_independent_and_leave_no_residue", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained
passed tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204197, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_sandbox_wrapper_is_self_contained", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_start"}
running tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue
passed tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue (1.556s)
FORGEL_TEST_EVENT {"duration": 1.555965, "status": "passed", "test": "tests.test_test_progress.WrapperOutcomeTest.test_timeout_and_cancellation_end_as_terminated_without_residue", "type": "test_finish"}

----------------------------------------------------------------------
Ran 17 tests in 8.885s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 17, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- bash: ls -la && git status --short && ls src/forgel | head -50 — Inspect repository state and existing files
- read_file: src/forgel/test_wrapper.py — Review existing wrapper implementation from carry-over
- read_file: tests/test_test_progress.py — Review existing tests for test progress stream
- run: ['python3', '-m', 'unittest', 'tests.test_test_progress', '-v'] — Run existing test progress tests
- run: ['grep', '-rn', 'TEST_PROGRESS_RULES\\|Test progress rules\\|test_wrapper\\|adapter-first\\|adapter comes first', 'src', 'tests', 'AGENTS.md', 'docs/prompts.md'] — Find all test-progress rule wiring and adapter usage
- read_file: src/forgel/runtime_model.py — Review process rules delivered to roles
- read_file: src/forgel/runtime_model.py — Read test progress rules definition
- read_file: src/forgel/runtime_model.py — Read process model rendering of test progress rules
- run: ['grep', '-n', 'Test progress\\|test-progress\\|adapter\\|wrapper\\|preset\\|buffering', 'AGENTS.md', 'docs/prompts.md'] — Check canonical instructions for adapter-first rule
- run: ['grep', '-rn', 'process_model\\|TEST_PROGRESS_RULES', 'tests'] — Find tests covering process model and rules
- run: ['grep', '-rn', 'ready-made\\|presets\\|adapter', 'src/forgel/runtime_model.py', 'tests/test_runtime_model.py'] — Check existing rule checks and tests
- run: ['grep', '-n', '^def \\|^class \\|_problems\\|validate\\|required', 'src/forgel/runtime_model.py'] — Look for existing process-rules validation functions
- read_file: tests/test_runtime_model.py — Check runtime model test conventions
- run: ["grep", "-rn", "E2E_BOUND_ROLES\\|Test progress rules\\|process rules", "src", "tests"] — Find existing checks that validate process rules per role
- read_file: tests/test_runtime_model.py — Read rest of runtime model tests
- read_file: src/forgel/runtime_model.py — Read process_model function
- run: ['grep', '-rn', 'E2E_BOUND_ROLES', 'src', 'tests'] — Find role-rule validation patterns
- run: ['tail', '-n', '40', 'docs/program/agent/20261220111927_add-the-structured-test-progress-stream-.transcript.jsonl'] — See recent attempt history for remaining work
- run: ['ls', 'docs/program/agent'] — List agent artifacts for this task
- read_file: docs/program/agent/20261219004119_add-a-structured-test-progress-stream-on.review.md — Read prior review feedback for this feature
- read_file: docs/program/agent/20261219004119_add-a-structured-test-progress-stream-on.qa.md — Read prior QA report for this feature
- run: ['grep', '-rn', 'E2E_RULES\\|REQUIREMENT_RULES\\|process rules', 'src/forgel'] — See where process rule constants are validated elsewhere
- run: ['grep', '-rn', 'test_progress\\|TEST_PROGRESS', 'src/forgel', 'docs/liveness.md', 'docs/prompts.md', 'AGENTS.md'] — Check all test progress rule usages and documentation
- read_file: AGENTS.md — Check canonical agent instructions wording
- read_file: docs/prompts.md — Check prompts documentation wording
- read_file: docs/liveness.md — Check liveness doc consistency
- edit_file: tests/test_test_progress.py — Import the runtime model module so a removed rule can be simulated
- edit_file: tests/test_test_progress.py — Prove the process-rule check fails for every listed role when the rule is absent
- run: ['python3', '-m', 'unittest', 'tests.test_test_progress', '-v'] — Verify test progress stream and process-rule checks pass
