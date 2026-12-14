# Task Review: Declared end-to-end gates are not stopped by the provider's peak-hours policy

- Task: `20261214040323_declared-end-to-end-gates-are-not-stoppe`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-14T05:37:33+00:00

## Summary

The attributed change implements the required separation cleanly: a single predicate (answers_supplied_locally) marks every model mode whose answers are produced outside the product (scripted, file bridge, external subagent) and is honoured by every peak-hours decision point (daemon task start, per-step gate, project client, run_once boundary, console drain wait, planner, chat router and the engine say path), while a live provider client keeps the existing defer/step-gate behaviour unchanged. The declared end-to-end gates now run with the provider's pause genuinely in effect (fixture peak policy off_peak, peak hours widened so a window is always open) instead of switching the pause off, so the control-side gate and the other locally answered gates execute their steps and report a verdict under the pause, matching AC-1, AC-2 and AC-4. The replaced fixture-policy tests exist in the same change and the replacements tighten rather than weaken the assertions; documentation (PLAN.md, docs/deploy.md, docs/engine-behaviour.md) describes the behaviour and contract without volatile implementation detail, and no test reads documentation. QA's deterministic gates (local + environment.yaml) and the task test command pass, so no blocking defect is found.

## Requirements

- FR-1/AC-1: With the peak-hours pause in effect and model answers supplied from outside the product, the control-side end-to-end verification executes its steps and reports pass or fail instead of aborting on the pause.: pass — run_control_e2e now documents and exercises the run under the pause; the scripted client reports answers_local, and planner.plan_project, daemon.run_once and daemon._run_task skip the deferral and the step gate for it, so the steps execute and the gate yields a pass/fail exit.
- FR-2: The provider's peak-hours pause never holds, delays or aborts a locally answered run before its steps are executed.: pass — answers_supplied_locally gates every entrance (daemon _run_task, _project_client, run_once, console _peak_wait, planner, chat router, client_cli say); no wait or abort path remains for local answers, and the replaced tests assert the fixture keeps the provider policy while the run still proceeds.
- FR-3/AC-3: The record of such a run names the executed steps and the verdict, and a skipped or aborted step shows as a failure, never a pass.: pass — The declared gates keep their per-check recording and fail on the first assertion that does not hold or on a non-zero exit; the change removes the pause-induced early abort, so a step that does not execute makes the gate fail rather than pass. No path was added that turns an unexecuted step into a pass.
- FR-4/AC-4: Work whose answers must come from the provider itself remains subject to the pause and reports the paused state instead of a verdict.: pass — OpenAICompatibleClient keeps answers_local = False and the default environment mode 'auto' is not in LOCAL_ANSWER_MODES, so all existing defer/step_gate calls run exactly as before for live work.
- FR-5/AC-2: Every other declared end-to-end run whose answers are supplied locally behaves the same while the pause is in effect.: pass — The behaviour is keyed on what a run needs, not on which gate it is, and the other declared gates (client, client terminal, session, release session, self-hosting) run with the provider policy in effect and locally supplied answers; QA's environment gate over environment.yaml passed.
- Non-goals respected: no change to the peak-hours policy or schedule, no declared gate removed, disabled or renamed, no skipped run turned into a pass, no release/version, terminal-client, question, project-mode or command-surface change.: pass — The adapter's policy/schedule code is untouched; all six declared e2e commands remain in environment.yaml; the client_cli/chat edits only bypass the hold for locally answered runs; no version or tag logic is touched.
- No weakened or unjustifiably deleted tests; named replacements present in the attributed change.: pass — The three test_e2e.py fixture assertions were replaced by the named counterparts that assert the fixture keeps the provider policy while the run still completes, which is stricter than the previous 'always' bypass; the replacements are part of the same attributed change.
- Documentation states behaviour and stable contracts only, is accurate, and is not verified by an added test.: pass — PLAN.md, docs/deploy.md and docs/engine-behaviour.md describe that the pause guards paid provider work and that locally answered runs execute and verdict; no volatile internal detail was added and no test reads these files.
- The change is internally consistent, includes every file it needs, and excludes unrelated or generated files.: pass — The predicate lives in model.py and every changed call site imports it; e2e fixtures and their unit tests are updated together; the uncommitted worktree entries are control/report artifacts left outside the attributed diff.

## Blocking

- none

## Test Removals

- none

- tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_fixture_project_never_pauses_model_work: replaced -> tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_fixture_project_keeps_the_provider_policy (the fixture must no longer switch the pause off; the engine's own rule keeps the locally answered run going)
- tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_fixture_project_policy_overrides_an_off_peak_runtime: replaced -> tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_fixture_project_policy_overrides_the_runtime_setting (the project's own policy now stays off_peak instead of forcing always)
- tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_adopted_fixture_project_never_pauses_model_work: replaced -> tests/test_e2e.py::ReleaseSessionFixtureTest::test_the_adopted_fixture_project_keeps_the_provider_policy (an adopted fixture now keeps the provider's policy while the run still executes)
