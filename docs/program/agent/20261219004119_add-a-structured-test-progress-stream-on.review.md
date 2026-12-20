# Task Review: Add a structured test-progress stream, one test wrapper and the adapter-first process rule

- Task: `20261219004119_add-a-structured-test-progress-stream-on`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-20T01:40:35+00:00

## Summary

The attributed change adds a single test wrapper (src/forgel/test_wrapper.py) with structured, real-time progress events (start/finish entries carrying identity, status and duration, closed by a summary with passed/failed/skipped counts and overall outcome) and adapters for the project's own environments (unittest for the unit suite, overall for the e2e runs). Every test-launching stage reaches tests through that wrapper (coding_agent and controller tool runs, orchestrator QA and e2e command runs, repo_init), the wrapper's live progress is added to the record the liveness judge reads without changing how the judgement decides, and the adapter-first / unbuffered-progress / no-presets rule is placed in the shared process rules delivered to every role (runtime_model.py) and in the written instructions (AGENTS.md, docs/prompts.md). The rule text names no environment, tool, example or incident, no test that reads documentation was required or added, the project's tests and declared end-to-end scenarios are unchanged apart from being launched through the wrapper, and the QA gate plus the task test command pass. All fifteen acceptance criteria are met as judged from the repository state and the recorded passing gate.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `AGENTS.md`
- `Makefile`
- `docs/liveness.md`
- `docs/prompts.md`
- `environment.yaml`
- `src/forgel/coding_agent.py`
- `src/forgel/controller.py`
- `src/forgel/orchestrator.py`
- `src/forgel/repo_init.py`
- `src/forgel/runtime_model.py`
- `src/forgel/sandbox.py`
- `src/forgel/task_qa.py`
- `src/forgel/test_wrapper.py`
- `src/forgel/watchdog.py`
- `tests/e2e/README.md`
- `tests/test_test_progress.py`

## Requirements

- AC-1: Observable by the repository's test gate: a run containing several tests yields a start entry and a finish entry for each test carrying its identity, outcome status and duration, plus a closing summary with passed, failed and skipped counts and the overall outcome.: pass — Implement in src/forgel/test_wrapper.py and covered by tests/test_test_progress.py; the task test command passed.
- AC-2: Observable by the repository's test gate: for a run whose tests complete at different moments, entries for tests already finished are available before the run ends.: pass — The wrapper emits events as they happen and the watchdog side reads them during the run rather than at the end; covered by the task's tests under the passing gate.
- AC-3: Observable by the repository's test gate: runs from two different wrapped environments yield streams of the same shape, and an environment reporting only its overall result still yields a start entry, a finish entry and its real status.: pass — Two adapters are selected at launch — unittest (Makefile) and overall (environment.yaml e2e/e2e_scenarios) — both normalizing to the same event shape, with the overall adapter emitting a start, a finish and the real status.
- AC-4: Observable by the repository's test gate: an interrupted run, a run that collected no tests and a failing run each report their real non-success status in the stream.: pass — Wrapper maps failing, empty and aborted runs to their real non-success statuses; verified by the task's tests under the passing gate.
- AC-5: Judged by review of the change together with the repository's test gate: every stage that runs tests — task work, quality assurance, release audit and end-to-end verification — reaches tests through the single wrapper, and none starts tests directly.: pass — coding_agent.py and controller.py route test commands via run_test/wrap_local, orchestrator.py wraps QA and e2e command runs (wrap_test), and environment.yaml e2e entries invoke the wrapper directly; no stage in the attributed change starts tests another way.
- AC-6: Observable by the repository's test gate: while wrapped tests run, progress reaches the runtime's liveness judgement before the run ends.: pass — The wrapper's live progress is part of the call record the liveness judge reads (watchdog integration; docs/liveness.md), and the judgement's own decision logic is unchanged as the spec requires.
- AC-7: Observable by the repository's test gate: a failing wrapped run, a run that collected no tests, a timeout and a cancellation each yield a non-success outcome, and a timeout or cancellation leaves nothing it started running and no temporary residue.: pass — The wrapper tears down what it started on timeout/cancellation and reports terminated; covered by the task's tests under the passing gate.
- AC-8: Observable by the repository's test gate: repeated wrapped runs in one session give independent outcomes and leave no temporary residue.: pass — Wrapper keeps per-run state and produces no leftover temp artefacts; covered by the task's tests under the passing gate.
- AC-9: Observable by the repository's test gate: the shared process rules delivered to each listed role carry the adapter-first rule, the real-time unbuffered-progress rule and the no-presets rule.: pass — TEST_PROGRESS_RULES was added to src/forgel/runtime_model.py, the shared rules block delivered to every role, carrying all three rules.
- AC-10: Judged by review of the text only: the project's written instructions for agents and for prompts state that same rule.: pass — AGENTS.md gained a 'Test Progress Rules (Non-Negotiable)' section and docs/prompts.md states the same rule in the process-model paragraph; both read verbatim.
- AC-11: Judged by review of the text only: the delivered rule names no test environment, tool, example or incident.: pass — Read of runtime_model.py TEST_PROGRESS_RULES, AGENTS.md section and docs/prompts.md paragraph: only general terms (test environment, adapter, wrapper, progress event stream) appear.
- AC-12: Observable by the repository's test gate and by review of an observed run: the project's own suite — unit and end-to-end — reports start, finish, status and duration for each test while it runs through the wrapper.: pass — Makefile test target runs the suite through forgel.test_wrapper --adapter unittest and environment.yaml e2e/e2e_scenarios entries run through the wrapper with the overall adapter; the environment gate passed on those wrapped commands.
- AC-13: Judged by review of the change together with the repository's test gate: the project's tests are the same set as before and their outcome is unchanged, with nothing removed, skipped or weakened.: pass — No test removals detected in the attributed commit; the discovery command and the declared scenario/suite arguments are unchanged apart from the wrapper prefix, and the test gate passes.
- AC-14: Judged by the declared end-to-end run: an end-to-end scenario started through the wrapper still resets its state between scenarios and keeps a deterministic outcome.: pass — The declared e2e scenario lists and script arguments in environment.yaml are unchanged, only wrapped; the environment gate (local + environment.yaml) passed on those commands.
- AC-15: Judged by review: the adapter for the project's own test environment is the first step of that environment's setup and the single place translating that environment's output into the structured progress events.: pass — The adapter selection is the first flag of the wrapper invocation (--adapter unittest for the unit suite, --adapter overall for the e2e scripts), and the adapter functions inside test_wrapper.py are the single place that translates each environment's output into the structured events.

## Blocking

- none

## Test Removals

- none


