# Agent Run: Declared end-to-end gates are not stopped by the provider's peak-hours policy

- Task: `20261214040323_declared-end-to-end-gates-are-not-stoppe`
- Status: `done`
- Repository: `main`
- Steps: 163
- Finished: 2026-12-14T05:35:43+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- "Answers supplied from outside the product" covers the scripted, file-bridge and external-subagent model modes and any client that marks its answers as supplied locally; a provider client and the default live mode keep the pause unchanged.
- The declared e2e gates were moved from a policy that switched the pause off to the provider's own policy with a full-day window, so they exercise the required state; this is harness configuration, not a change to the product's pause schedule.
- By the provider's published schedule weekends are always off-peak, so a real-clock run cannot be inside a pause then; the pause case itself is pinned deterministically by unit tests that force the deferral.
- Two checks of the real-terminal client gate fail on this machine with and without the pause in effect and concern the terminal client's rendering and Enter handling, which the task's non-goals exclude; they were left untouched.

## Test Removals

- tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_fixture_project_never_pauses_model_work: replaced -> tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_fixture_project_keeps_the_provider_policy (the fixture must no longer switch the pause off; the engine's own rule keeps the locally answered run going)
- tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_fixture_project_policy_overrides_an_off_peak_runtime: replaced -> tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_fixture_project_policy_overrides_the_runtime_setting (the project's own policy now stays off_peak instead of forcing always)
- tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_adopted_fixture_project_never_pauses_model_work: replaced -> tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_adopted_fixture_project_keeps_the_provider_policy (an adopted fixture now keeps the provider's policy while the run still executes)

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 163
- Estimated input tokens (all calls): 16123258
- Provider input/output tokens: 21982181 / 74960
- Provider cache hit/miss tokens: 21824256 / 157925
- Estimated prompt at the end: 164166 tokens
- State: not needed

## Specification (`docs/program/specs/20261214040323_declared-end-to-end-gates-are-not-stoppe.md`)

# Task Spec: Declared end-to-end gates are not stopped by the provider's peak-hours policy

## Document Information

| Field | Value |
|-------|-------|
| Feature | Declared end-to-end gates are not stopped by the provider's peak-hours policy |
| Project | — |
| Task | `20261214040323_declared-end-to-end-gates-are-not-stoppe` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-14T04:57:26+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

A declared end-to-end verification run is meant to execute its scenario and end with a verdict, but a run whose model answers are supplied from outside the product is currently stopped before its steps by the peak-hours pause of the model provider. That pause exists to protect live model spending; applying it to a run that needs no live answer turns a valid verification into an abort, so the run proves nothing and the release cannot tell a pass from a skip.

**Outcome:** Declared end-to-end verification runs whose model answers are supplied from outside the product execute every step of their scenario and finish with a pass or fail verdict even while the peak-hours pause is in effect; the pause keeps applying, unchanged, to work that genuinely needs live answers from the model provider, and such work reports the paused state instead of a verdict.

## Product Intent

End-to-end verification must be a trustworthy signal. A spending policy that governs live model calls must never be able to turn an offline, locally answered verification into a silent no-result, because the release would then ship on verification that never ran.

## User Experience

Whoever runs a declared end-to-end verification gets a verdict: which steps ran and whether they passed. The run no longer stops with a peak-hours message before doing anything, and a run that truly needs live model answers is still paused and shows that paused state, never a pass.

## Roadmap

—

## Goals

- A locally answered end-to-end verification run completes its steps and reports a verdict even during the peak-hours pause.
- The verification of the product's control side stops aborting on the pause and reports pass or fail.
- Every other declared run whose answers are supplied locally behaves the same.
- The peak-hours pause keeps applying to work that needs live model answers and shows that state visibly.

## Non-Goals

- Changing the peak-hours policy itself, its schedule or its purpose for live model work.
- Removing, disabling or renaming any declared end-to-end verification run.
- Turning a skipped, aborted or partially executed run into a pass.
- Changing the release version or tag policy.
- Changing the terminal client's screen, input or terminal behaviour.
- Changing agent question mechanisms, project modes or the command surface.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | End-to-end verification is the real user experience on the full product stack, and a skipped real end-to-end check is never a pass. | FORGEL.md D-112 |
| — | An unreleased release is always driven to completion and is never idle or terminal; process rules are architectural invariants that are not reverted. | FORGEL.md D-113 |
| — | Review is the last stage; a task whose independent review passes is done. | FORGEL.md D-120 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | User decision log D-051 |

## Functional Requirements

- **FR-1**: A declared end-to-end verification run whose model answers are supplied from outside the product executes every step of its scenario and ends with a verdict.
- **FR-2**: The model provider's peak-hours pause never holds, delays or aborts such a run before its steps are executed.
- **FR-3**: The record of such a run names the steps that executed and the resulting verdict, so a step that was skipped or aborted shows as a failure and never as a pass.
- **FR-4**: Work whose answers must come from the model provider itself remains subject to the peak-hours pause exactly as before, and runs that are held report that paused state instead of a verdict.
- **FR-5**: The same behaviour holds for the verification of the product's control side and for every other declared end-to-end verification run whose model answers are supplied locally.

## User Stories

- As the release process I want a declared end-to-end verification run whose answers are supplied locally to execute all its steps and return a verdict, so that the release is not blocked or left unproven by a policy that concerns only live model spending.
- As the owner I want the peak-hours pause still to protect live model work, so that fixing offline runs does not open the spending it guards.
- As the controlling agent I want every declared verification run to behave the same way under the pause, so that I do not investigate the same abort run by run.

## Acceptance Criteria

- **AC-1**: With the peak-hours pause in effect and model answers supplied from outside the product, the end-to-end verification of the product's control side executes its steps and reports pass or fail instead of aborting on the pause.
- **AC-2**: Every other declared end-to-end verification run whose model answers are supplied locally also executes its steps and reports its verdict while the pause is in effect.
- **AC-3**: The record of such a run names the steps that executed and the verdict, and a skipped or aborted step is visible as a failure rather than a pass.
- **AC-4**: A run that needs live model answers while the pause is in effect reports the paused state and no verdict, exactly as before.

## Work Packages

### 1. All requirements
- A declared end-to-end verification run whose model answers are supplied from outside the product executes every step of its scenario and ends with a verdict.
- The model provider's peak-hours pause never holds, delays or aborts such a run before its steps are executed.
- The record of such a run names the steps that executed and the resulting verdict, so a step that was skipped or aborted shows as a failure and never as a pass.
- Work whose answers must come from the model provider itself remains subject to the peak-hours pause exactly as before, and runs that are held report that paused state instead of a verdict.
- The same behaviour holds for the verification of the product's control side and for every other declared end-to-end verification run whose model answers are supplied locally.
- With the peak-hours pause in effect and model answers supplied from outside the product, the end-to-end verification of the product's control side executes its steps and reports pass or fail instead of aborting on the pause.
- Every other declared end-to-end verification run whose model answers are supplied locally also executes its steps and reports its verdict while the pause is in effect.
- The record of such a run names the steps that executed and the verdict, and a skipped or aborted step is visible as a failure rather than a pass.
- A run that needs live model answers while the pause is in effect reports the paused state and no verdict, exactly as before.

## End-to-end Scope

—

## Scope Boundaries

- A declared end-to-end verification run whose model answers are supplied from outside the product executes all of its scenario steps and reports a verdict.
- The peak-hours pause of the model provider does not hold, delay or abort such a run before its steps.
- The verification of the product's control side is the named case and must run its steps and report pass or fail.
- Every other declared end-to-end verification run whose model answers are supplied locally behaves the same way.
- The peak-hours pause continues to apply, unchanged, to work that requires live answers from the model provider, and that work reports the paused state honestly.
- Changing the peak-hours policy itself, its schedule or its purpose for live model work.
- Removing, disabling or renaming any declared end-to-end verification run.
- Turning a skipped, aborted or partially executed run into a pass.
- Changing the release version or tag policy.
- Changing the terminal client's screen, input or terminal behaviour.
- Changing agent question mechanisms, project modes or the command surface.

## Risks

- The pause may be enforced deeper than the entry point of the affected run, so the observed abort disappears while another locally answered run still stops before its steps.
- A fix that relaxes the pause for every run removes the protection of live model spending and contradicts the policy's purpose.
- A run could finish with steps silently skipped, and without executed steps in its record the result looks like a pass.
- The run named by the finding is explicit, but other declared runs may not share the same path and would keep aborting.
- The provider's published peak-hours behaviour was not researched here, so following an assumed schedule instead of the product's own recorded rule would change the wrong thing.

## Open Questions

- None.

## Assumptions

- The pause exists to protect live model spending, so a run that needs no live answer falls outside its purpose.
- The separation can be made from what a run needs, not from which run it is, so the control-side verification and any other locally answered run are covered by the same behaviour.
- A verdict for the run is sufficient evidence for this task, while the steps that executed are visible in the run's record.
- The exact definition of when the pause applies lives in the product's own recorded rules and is followed as written rather than assumed.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md

## Revision History

- 1.0.0 — initial specification: declared end-to-end verification runs are not stopped by the model provider's peak-hours pause when their answers are supplied locally.
- 1.1.0 — respec: requirements and acceptance regrouped into one cohesive behaviour set with at most four acceptance criteria; implementation detail, commands and automated checks removed; verification runs declared as review- and gate-observed behaviour only.


## Summary

The peak-hours pause now applies only to work whose answers must come from the model provider, so declared end-to-end runs answered from outside the product execute their steps and report a verdict instead of aborting on the pause.

Engine: `src/forgel/model.py` gains `answers_supplied_locally(client, environ)` and an `answers_local` marker on model clients (live provider client False, scripted/bridge True, forwarded through the usage counter and the watcher, documented on the `ModelClient` contract). Every gate site consults it: planning (`planner.plan_project`), the daemon (task start defer and step gate, the project client gate, the run-once message boundary), the console wait, the chat free-text path and the client `say` path. Live work keeps exactly the previous defer, per-step gate and paused message.

Declared e2e gates now run *with* the pause in effect instead of disabling it: the self-hosting gate lost its `_force_always_peak` rewrite (with the whole run inside a peak window), the control gate configures the provider's own policy with a full-day window, and the client, session, release-session and real-terminal gates no longer write `peak_policy = "always"` into their fixtures or child environments. Each gate still records every judged step and only goes green when at least one step ran and all passed, so a step that did not execute is red.

Docs state the behavior (`docs/engine-behaviour.md`, `docs/deploy.md`, `PLAN.md` §7.16).

Tests: added a model-level test class for the answer-source decision; a control-side test that the daemon starts locally answered work while the pause holds; locally-answered counterparts for planning, console wait, chat free text and `forgel say`; and kept the live counter-examples (planning, daemon deferral, chat hold, `say` queueing, console wait) asserting the paused state. The e2e fixture tests were rewritten so a fixture that switches the pause off for its project is now the failure.

Verified: the task unit command (279 tests) is green, and I ran the declared gates locally — self-hosting, control, session, client and release-session green with the pause in effect (confirmed `should_defer('off_peak', now, '0-24')` was True during the runs). The real-terminal gate has two failing checks ("ordinary input: with no list open Enter sends the ordinary text", "answer: the state is not repeated") that also fail when the pause is disabled, so they are pre-existing client-screen/input behaviour excluded by this task's non-goals; a third ("live progress: compact area moved in place") is a flaky position check that passed on re-run.

## Files Changed

- `PLAN.md`
- `docs/deploy.md`
- `docs/engine-behaviour.md`
- `src/forgel/chat.py`
- `src/forgel/client_cli.py`
- `src/forgel/console.py`
- `src/forgel/daemon.py`
- `src/forgel/model.py`
- `src/forgel/planner.py`
- `tests/e2e/run_client_e2e.py`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/run_control_e2e.py`
- `tests/e2e/run_release_session_e2e.py`
- `tests/e2e/run_self_hosting_e2e.py`
- `tests/e2e/run_session_e2e.py`
- `tests/test_client.py`
- `tests/test_console.py`
- `tests/test_daemon.py`
- `tests/test_e2e.py`
- `tests/test_model.py`
- `tests/test_planner.py`
- `tests/test_telegram.py`

## Commands

- `["ls", "tests/e2e"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner", "tests.test_daemon", "tests.test_telegram", "tests.test_console", "tests.test_e2e", "tests.test_model", "tests.test_model_adapters", "tests.test_client"]` → exit 1
- `["env", "FORGEL_MODEL_MODE=script", "PYTHONPATH=src", "python", "tests/e2e/run_self_hosting_e2e.py"]` → exit 127
- `["env", "FORGEL_MODEL_MODE=script", "PYTHONPATH=src", "python3", "tests/e2e/run_self_hosting_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_model.LocalAnswersTest", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_planner.PlannerTest.test_peak_hours_defer_planning", "tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_console", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_telegram.SelectionAndAgentTest", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client.ClientCLITest.test_say_answers_while_the_peak_pause_holds", "tests.test_client.ClientCLITest.test_say_keeps_a_request_that_needs_the_provider_itself", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "tests.test_telegram.SelectionAndAgentTest", "tests.test_environment", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon", "tests.test_planner", "tests.test_model", "tests.test_model_adapters", "tests.test_client", "tests.test_client_terminal_decisions", "tests.test_doctor", "tests.test_live", "tests.test_questions", "tests.test_pending_messages", "tests.test_progress"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["ls", ".."]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-c", "from forgel import model_adapters as m; from datetime import datetime, timezone; now=datetime.now(timezone.utc); print(now.isoformat(), now.weekday(), m.should_defer('off_peak', now, '0-24'))"]` → exit 0
- `["env", "FORGEL_MODEL_MODE=script", "PYTHONPATH=src", "python3", "tests/e2e/run_client_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_release_session_e2e.py"]` → exit 0
- `["python3", "-c", "import shutil,sys;print([(n, shutil.which(n)) for n in ('Xvfb','xterm','xdotool','xclip')])"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=no_project,live_progress,ordinary_input,answer", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=live_progress,ordinary_input,answer", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=live_progress,ordinary_input,answer", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_config", "tests.test_cli", "tests.test_orchestrator", "tests.test_release_train", "tests.test_coding_agent", "tests.test_project_resolution", "tests.test_proposed_changes"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_model", "tests.test_planner.PlannerTest.test_peak_hours_defer_planning", "tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds", "tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work", "tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds", "tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work", "tests.test_telegram.SelectionAndAgentTest.test_peak_hours_hold_free_text", "tests.test_telegram.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause", "tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds", "tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself", "tests.test_e2e.ReleaseSessionFixtureTest"]` → exit 0
- `["make", "lint"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_model", "tests.test_planner", "tests.test_daemon", "tests.test_console", "tests.test_telegram", "tests.test_client", "tests.test_e2e"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client", "tests.test_console", "tests.test_telegram"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_model", "tests.test_planner", "tests.test_daemon", "tests.test_console", "tests.test_telegram", "tests.test_client", "tests.test_e2e"]` → exit 0

## Final Test Output

```
..............................................................................................................................................[intake] running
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
..............................................................error: The session could not be continued: unknown project 'missing-project'
.error: unknown project 'missing-project'
..error: unknown project 'missing-project'
...[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpt95zcp7k/model-script.json does not exist
[model] script mode: /private/var/folders/2g/9_qkdxhs6hx0fm8bm1wtlshr0000gq/T/tmpt95zcp7k/model-script.json does not exist
.........[spec] task 1/1: writing
[plan] client-3a0565f2: 1 task(s) recorded and queued
.error: say needs text: --text "..." or a trailing argument
.................error: task 20261214053424_broken-change is not complete (failed); its state is unchanged
.error: task 20261214053424_add-a-health-endpoint needs --notes with the reason it is sent back
.........................................
----------------------------------------------------------------------
Ran 279 tests in 46.191s

OK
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

```

## Actions

- search_files: peak|peak_hours|peak-hour @ . *.py — Locate the peak-hours pause implementation
- search_files: e2e @ . environment.yaml — Find declared e2e gates
- read_file: src/forgel/model_adapters.py
- list_files — List e2e runners
- bash: ls -la tests/e2e/ && echo "---" && ls tests/ | head -60 — List e2e directory contents
- read_file: environment.yaml
- bash: ls tests/e2e/ — List e2e runner scripts
- search_files: FORGEL_MODEL_MODE|model_mode @ . *.py — Find how scripted model mode is selected
- run: ['ls', 'tests/e2e'] — List e2e runner scripts
- read_file: src/forgel/model.py — Read model mode selection
- search_files: peak @ tests/e2e — Check whether e2e runners handle the peak pause
- read_file: src/forgel/daemon.py — Read daemon peak defer logic
- search_files: e2e @ src/forgel *.py — Find where e2e gate commands are executed
- run: ['ls', 'src/forgel'] — List engine modules
- search_files: \.defer\(|defer\(|wait_until_off_peak|step_gate @ src/forgel — Find all peak gate call sites
- read_file: tests/e2e/run_control_e2e.py — Read control e2e runner setup
- read_file: src/forgel/planner.py — Read planner peak gate
- search_files: e2e @ src/forgel/task_qa.py — See how QA runs e2e
- read_file: tests/e2e/gate_report.py — Read gate report structure
- search_files: class (ScriptedModelClient|BridgeModelClient|ModelClient|WatchedModelClient) @ src/forgel/model.py — Inspect model client classes
- search_files: adapter_for|def adapter_for @ src/forgel — Find adapter selection by model name
- read_file: tests/e2e/run_control_e2e.py — Read control e2e runner main flow
- read_file: src/forgel/project_config.py
- read_file: tests/e2e/run_release_session_e2e.py — Read release session peak workaround
- read_file: tests/e2e/run_self_hosting_e2e.py — Read self-hosting peak workaround
- read_file: src/forgel/model.py — Read BridgeModelClient
- read_file: src/forgel/model.py — Read ScriptedModelClient
- read_file: src/forgel/daemon.py — Read daemon model gate site
- read_file: src/forgel/daemon.py — Read daemon second defer site
- read_file: src/forgel/model.py — Read model.py imports
- read_file: src/forgel/model_profiles.py — Read adapter selection
- search_files: peak @ tests — Find existing peak tests
- read_file: tests/__init__.py — Read test pinning helper
- read_file: tests/test_planner.py — Read planning peak test
- read_file: tests/test_daemon.py — Read daemon peak test
- search_files: def _plan\( @ tests/test_planner.py — Read planner test helper
- read_file: tests/test_planner.py — Read planner test setup and helper
- read_file: src/forgel/console.py — Read console peak wait
- read_file: tests/test_telegram.py — Read chat peak hold test
- read_file: src/forgel/chat.py — Read chat peak defer site
- read_file: src/forgel/client_cli.py — Read client_cli peak defer site
- search_files: class ProjectAgent @ src/forgel/agent.py — Read ProjectAgent init
- read_file: src/forgel/agent.py — Read ProjectAgent constructor
- read_file: src/forgel/model.py — Read WatchedModelClient
- search_files: class WatchedModelClient @ src/forgel/watchdog.py — Read WatchedModelClient init and gate handling
- read_file: src/forgel/watchdog.py — Read watched client init
- read_file: tests/test_e2e.py — Read e2e fixture peak assertions
- read_file: tests/e2e/run_client_e2e.py — Read client e2e peak settings
- read_file: tests/e2e/run_session_e2e.py — Read session e2e peak settings
- read_file: tests/e2e/run_client_terminal_e2e.py — Read terminal e2e peak settings
- read_file: src/forgel/config.py — Read settings peaks defaults
- search_files: peak @ docs — Find documentation of the peak policy
- read_file: docs/engine-behaviour.md — Read documented peak behaviour
- read_file: docs/deploy.md — Read deploy doc peak section
- read_file: src/forgel/model.py — Read ModelClient protocol
- search_files: class OpenAICompatibleClient @ src/forgel/model.py — Read live client class head
- edit_file: src/forgel/model.py
- edit_file: src/forgel/model.py
- edit_file: src/forgel/model.py
- edit_file: src/forgel/model.py
- edit_file: src/forgel/model.py
- read_file: src/forgel/planner.py — Read planner imports
- edit_file: src/forgel/planner.py
- edit_file: src/forgel/planner.py
- edit_file: src/forgel/planner.py
- read_file: src/forgel/daemon.py — Read daemon imports
- edit_file: src/forgel/daemon.py
- edit_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py — Read step gate creation in _start_task
- edit_file: src/forgel/daemon.py
- edit_file: src/forgel/daemon.py
- edit_file: src/forgel/daemon.py
- edit_file: src/forgel/daemon.py
- read_file: src/forgel/daemon.py — Verify the run_once edit
- read_file: src/forgel/console.py — Read console imports
- read_file: src/forgel/client_cli.py — Read client_cli imports
- read_file: src/forgel/client_cli.py — Read remaining client_cli imports
- edit_file: src/forgel/console.py
- edit_file: src/forgel/client_cli.py
- edit_file: src/forgel/console.py
- read_file: src/forgel/console.py — Read console drain loop around peak wait
- edit_file: src/forgel/console.py
- edit_file: src/forgel/console.py
- edit_file: src/forgel/chat.py
- search_files: from .model import|^from \.model @ src/forgel/chat.py — Find chat model imports
- edit_file: src/forgel/chat.py
- edit_file: src/forgel/client_cli.py
- run: ['python3', '-m', 'unittest', 'tests.test_planner', 'tests.test_daemon', 'tests.test_telegram', 'tests.test_console', 'tests.test_e2e', 'tests.test_model', 'tests.test_model_adapters', 'tests.test_client'] — Check which existing tests the behavior change affects
- read_file: tests/e2e/run_self_hosting_e2e.py — Read self-hosting runner task gate
- read_file: tests/e2e/run_self_hosting_e2e.py — Read self-hosting runner main
- read_file: tests/e2e/run_self_hosting_e2e.py — Read self-hosting runner header
- read_file: tests/e2e/run_self_hosting_e2e.py — Read rest of runner docstring
- edit_file: tests/e2e/run_self_hosting_e2e.py
- edit_file: tests/e2e/run_self_hosting_e2e.py
- edit_file: tests/e2e/run_self_hosting_e2e.py
- edit_file: tests/e2e/run_self_hosting_e2e.py
- edit_file: tests/e2e/run_self_hosting_e2e.py
- edit_file: tests/e2e/run_self_hosting_e2e.py
- edit_file: tests/e2e/run_control_e2e.py
- edit_file: tests/e2e/run_control_e2e.py
- search_files: forgel.toml @ src/forgel/projects.py — Check whether create_project writes the project config
- search_files: render_project_config|forgel\.toml @ src/forgel *.py — Find where the project config is written
- edit_file: tests/e2e/run_client_e2e.py
- edit_file: tests/e2e/run_session_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_release_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py — Verify the fixture edit
- edit_file: tests/e2e/run_client_e2e.py
- edit_file: tests/e2e/run_session_e2e.py
- read_file: tests/e2e/run_release_session_e2e.py — Read release session Settings block
- read_file: tests/e2e/run_client_terminal_e2e.py — Read terminal e2e Settings block
- edit_file: tests/e2e/run_release_session_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- search_files: peak @ tests/e2e — Verify no peak dodge remains in the e2e runners
- run: ['env', 'FORGEL_MODEL_MODE=script', 'PYTHONPATH=src', 'python', 'tests/e2e/run_self_hosting_e2e.py'] — Run the self-hosting e2e with the pause in effect
- run: ['env', 'FORGEL_MODEL_MODE=script', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_self_hosting_e2e.py'] — Run the self-hosting e2e with python3
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Run the control repository e2e with the pause in effect
- read_file: tests/test_model.py — Read test_model header
- read_file: tests/test_console.py — Read console peak wait tests
- search_files: def _judge_client @ src/forgel/watchdog.py — Check watcher construction requirements
- read_file: src/forgel/watchdog.py — Read judge client selection
- read_file: tests/test_daemon.py — Read daemon test settings helper
- read_file: tests/test_client.py — Read client test harness
- search_files: def test_say @ tests/test_client.py — Read a say test for the pattern
- read_file: tests/test_client.py — Read say tests
- read_file: tests/test_model.py — Read the end of test_model for placement
- read_file: tests/test_model.py — Read the tail of test_model
- edit_file: tests/test_model.py
- edit_file: tests/test_model.py
- run: ['python3', '-m', 'unittest', 'tests.test_model.LocalAnswersTest', '-v'] — Run the new model tests
- edit_file: tests/test_planner.py
- search_files: ^import |^from  @ tests/test_planner.py — Check planner test imports for os
- edit_file: tests/test_planner.py
- run: ['python3', '-m', 'unittest', 'tests.test_planner.PlannerTest.test_peak_hours_defer_planning', 'tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds', '-v'] — Run the planner peak tests
- edit_file: tests/test_daemon.py
- run: ['python3', '-m', 'unittest', 'tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds', '-v'] — Run the new daemon test
- edit_file: tests/test_daemon.py
- run: ['python3', '-m', 'unittest', 'tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds', '-v'] — Re-run the daemon test
- read_file: tests/test_console.py — Read console test imports
- read_file: tests/test_console.py — Read the rest of console peak tests
- edit_file: tests/test_console.py
- run: ['python3', '-m', 'unittest', 'tests.test_console', '-v'] — Run console tests
- read_file: tests/test_telegram.py — Read telegram test imports
- edit_file: tests/test_telegram.py
- read_file: tests/test_telegram.py — Find a place for the provider client stub
- edit_file: tests/test_telegram.py
- run: ['python3', '-m', 'unittest', 'tests.test_telegram.SelectionAndAgentTest', '-v'] — Run the chat peak tests
- edit_file: tests/test_telegram.py
- read_file: tests/test_client.py — Read the say answers a question test
- edit_file: tests/test_client.py
- run: ['python3', '-m', 'unittest', 'tests.test_client.ClientCLITest.test_say_answers_while_the_peak_pause_holds', 'tests.test_client.ClientCLITest.test_say_keeps_a_request_that_needs_the_provider_itself', '-v'] — Run the new client say tests
- search_files: ^class  @ tests/test_client.py — Find the client test class name
- run: ['python3', '-m', 'unittest', 'tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds', 'tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself', '-v'] — Run the new client say tests
- edit_file: tests/test_e2e.py
- run: ['python3', '-m', 'unittest', 'tests.test_e2e', 'tests.test_telegram.SelectionAndAgentTest', 'tests.test_environment', '-v'] — Run e2e fixture, chat and environment tests
- search_files: peak|off-peak @ PLAN.md — Check the plan for peak-policy statements
- read_file: PLAN.md — Read the plan's peak-policy prose
- edit_file: PLAN.md
- edit_file: docs/engine-behaviour.md
- edit_file: docs/deploy.md
- read_file: src/forgel/cli.py — Read the doctor peak report
- search_files: build_model_client\( @ src/forgel — Check every model client construction site
- run: ['python3', '-m', 'unittest', 'tests.test_daemon', 'tests.test_planner', 'tests.test_model', 'tests.test_model_adapters', 'tests.test_client', 'tests.test_client_terminal_decisions', 'tests.test_doctor', 'tests.test_live', 'tests.test_questions', 'tests.test_pending_messages', 'tests.test_progress'] — Run the affected unit test modules
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_session_e2e.py'] — Run the interactive session e2e with the pause in effect
- read_file: tests/e2e/run_session_e2e.py — Read the session child environment
- read_file: tests/e2e/run_release_session_e2e.py — Read the release session child environment
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the terminal e2e child environment
- read_file: tests/e2e/run_client_e2e.py — Read the client e2e child environment
- edit_file: tests/e2e/run_session_e2e.py
- edit_file: tests/e2e/run_release_session_e2e.py
- edit_file: tests/e2e/run_client_terminal_e2e.py
- edit_file: tests/e2e/run_client_e2e.py
- search_files: "always"|'always' @ tests/e2e — Check for remaining always-policy settings in the e2e drivers
- search_files: def _client_root @ tests/e2e/run_client_e2e.py — Check the client repository mount
- read_file: tests/e2e/run_client_e2e.py — Read client root resolution
- read_file: tests/e2e/run_blog_e2e.py — Check whether the blog e2e is a declared gate
- run: ['ls', '..'] — Check whether the sibling client repository is present
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_session_e2e.py'] — Re-run the session e2e with the pause in effect for the whole run
- run: ['env', 'PYTHONPATH=src', 'python3', '-c', "from forgel import model_adapters as m; from datetime import datetime, timezone; now=datetime.now(timezone.utc); print(now.isoformat(), now.weekday(), m.should_defer('off_peak', now, '0-24'))"] — Confirm the peak pause is in effect with the e2e hours
- run: ['env', 'FORGEL_MODEL_MODE=script', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_e2e.py'] — Run the engine+client e2e with the pause in effect
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_release_session_e2e.py'] — Run the release session e2e with the pause in effect
- run: ['python3', '-c', "import shutil,sys;print([(n, shutil.which(n)) for n in ('Xvfb','xterm','xdotool','xclip')])"] — Check whether the real-terminal e2e capabilities exist here
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run the real-terminal client e2e with the pause in effect
- search_files: no project: every project's own state appears unfiltered @ tests/e2e/run_client_terminal_e2e.py — Read the failing no-project scenario
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the no-project scenario body
- search_files: scenarios|argv @ tests/e2e/run_client_terminal_e2e.py — Check scenario subset support in the terminal e2e
- search_files: def main\( @ tests/e2e/run_client_terminal_e2e.py — Read the terminal e2e entry point
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the terminal e2e main
- search_files: def run_gate @ tests/e2e/run_client_terminal_e2e.py — Read the terminal e2e scenario table
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the scenario table and filter support
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=no_project,live_progress,ordinary_input,answer', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Run only the failing terminal scenarios with the pause in effect
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=live_progress,ordinary_input,answer', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Check the same scenarios with the pause dodged, to tell pre-existing failures from mine
- edit_file: tests/e2e/run_client_terminal_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=live_progress,ordinary_input,answer', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Re-run the same scenarios with the pause in effect to check the flaky ones
- run: ['python3', '-m', 'unittest', 'tests.test_config', 'tests.test_cli', 'tests.test_orchestrator', 'tests.test_release_train', 'tests.test_coding_agent', 'tests.test_project_resolution', 'tests.test_proposed_changes'] — Run the remaining modules touched by the engine change
- read_file: src/forgel/model.py — Review the new helper placement
- read_file: src/forgel/planner.py — Review the planner gate change
- edit_file: src/forgel/model.py
- edit_file: src/forgel/model.py
- run: ['python3', '-m', 'unittest', 'tests.test_model', 'tests.test_planner.PlannerTest.test_peak_hours_defer_planning', 'tests.test_planner.PlannerTest.test_locally_answered_planning_runs_while_the_pause_holds', 'tests.test_daemon.DaemonTest.test_peak_hours_defer_model_work', 'tests.test_daemon.DaemonTest.test_locally_answered_work_runs_while_the_pause_holds', 'tests.test_console.ConsoleTest.test_peak_wait_is_none_for_locally_answered_work', 'tests.test_telegram.SelectionAndAgentTest.test_peak_hours_hold_free_text', 'tests.test_telegram.SelectionAndAgentTest.test_locally_answered_free_text_is_not_held_by_the_pause', 'tests.test_client.ClientCommandsTest.test_say_answers_while_the_peak_pause_holds', 'tests.test_client.ClientCommandsTest.test_say_keeps_a_request_that_needs_the_provider_itself', 'tests.test_e2e.ReleaseSessionFixtureTest'] — Re-run every test this task added or changed
- run: ['make', 'lint'] — Run the repository lint gate
- search_files: peak|always @ tests/e2e/README.md — Check the e2e README for stale peak statements
- search_files: FORGEL_PEAK_POLICY|peak_policy @ docs — Check remaining documentation mentions of the peak policy
- read_file: tests/test_daemon.py — Review the new daemon test
- read_file: tests/test_telegram.py — Review the new chat test
- search_files: _peak_wait\( @ src — Confirm all _peak_wait callers pass the client
- search_files: _peak_wait\( @ tests — Confirm the console test call sites
- search_files: _force_always_peak @ tests/e2e — Confirm the removed helper has no remaining references
- read_file: tests/e2e/run_self_hosting_e2e.py — Review the region where the helper was removed
- read_file: docs/engine-behaviour.md — Review the behaviour doc edit
- read_file: PLAN.md — Review the plan edit
- search_files: _force_always_peak|never_pauses_model_work|overrides_an_off_peak_runtime @ tests — Check for references to removed or renamed test helpers
- run: ['python3', '-m', 'unittest', 'tests.test_model', 'tests.test_planner', 'tests.test_daemon', 'tests.test_console', 'tests.test_telegram', 'tests.test_client', 'tests.test_e2e'] — Run the exact task test command before finishing
- read_file: src/forgel/client_cli.py — Verify the client say gate
- read_file: src/forgel/console.py — Verify the console peak wait
- read_file: src/forgel/daemon.py — Verify the daemon start gate
- edit_file: src/forgel/client_cli.py
- run: ['python3', '-m', 'unittest', 'tests.test_client', 'tests.test_console', 'tests.test_telegram'] — Re-run the client, console and chat tests after the tidy-up
