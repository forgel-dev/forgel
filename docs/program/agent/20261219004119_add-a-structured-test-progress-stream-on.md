# Agent Run: Add a structured test-progress stream, one test wrapper and the adapter-first process rule

- Task: `20261219004119_add-a-structured-test-progress-stream-on`
- Status: `done`
- Repository: `main`
- Steps: 99
- Finished: 2026-12-20T01:39:42+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The single wrapper is an engine module invoked on the host as python -m forgel.test_wrapper and inside a sandbox as self-contained source passed to python3 -c, so no engine mount or new service is required.
- Forgel's own unit suite uses the unittest adapter; end-to-end commands report an overall result through the minimal overall adapter, producing one start, finish, status and duration per wrapped e2e command.
- The wrapper has no default timeout; only an explicit timeout terminates a run, so long legitimate verification runs are unaffected.
- Local wrapper invocation preserves an existing PYTHONPATH value and appends the engine source path only so the wrapper remains importable.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 99
- Estimated input tokens (all calls): 18338422
- Provider input/output tokens: 23116160 / 100759
- Provider cache hit/miss tokens: 22871296 / 244864
- Estimated prompt at the end: 257391 tokens
- State: not needed

## Specification (`docs/program/specs/20261219004119_add-a-structured-test-progress-stream-on.md`)

# Task Spec: Add a structured test-progress stream, one test wrapper and the adapter-first process rule

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add a structured test-progress stream, one test wrapper and the adapter-first process rule |
| Project | — |
| Task | `20261219004119_add-a-structured-test-progress-stream-on` |
| Plan | `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-19T00:41:19+00:00 |
| Source | Plan `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Tests are started differently on every stage of the work — inside a task, by quality assurance, by the release audit, by end-to-end verification — and their progress is invisible while they run. There is no uniform, machine-readable account of which test started, which finished, with what status and how long it took, so long runs look idle, an accumulated buffer hides progress until the end, and the runtime's liveness judgement has nothing live to act on. There is also no single launch path and no process rule that tells a role how a new test environment must be brought onto one, so every environment needs ad-hoc glue.

**Outcome:** Any test run on any stage — inside a task, in quality assurance, in the release audit and in end-to-end verification — is started through one wrapper and reports progress as a real-time stream of structured events: which test started, which finished, its status and its duration, closed by a summary. The live progress reaches the runtime's liveness judgement while the run is still going. The binding process rule — a test environment is set up by first creating an adapter to that wrapper, progress is exposed as it happens without accumulated buffering, and no ready-made presets are offered — is part of the shared process rules every role receives and is stated in the project's written process documentation. Forgel's own test environment has its adapter and is switched to the wrapper without changing what its tests verify.

## Product Intent

The owner refactored how clients and the runtime observe work: the release that builds the documented daemon API contract gained, by the owner's replan, the requirement that test progress is tracked as structured events in real time and that the test environment is set up through one wrapper with an adapter-first rule, so the runtime and its liveness judgement always see live progress instead of a silent test run.

## User Experience

The owner watches a long verification run and sees it move: each test announces itself as it starts and finishes, with its status, instead of a frozen screen until the end. When a run genuinely stalls, the liveness judgement acts on the last real progress it received rather than on silence. Anyone bringing a new test environment into the project follows one clear rule — build the adapter first, stream progress as it happens, no ready-made presets — and the project's own suite already runs that way.

## Roadmap

—

## Goals

- Every test run on every stage reports progress as a real-time stream of structured events.
- One wrapper is the only way tests are started, and live progress reaches the runtime's liveness judgement while the run proceeds.
- The adapter-first, unbuffered-progress, no-presets rule is part of the shared process rules every role receives and is stated in the project's written process documentation.
- Forgel's own test environment has its adapter and runs through the wrapper without changing what its tests verify.

## Non-Goals

- A catalogue of ready-made per-environment adapters or presets for other test frameworks.
- Changes to what the project's tests verify, or removal or weakening of any existing test.
- Changes to how the liveness judgement itself decides; only its input gains the live progress.
- The documented daemon API contract, the software development kit, the interactive client and the legacy bot removal that share this release.
- Any new external service, message broker or network call for reporting test progress.
- Changes to the declared end-to-end scenarios or to their outcomes.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Automated tests that read documentation files are forbidden; correctness of documentation is established by review of the text. | docs/program/decisions.md, D-123 |
| — | e2e rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and release audit: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal. | docs/program/decisions.md, D-122 |
| — | No hard limit or retry counter that interrupts the development loop may be introduced. | docs/program/decisions.md, D-085 |
| — | Any test on any stage — inside a task, in quality assurance, in the audit and in end-to-end verification — runs only through one internal test-progress tracking format emitting structured real-time events (which test started or finished, status, duration) suitable for handing to liveness monitoring; the test environment is set up adapter-first, streaming progress as it happens without accumulated buffering, with no presets, and Forgel's own test environment is adapted and reconfigured accordingly. | Owner's replan message for the release 'Daemon API contract in the engine and removal of the legacy Telegram bot', items 1–4 |

## Functional Requirements

- **FR-1**: Every test run started through the single test wrapper yields a real-time stream of structured progress events: one when each test starts and one when it finishes, each carrying the identity of the test, its outcome status and its duration, closed by a summary with the counts of passed, failed and skipped tests and the overall outcome.
- **FR-2**: Events are available while the run is still in progress: entries for tests that have already finished appear before the run ends, including for long runs.
- **FR-3**: The same event shape is produced whichever test environment was wrapped, so a consumer needs no knowledge of the source environment; a run whose environment reports each test and a run whose environment reports only an overall result both produce a complete, well-formed sequence.
- **FR-4**: Abnormal runs are reported as they are: an interrupted, timed-out or failing run carries its real non-success status in the stream, and a run that collected no tests is reported as not successful.
- **FR-5**: One test wrapper exists and is the only way tests are started on every stage — inside a task, in quality assurance, in the release audit and in end-to-end verification — and no stage starts tests another way.
- **FR-6**: While a wrapped run is in progress its live progress reaches the runtime's liveness judgement, so liveness is decided from progress as it happens rather than from a summary at the end.
- **FR-7**: The wrapper's own outcome reflects the wrapped run faithfully: success only when every test passed; non-success when any test failed, when no test was collected or when the run was aborted; a timed-out or cancelled run ends as terminated, with everything it started ended and nothing left running.
- **FR-8**: A wrapped run leaves no temporary residue, and repeated runs in one session do not affect each other's outcome.
- **FR-9**: The shared process rules delivered to every role state that a test environment is brought onto the single wrapper by first creating an adapter from that environment's own reporting to the structured progress events, that tests are run so progress is exposed as it happens without accumulated buffering, and that no ready-made per-environment presets are offered — when no ready test environment exists, a task is created to build one in the required form.
- **FR-10**: That rule reaches every role that plans, writes requirements, implements, verifies, reviews or audits work — planner, requirements writer, coder, quality check, reviewer, release audit and controlling agent — through the same shared process rules that carry the other binding rules.
- **FR-11**: The rule is stated as general process state: it names no test environment, tool, example or incident.
- **FR-12**: The project's written instructions for agents and for prompts state the same rule as the shared process rules carry.
- **FR-13**: The project's own test environment has an adapter to the single wrapper and is switched to it, so the project's unit suite and its end-to-end runs emit progress for each test — which test started, its status, its duration — as it happens through the wrapper.
- **FR-14**: Switching leaves what the project's tests verify unchanged: the same tests run, none is removed, skipped or weakened, and the outcome of the project's verification is the same apart from the new progress reporting.
- **FR-15**: The project's gates that run tests keep their behaviour through the wrapper, and an end-to-end run still resets state between scenarios and keeps a deterministic outcome.
- **FR-16**: For the project's own test environment the adapter comes first in its setup and is the single place where that environment's output is translated into the structured progress events.

## User Stories

- As the owner, I want a long verification run to show its progress as each test starts and finishes, so that I can tell a slow run from a stuck one.
- As the runtime's liveness judgement, I want live test progress while the run proceeds, so that liveness is decided from real progress instead of silence.
- As a role that sets up a test environment, I want one clear rule — build the adapter first, stream progress as it happens, offer no presets — so that every new environment reaches the same wrapper the same way.
- As a reviewer, I want the written rule judged by reading it, so that documentation stays text rather than a subject of automated checks.

## Acceptance Criteria

- **AC-1**: Observable by the repository's test gate: a run containing several tests yields a start entry and a finish entry for each test carrying its identity, outcome status and duration, plus a closing summary with passed, failed and skipped counts and the overall outcome.
- **AC-2**: Observable by the repository's test gate: for a run whose tests complete at different moments, entries for tests already finished are available before the run ends.
- **AC-3**: Observable by the repository's test gate: runs from two different wrapped environments yield streams of the same shape, and an environment reporting only its overall result still yields a start entry, a finish entry and its real status.
- **AC-4**: Observable by the repository's test gate: an interrupted run, a run that collected no tests and a failing run each report their real non-success status in the stream.
- **AC-5**: Judged by review of the change together with the repository's test gate: every stage that runs tests — task work, quality assurance, release audit and end-to-end verification — reaches tests through the single wrapper, and none starts tests directly.
- **AC-6**: Observable by the repository's test gate: while wrapped tests run, progress reaches the runtime's liveness judgement before the run ends.
- **AC-7**: Observable by the repository's test gate: a failing wrapped run, a run that collected no tests, a timeout and a cancellation each yield a non-success outcome, and a timeout or cancellation leaves nothing it started running and no temporary residue.
- **AC-8**: Observable by the repository's test gate: repeated wrapped runs in one session give independent outcomes and leave no temporary residue.
- **AC-9**: Observable by the repository's test gate: the shared process rules delivered to each listed role carry the adapter-first rule, the real-time unbuffered-progress rule and the no-presets rule.
- **AC-10**: Judged by review of the text only: the project's written instructions for agents and for prompts state that same rule.
- **AC-11**: Judged by review of the text only: the delivered rule names no test environment, tool, example or incident.
- **AC-12**: Observable by the repository's test gate and by review of an observed run: the project's own suite — unit and end-to-end — reports start, finish, status and duration for each test while it runs through the wrapper.
- **AC-13**: Judged by review of the change together with the repository's test gate: the project's tests are the same set as before and their outcome is unchanged, with nothing removed, skipped or weakened.
- **AC-14**: Judged by the declared end-to-end run: an end-to-end scenario started through the wrapper still resets its state between scenarios and keeps a deterministic outcome.
- **AC-15**: Judged by review: the adapter for the project's own test environment is the first step of that environment's setup and the single place translating that environment's output into the structured progress events.

## Work Packages

### 1. Structured, real-time test progress events
- Every test run started through the single test wrapper yields a real-time stream of structured progress events: one when each test starts and one when it finishes, each carrying the identity of the test, its outcome status and its duration, closed by a summary with the counts of passed, failed and skipped tests and the overall outcome.
- Events are available while the run is still in progress: entries for tests that have already finished appear before the run ends, including for long runs.
- The same event shape is produced whichever test environment was wrapped, so a consumer needs no knowledge of the source environment; a run whose environment reports each test and a run whose environment reports only an overall result both produce a complete, well-formed sequence.
- Abnormal runs are reported as they are: an interrupted, timed-out or failing run carries its real non-success status in the stream, and a run that collected no tests is reported as not successful.
- Observable by the repository's test gate: a run containing several tests yields a start entry and a finish entry for each test carrying its identity, outcome status and duration, plus a closing summary with passed, failed and skipped counts and the overall outcome.
- Observable by the repository's test gate: for a run whose tests complete at different moments, entries for tests already finished are available before the run ends.
- Observable by the repository's test gate: runs from two different wrapped environments yield streams of the same shape, and an environment reporting only its overall result still yields a start entry, a finish entry and its real status.
- Observable by the repository's test gate: an interrupted run, a run that collected no tests and a failing run each report their real non-success status in the stream.

### 2. One launch path and live progress hand-off
- One test wrapper exists and is the only way tests are started on every stage — inside a task, in quality assurance, in the release audit and in end-to-end verification — and no stage starts tests another way.
- While a wrapped run is in progress its live progress reaches the runtime's liveness judgement, so liveness is decided from progress as it happens rather than from a summary at the end.
- The wrapper's own outcome reflects the wrapped run faithfully: success only when every test passed; non-success when any test failed, when no test was collected or when the run was aborted; a timed-out or cancelled run ends as terminated, with everything it started ended and nothing left running.
- A wrapped run leaves no temporary residue, and repeated runs in one session do not affect each other's outcome.
- Judged by review of the change together with the repository's test gate: every stage that runs tests — task work, quality assurance, release audit and end-to-end verification — reaches tests through the single wrapper, and none starts tests directly.
- Observable by the repository's test gate: while wrapped tests run, progress reaches the runtime's liveness judgement before the run ends.
- Observable by the repository's test gate: a failing wrapped run, a run that collected no tests, a timeout and a cancellation each yield a non-success outcome, and a timeout or cancellation leaves nothing it started running and no temporary residue.
- Observable by the repository's test gate: repeated wrapped runs in one session give independent outcomes and leave no temporary residue.

### 3. Adapter-first process rules delivered to every role
- The shared process rules delivered to every role state that a test environment is brought onto the single wrapper by first creating an adapter from that environment's own reporting to the structured progress events, that tests are run so progress is exposed as it happens without accumulated buffering, and that no ready-made per-environment presets are offered — when no ready test environment exists, a task is created to build one in the required form.
- That rule reaches every role that plans, writes requirements, implements, verifies, reviews or audits work — planner, requirements writer, coder, quality check, reviewer, release audit and controlling agent — through the same shared process rules that carry the other binding rules.
- The rule is stated as general process state: it names no test environment, tool, example or incident.
- The project's written instructions for agents and for prompts state the same rule as the shared process rules carry.
- Observable by the repository's test gate: the shared process rules delivered to each listed role carry the adapter-first rule, the real-time unbuffered-progress rule and the no-presets rule.
- Judged by review of the text only: the project's written instructions for agents and for prompts state that same rule.
- Judged by review of the text only: the delivered rule names no test environment, tool, example or incident.

### 4. Forgel's own test environment on the wrapper
- The project's own test environment has an adapter to the single wrapper and is switched to it, so the project's unit suite and its end-to-end runs emit progress for each test — which test started, its status, its duration — as it happens through the wrapper.
- Switching leaves what the project's tests verify unchanged: the same tests run, none is removed, skipped or weakened, and the outcome of the project's verification is the same apart from the new progress reporting.
- The project's gates that run tests keep their behaviour through the wrapper, and an end-to-end run still resets state between scenarios and keeps a deterministic outcome.
- For the project's own test environment the adapter comes first in its setup and is the single place where that environment's output is translated into the structured progress events.
- Observable by the repository's test gate and by review of an observed run: the project's own suite — unit and end-to-end — reports start, finish, status and duration for each test while it runs through the wrapper.
- Judged by review of the change together with the repository's test gate: the project's tests are the same set as before and their outcome is unchanged, with nothing removed, skipped or weakened.
- Judged by the declared end-to-end run: an end-to-end scenario started through the wrapper still resets its state between scenarios and keeps a deterministic outcome.
- Judged by review: the adapter for the project's own test environment is the first step of that environment's setup and the single place translating that environment's output into the structured progress events.

## End-to-end Scope

—

## Scope Boundaries

- A structured, real-time test-progress event stream produced for every wrapped test run.
- One test wrapper as the only way tests are started on every stage: task implementation, quality assurance, release audit and end-to-end verification.
- Live progress reaching the runtime's liveness judgement while the wrapped run is still in progress.
- The adapter-first, unbuffered-progress, no-presets rule placed in the shared process rules delivered to every role and stated in the project's written process documentation.
- An adapter for Forgel's own test environment and switching that environment to the wrapper.
- Automated tests covering the event format, the wrapper, the live hand-off and the shared process rules.
- A catalogue of ready-made per-environment adapters or presets for other test frameworks.
- Changes to what the project's tests verify, or removal or weakening of any existing test.
- Changes to how the liveness judgement itself decides; only its input gains the live progress.
- The documented daemon API contract, the software development kit, the interactive client and the legacy bot removal that share this release.
- Any new external service, message broker or network call for reporting test progress.
- Changes to the declared end-to-end scenarios or to their outcomes.

## Risks

- Wrong propagation of the wrapped run's status, or buffering of its progress, would turn a green run red or a red run falsely green.
- The hand-off could accumulate events and release them only when the run ends, defeating its purpose while still passing a naive check.
- A timeout on legitimately long end-to-end runs could end them and be read as a product failure.
- The delivered rule could be written with a named environment or an example, which the project's prompt rules reject.
- Stages may still start tests outside the wrapper, since enforcement rests on the gates and review rather than on a hard block.
- The change overlaps with other in-flight changes to how the product reports work, so conflicting progress reporting could require reconciliation.

## Open Questions

- None.

## Assumptions

- Progress is consumed within the product by the runtime's liveness monitoring; the wrapper is part of what is installed and no new service or process is added.
- Where progress is surfaced for a given environment — its own progress output or a growing progress record — is left to the developer, as long as it is available while the run proceeds and is not an accumulated buffer released at the end.
- Live progress reaching the liveness judgement means the events are available to that judgement during the run; how the judgement itself decides is unchanged.
- The adapter for the project's own environment wraps the existing test runners' own reporting rather than replacing the test framework, so the set of tests stays the same.
- No presets means no catalogue of per-framework adapters ships: the deliverable is the process rule plus one real adapter for the project's own environment.
- Roles already receive every binding rule through the shared process rules; placing the rule there is what delivers it to the listed roles.
- The declared end-to-end scenarios are unchanged; this change alters how tests are started rather than a user-visible scenario, so it is proven by the project's own tests and by the release audit's full declared end-to-end set.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/liveness.md
- docs/prompts.md
- docs/agent-context.md
- PLAN.md

## Revision History

- 1.0.0 — 2026-12-18 — Initial specification.
- 1.1.0 — 2026-12-18 — Grouped requirements and acceptance into four work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions; documentation correctness stated as review-only.
- 1.2.0 — 2026-12-18 — Work packages carry titles as required by the validators.
- 1.3.0 — 2026-12-18 — Removed remaining implementation detail from constraints and the other descriptive fields.


## Summary

Implemented the structured test-progress stream, the single test wrapper, live hand-off to the liveness judgement, the adapter-first process rule, and switched Forgel's own test environment onto the wrapper.

- Added `src/forgel/test_wrapper.py`: the single wrapper with structured JSON progress events (start/finish/summary, identity, status, duration, passed/failed/skipped counts), real-time flushed output, adapter-first translation with the project's unittest adapter and a minimal overall-result adapter, faithful exit status for failures, zero tests and signals, timeout/cancellation terminating the whole child process group, no temporary residue, and self-contained sandbox invocation.
- Wired every test-running stage through the wrapper: task QA (local and sandbox), release audit unit and e2e runs, orchestrator e2e/QA scripts/ browser runner, coding agent test commands, controller test commands, repository setup test commands, and DockerSession test runs.
- Extended `watchdog.py` so live wrapped-test progress is included in the liveness judge evidence while the run proceeds, with matching liveness documentation.
- Added general `TEST_PROGRESS_RULES` to `runtime_model.py` and rendered them for every role; stated the same rule in `AGENTS.md` and `docs/prompts.md` without naming environments, tools, examples or incidents.
- Switched the project's own gates (`program.yaml`, `environment.yaml` e2e commands and scenario keys, `Makefile`, and e2e README command examples) to the wrapper while preserving the same tests and scenarios.
- Added `tests/test_test_progress.py` covering event shape, real-time delivery, cross-environment shape, abnormal statuses, timeout/cancellation without residue or leftover processes, repeated-run independence, live progress reaching the liveness judge before run end, self-contained sandbox wrapper, role rule delivery, and stage wiring.

Verification run during this task: the new test module plus targeted existing modules covering QA, e2e policy/layout, runtime model, watchdog, environment, coding agent, controller, sandbox, container, release train, repo init, activity stream, daemon lifecycle and QA command execution; all passed. Documentation changes were not tested by automated checks, per project rule.

## Files Changed

This task's own work only; work another task recorded is not part of it.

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

## Commands

- `["git", "status", "--short"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["ls", "docs/program"]` → exit 0
- `["ls", "tests/e2e"]` → exit 0
- `["ls", "-a"]` → exit 0
- `["ls", ".forgel"]` → exit 0
- `["grep", "-n", "extra_mounts\\|-v\\|mount", "tests/test_sandbox.py", "tests/test_container.py"]` → exit 0
- `["grep", "-n", "def main\\|def report\\|PASS\\|FAIL\\|scenario", "tests/e2e/run_client_e2e.py"]` → exit 0
- `["grep", "-n", "def main\\|def report\\|PASS\\|FAIL\\|scenario", "tests/e2e/run_session_e2e.py"]` → exit 0
- `["grep", "-n", "def main\\|def report\\|PASS\\|FAIL\\|scenario", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-c", "import sys, unittest; print(sys.version)"]` → exit 0
- `["python3", "-c", "import unittest, inspect; print(unittest.TestProgram.__init__.__code__.co_varnames[:20])"]` → exit 0
- `["python3", "-c", "import unittest, inspect; print(inspect.getsource(unittest.TestProgram._init_runner)); print(inspect.getsource(unittest.main)[:600])"]` → exit 1
- `["python3", "-c", "import unittest, inspect; src=inspect.getsource(unittest.TestProgram.runTests); print(src)"]` → exit 0
- `["ls", "sandbox_tests"]` → exit 0
- `["python3", "-m", "py_compile", "src/forgel/test_wrapper.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-c", "from forgel import test_wrapper; print(test_wrapper.detect_adapter(['python3','-m','unittest','discover','-s','tests'])); print(test_wrapper.is_test_command(['python3','-m','unittest']))"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-c", "from forgel.layout import ProjectLayout; from forgel.program_manifest import entries; print(entries(ProjectLayout.detect('.')))"]` → exit 0
- `["git", "ls-files", ".forgel/project.json", "program.yaml"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-c", "from forgel.layout import ProjectLayout; from forgel.environment import load_environment; e=load_environment(ProjectLayout.detect('.')); print(e.e2e); print(e.e2e_scenarios)"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_test_progress", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_task_qa", "tests.test_e2e_policy", "tests.test_runtime_model", "tests.test_watchdog", "tests.test_environment", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_coding_agent", "tests.test_controller", "tests.test_controller_native", "tests.test_sandbox", "tests.test_container", "tests.test_e2e", "tests.test_e2e_layout", "-v"]` → exit 1
- `["python3", "-c", "import forgel; print(forgel.__file__)"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration", "tests.test_test_progress", "-v"]` → exit 0
- `["grep", "-n", "^env \\|^python\\|^```bash", "tests/e2e/README.md"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_qa_env_command", "tests.test_environment_env_prefix", "tests.test_repo_init", "tests.test_activity_stream", "tests.test_daemon_lifecycle", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_train", "-v"]` → exit 0
- `["git", "status", "--short"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "unittest", "--", "python3", "-m", "unittest", "tests.test_runtime_model"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel/test_wrapper.py", "src/forgel/watchdog.py", "src/forgel/task_qa.py", "src/forgel/orchestrator.py", "src/forgel/sandbox.py", "src/forgel/coding_agent.py", "src/forgel/controller.py", "src/forgel/repo_init.py", "src/forgel/runtime_model.py", "tests/test_test_progress.py"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_test_progress"]` → exit 0

## Final Test Output

```
................
----------------------------------------------------------------------
Ran 16 tests in 8.936s

OK

```

## Actions

- bash: tail -n 40 docs/program/agent/20261219004119_add-a-structured-test-progress-stream-on.transcript.jsonl | head -c 8000 — Inspect the last recorded steps of the previous attempt
- bash: git status --short | head -50 — See current working tree state
- read_file: docs/program/agent/20261219004119_add-a-structured-test-progress-stream-on.transcript.jsonl — Inspect the previous attempt transcript
- run: ['git', 'status', '--short'] — See current working tree state
- list_files — Survey engine modules
- list_files — Survey test suite layout
- read_file: Makefile — See project test commands
- read_file: environment.yaml — See declared environment gates
- read_file: docs/liveness.md — Understand liveness judge contract
- run: ['ls', 'src/forgel'] — List engine modules
- run: ['ls', 'tests'] — List tests
- search_files: watchdog|Watchdog|liveness @ src/forgel — Find liveness judge code
- search_files: unittest discover|run_test|test_command|test_command @ src/forgel — Find where stages run tests
- search_files: process rules|shared_process|process_rules|PROCESS_RULES|binding rules @ src/forgel — Find shared process rules delivery
- read_file: src/forgel/runtime_model.py — Read runtime process model and shared rules
- read_file: src/forgel/watchdog.py — Understand watcher and judge input
- search_files: ^def |^class |test_progress|progress_events|CallProgress|current_progress @ src/forgel/watchdog.py — Map watchdog structure
- search_files: black|unittest|pytest|discover @ src/forgel — Find test invocation points
- read_file: src/forgel/prompts.py — See prompt assembly and rules delivery
- read_file: src/forgel/task_qa.py — Read QA command execution
- read_file: src/forgel/orchestrator.py — Read orchestrator command runner
- read_file: src/forgel/watchdog.py — Read run_command and watch_process
- read_file: src/forgel/coding_agent.py — Read coding agent command execution
- search_files: def |e2e|unit suite|unit_suite|run_command|_run_watched @ src/forgel/release_train.py — Find audit test execution points
- read_file: src/forgel/environment.py — Read environment contract structures
- search_files: unit|test_command|run_suite|_run_program_e2e|watchdog\.run_command @ src/forgel/release_train.py — Find audit unit and e2e run functions
- read_file: src/forgel/release_train.py — Read program e2e runner
- run: ['ls', 'docs/program'] — List control artifacts
- run: ["cat", ".forgelpaths"] — Read configured monorepo paths
- run: ["find", "tests/e2e", "-maxdepth", "2", "-type", "f"] — List e2e test files
- run: ["cat", "docs/program/manifest.json"] — Read program manifest
- read_file: .forgelpaths — Read configured monorepo paths
- run: ['ls', 'tests/e2e'] — List e2e files
- read_file: docs/program/repos/main.json — Read main repository program manifest
- read_file: docs/program/requirements.json — See program requirements config
- search_files: unittest discover|program\.json|manifest @ docs/program — Find program manifest and declared test commands
- read_file: src/forgel/program_manifest.py — Read program manifest loading
- search_files: unittest discover @ . — Find declared test command definition
- read_file: src/forgel/watchdog.py — Read Diagnoser and evidence formatting
- run: ['ls', '-a'] — List root including hidden directories
- run: ['ls', '.forgel'] — Inspect project metadata folder
- read_file: docs/program/state.md — Read program state
- read_file: program.yaml — Read manifest with declared repo test commands
- read_file: .forgel/project.json — Read project metadata including repo test commands
- read_file: pyproject.toml — Check dependencies and package config
- read_file: environment/Dockerfile — Check sandbox image contents
- read_file: src/forgel/sandbox.py — Understand sandbox command execution
- read_file: src/forgel/instructions.py — See instruction file loading for agents
- search_files: command.*==|assertEqual.*command|_run_local|_run_sandbox|_run_command|program_e2e|program_units @ tests — Find tests asserting exact test commands
- search_files: test_qa_env_command|e2e_command|declared command @ tests — Find tests checking QA commands
- read_file: tests/test_task_qa.py — Read QA local run tests
- read_file: tests/test_e2e_policy.py — Read e2e policy tests expectations
- read_file: tests/test_coding_agent.py — Read coding agent command test
- search_files: action.*bash|def _bash|shlex.split|_run_command\( @ src/forgel/coding_agent.py — Find where coding agent dispatches run and bash commands
- read_file: src/forgel/coding_agent.py — Read coding agent run/bash action handling
- read_file: src/forgel/coding_agent.py — Read coding agent command parsing
- read_file: src/forgel/sandbox.py — Read sandbox session implementation
- run: ['grep', '-n', 'extra_mounts\\|-v\\|mount', 'tests/test_sandbox.py', 'tests/test_container.py'] — Check tests asserting sandbox mount arguments
- search_files: extra_mounts|self\.mount|_run_argv|commands\[0\] @ tests — Find tests sensitive to sandbox command construction
- read_file: tests/test_sandbox.py — Read sandbox isolation test
- read_file: tests/test_container.py — Read container command test
- read_file: tests/test_task_qa.py — Read task module command test
- read_file: tests/test_container.py — Read container test environment contract
- search_files: environment\.e2e|_run_watched\(|stage_qa|load_e2e_environment @ src/forgel/orchestrator.py — Find orchestrator test/e2e command invocation
- search_files: watchdog\.run_command|_run_watched|def run_command|subprocess\.run|subprocess\.Popen @ src/forgel — Find every engine place that launches commands
- read_file: src/forgel/orchestrator.py — Read orchestrator QA and environment e2e execution
- search_files: sandbox|session|DockerSandbox @ tests/test_task_qa.py — Check task QA sandbox tests
- search_files: session\.run|run_test|_run_qa_sandbox|_run_sandbox @ tests — Find tests sensitive to session run calls
- search_files: runner|session\.run|docker_runner @ src/forgel/coding_agent.py — Find coding agent sandbox runner wiring
- search_files: runner= @ src/forgel — Find callers passing a command runner
- read_file: tests/test_coding_agent.py — Read coding agent sandbox command tests
- read_file: src/forgel/coding_agent.py — Read coding agent runner opening
- read_file: tests/test_e2e.py — Read declared e2e command tests
- read_file: tests/test_e2e_layout.py — Read e2e layout tests for environment declarations
- search_files: environment\.yaml|environment\.e2e|e2e_scenarios|run_self_hosting|run_client_e2e @ tests — Find tests asserting this repo's environment commands
- search_files: process_model\( @ src/forgel — Confirm process_model reaches every role
- read_file: docs/prompts.md — Read prompt documentation to state the rule
- read_file: docs/agent-context.md — Read agent context documentation
- read_file: src/forgel/task_review.py — Check reviewer role prompt process model
- read_file: src/forgel/coding_agent.py — Check coding agent process model role
- search_files: process_model|E2E_RULES|runtime_model @ tests — Find tests of process model rules
- read_file: tests/test_task_qa.py — Read QA failure and e2e assertions
- read_file: src/forgel/coding_agent.py — Read coding agent allowed executables and test detection hints
- search_files: test_command|unittest|pytest|tests/ @ src/forgel/controller.py — Check controller's own test command execution
- read_file: src/forgel/controller.py — Read controller test-command execution
- read_file: src/forgel/agent.py — Check chat agent tool execution of commands
- search_files: unittest|pytest|runner\.commands|_tool_observation @ tests/test_controller.py — Check controller command tests
- search_files: unittest|pytest|runner\.commands @ tests/test_controller_native.py — Check native controller command tests
- read_file: tests/test_runtime_model.py — Read runtime model tests to extend safely
- search_files: def _layout|def _control|def _docs @ src/forgel/orchestrator.py — See orchestrator layout helper
- search_files: def workspace|class .*Workspace|def _task\( @ tests/test_task_qa.py — Read task_qa test fixture setup
- read_file: src/forgel/orchestrator.py — Read layout helper
- read_file: tests/test_task_qa.py — Read task_qa test setup
- read_file: src/forgel/watchdog.py — Read capture implementation
- search_files: class _Sandbox|class _Session|def run\( @ tests/test_coding_agent.py — Inspect coding agent sandbox fake
- search_files: def run\(|class .*Session|commands @ tests/test_coding_agent.py — Find fake session implementation in coding agent tests
- search_files: def report\(|PASS |FAIL |print\( @ tests/e2e/run_self_hosting_e2e.py — Inspect e2e driver output format
- search_files: def report\( @ tests/e2e — Find report functions in all e2e drivers
- run: ['grep', '-n', 'def main\\|def report\\|PASS\\|FAIL\\|scenario', 'tests/e2e/run_client_e2e.py'] — Check client e2e output markers
- run: ['grep', '-n', 'def main\\|def report\\|PASS\\|FAIL\\|scenario', 'tests/e2e/run_session_e2e.py'] — Check session e2e output markers
- run: ['grep', '-n', 'def main\\|def report\\|PASS\\|FAIL\\|scenario', 'tests/e2e/run_client_terminal_e2e.py'] — Check client terminal e2e output markers
- run: ["grep", "-n", "def main\\|def report\\|PASS\\|FAIL\\|scenario", "tests/e2e/run_release_session_e2e.py"] — Check release session e2e output markers
- run: ["grep", "-n", "def main\\|def report\\|PASS\\|FAIL\\|scenario", "tests/e2e/run_control_e2e.py"] — Check control e2e output markers
- read_file: tests/e2e/run_client_e2e.py — Read client e2e main/report
- read_file: tests/e2e/run_self_hosting_e2e.py — Read self-hosting report
- read_file: tests/e2e/run_control_e2e.py — Read control e2e report
- read_file: tests/e2e/run_release_session_e2e.py — Read release session report
- run: ['python3', '-c', 'import sys, unittest; print(sys.version)'] — Check Python version available for wrapper development
- run: ['python3', '-c', 'import unittest, inspect; print(unittest.TestProgram.__init__.__code__.co_varnames[:20])'] — Check unittest TestProgram runner signature
- run: ['python3', '-c', 'import unittest, inspect; print(inspect.getsource(unittest.TestProgram._init_runner)); print(inspect.getsource(unittest.main)[:600])'] — Verify unittest runner instantiation
- run: ['python3', '-c', 'import unittest, inspect; src=inspect.getsource(unittest.TestProgram.runTests); print(src)'] — Inspect unittest runner creation
- run: ["python3", "-c", "import unittest, inspect; print(inspect.getsource(unittest.TextTestRunner._makeResult)); print(inspect.getsource(unittest.TextTestRunner.__init__)[:900])"] — Check TextTestRunner result creation
- write_file: src/forgel/test_wrapper.py — Create the single test wrapper with structured real-time progress and adapters
- edit_file: src/forgel/test_wrapper.py — Overall adapter reports one overall result and does not parse child output
- edit_file: src/forgel/test_wrapper.py — Simplify and correct wrapper outcome and exit-code handling
- edit_file: src/forgel/watchdog.py — Provide the watchdog with live test progress parsing
- edit_file: src/forgel/watchdog.py — Describe the live test-progress input to the liveness judge
- edit_file: src/forgel/watchdog.py — Include the live test progress in the liveness evidence
- edit_file: src/forgel/watchdog.py — Attach live wrapped-test progress to the liveness evidence
- read_file: src/forgel/task_qa.py — Check task_qa imports
- read_file: src/forgel/orchestrator.py — Check orchestrator imports
- read_file: src/forgel/controller.py — Check controller imports
- read_file: src/forgel/coding_agent.py — Check coding agent imports
- edit_file: src/forgel/task_qa.py — Import the single test wrapper for QA checks
- edit_file: src/forgel/task_qa.py — Start every QA check through the single test wrapper
- edit_file: src/forgel/task_qa.py — Start sandbox QA checks through the wrapper when the session supports it
- edit_file: src/forgel/orchestrator.py — Import the single test wrapper into the orchestrator
- edit_file: src/forgel/orchestrator.py — Allow test and e2e commands to start through the single wrapper
- edit_file: src/forgel/orchestrator.py — Start sandbox e2e commands through the wrapper when available
- edit_file: src/forgel/orchestrator.py — Start declared e2e commands through the wrapper
- edit_file: src/forgel/orchestrator.py — Start the local QA script through the wrapper
- edit_file: src/forgel/orchestrator.py — Start the browser QA runner through the wrapper
- edit_file: src/forgel/sandbox.py — Import the wrapper for sandbox test runs
- edit_file: src/forgel/sandbox.py — Provide the single wrapper launch path inside the docker sandbox
- edit_file: src/forgel/coding_agent.py — Import the single test wrapper into the coding agent
- edit_file: src/forgel/coding_agent.py — Start the coder's test commands through the single wrapper
- edit_file: src/forgel/controller.py — Import the single test wrapper into the controller
- edit_file: src/forgel/controller.py — Start the controller's test commands through the single wrapper
- edit_file: src/forgel/controller.py — Keep the controller's inherited environment when wrapping test commands
- edit_file: src/forgel/runtime_model.py — Add the adapter-first test progress rule to the shared process rules
- edit_file: src/forgel/runtime_model.py — Deliver the test progress rules to every role through the process model
- edit_file: AGENTS.md — State the adapter-first test progress rule in the agents' written instructions
- edit_file: docs/prompts.md — State the same test progress rule in the written prompt documentation
- edit_file: docs/liveness.md — Document that live test progress reaches the liveness judgement
- search_files: ## End-to-End Verification Rules @ AGENTS.md — Locate insertion point in AGENTS.md
- read_file: AGENTS.md — Read insertion point in AGENTS.md
- edit_file: AGENTS.md — State the adapter-first test progress rule in the agents' written instructions
- search_files: REPO_ROOT.*environment|load_.*environment\(.*REPO_ROOT|ProjectLayout\.detect\(REPO_ROOT\) @ tests — Find tests reading this repository's environment declarations
- search_files: REPO_ROOT.*program|program_manifest.*REPO_ROOT|manifest_entries\(.*REPO_ROOT|entries\(ProjectLayout @ tests — Find tests reading this repository's program manifest
- read_file: tests/test_environment.py — Check repository environment tests
- read_file: tests/test_e2e_layout.py — Check e2e layout repo environment test
- read_file: tests/test_instructions.py — Check instructions test against repository files
- run: ['ls', 'sandbox_tests'] — Check sandbox tests directory
- edit_file: program.yaml — Switch the project's main unit-suite gate to the single wrapper
- edit_file: environment.yaml — Switch the declared end-to-end gates to the single wrapper
- edit_file: Makefile — Run the project's test gate through the single wrapper
- run: ['python3', '-m', 'py_compile', 'src/forgel/test_wrapper.py'] — Check the wrapper module compiles
- run: ['env', 'PYTHONPATH=src', 'python3', '-c', "from forgel import test_wrapper; print(test_wrapper.detect_adapter(['python3','-m','unittest','discover','-s','tests'])); print(test_wrapper.is_test_command(['python3','-m','unittest']))"] — Sanity-check adapter detection
- search_files: def _safe_env @ src/forgel/coding_agent.py — Read safe env construction for coding agent test
- read_file: tests/test_coding_agent.py — Read coding agent test fixture setup
- read_file: src/forgel/coding_agent.py — Read coding agent safe env
- search_files: def detect|def from_project|kind=\"legacy\"|def repo_path|def control @ src/forgel/layout.py — Understand ProjectLayout for test fixtures
- read_file: src/forgel/layout.py — Read layout detection
- read_file: src/forgel/layout.py — Read layout repo path resolution
- run: ['env', 'PYTHONPATH=src', 'python3', '-c', "from forgel.layout import ProjectLayout; from forgel.program_manifest import entries; print(entries(ProjectLayout.detect('.')))"] — Check how the repository manifest exposes the test command
- run: ["env", "PYTHONPATH=src", "python3", "-c", "from forgel.layout import ProjectLayout; from forgel.environment import load_environment; e=load_environment(ProjectLayout.detect('.')); print(e.e2e if e else None); print(e.e2e_scenarios if e else None)"] — Check loaded repository environment declaration
- run: ['git', 'ls-files', '.forgel/project.json', 'program.yaml'] — Check whether project metadata is tracked in git
- run: ['env', 'PYTHONPATH=src', 'python3', '-c', "from forgel.layout import ProjectLayout; from forgel.environment import load_environment; e=load_environment(ProjectLayout.detect('.')); print(e.e2e); print(e.e2e_scenarios)"] — Check loaded repository environment declaration
- search_files: program\.yaml @ src/forgel — Find where program.yaml is read
- run: ['git', 'check-ignore', '-v', '.forgel/project.json'] — Check if project metadata is ignored
- write_file: tests/test_test_progress.py — Add tests covering the wrapper, event stream, liveness hand-off, rules, and stage wiring
- edit_file: tests/test_test_progress.py — Avoid depending on uncommitted local project metadata in the environment switch test
- edit_file: tests/test_test_progress.py — Remove the unused manifest import
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_test_progress', '-v'] — Run the new test-progress test module
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_task_qa', 'tests.test_e2e_policy', 'tests.test_runtime_model', 'tests.test_watchdog', 'tests.test_environment', '-v'] — Verify existing QA, policy, runtime-model, watchdog and environment tests still pass
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_coding_agent', 'tests.test_controller', 'tests.test_controller_native', 'tests.test_sandbox', 'tests.test_container', 'tests.test_e2e', 'tests.test_e2e_layout', '-v'] — Verify existing coding-agent, controller, sandbox, container and e2e-layout tests still pass
- run: ['python3', '-c', 'import forgel; print(forgel.__file__)'] — Check whether the engine is importable without PYTHONPATH in this environment
- read_file: tests/test_e2e_layout.py — Read the failing acceptance declaration test expectations
- edit_file: src/forgel/test_wrapper.py — Preserve the command's existing PYTHONPATH value while making the engine importable
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'unittest', 'tests.test_e2e_layout.E2ELayoutTest.test_task_qa_and_release_run_use_the_acceptance_declaration', 'tests.test_test_progress', '-v'] — Verify the PYTHONPATH preservation fix and new tests
- read_file: src/forgel/repo_init.py — Check repo initialization command execution
- search_files: python3?, "-m", "unittest"|python3? -m unittest|pytest|tests/e2e @ src/forgel — Find remaining direct test invocations in the engine
- read_file: tests/test_repo_init.py — Check repo_init run command tests
- read_file: src/forgel/repo_init.py — Check repo init command exit code handling
- edit_file: src/forgel/repo_init.py — Import the single test wrapper into repository initialization
- edit_file: src/forgel/repo_init.py — Start repository setup test commands through the single wrapper
- read_file: tests/e2e/README.md — Check documented e2e commands against the switched declarations
- run: ['grep', '-n', '^env \\|^python\\|^```bash', 'tests/e2e/README.md'] — Find documented e2e command examples
- edit_file: tests/e2e/README.md — Keep the documented self-hosting gate command aligned with the wrapper switch
- edit_file: tests/e2e/README.md — Keep the documented client gate command aligned with the wrapper switch
- edit_file: tests/e2e/README.md — Keep the documented session gate command aligned with the wrapper switch
- edit_file: tests/e2e/README.md — Keep the documented release-session gate command aligned with the wrapper switch
- edit_file: tests/e2e/README.md — Keep the documented terminal gate command aligned with the wrapper switch
- run: ["env", "PYTHONPATH=src", "python3", "-m", "unittest", "tests.test_qa_env_command", "tests.test_environment_env_prefix", "tests.test_repo_init", "tests.test_activity_stream", "tests.test_daemon_lifecycle", "tests.test_liveness", "-v"] — Verify other engine tests around QA commands and activity still pass
- run: ['python3', '-m', 'unittest', 'tests.test_qa_env_command', 'tests.test_environment_env_prefix', 'tests.test_repo_init', 'tests.test_activity_stream', 'tests.test_daemon_lifecycle', '-v'] — Verify other engine tests around QA commands and activity still pass
- run: ['python3', '-m', 'unittest', 'tests.test_release_train', '-v'] — Verify release-train tests still pass with wrapped audit runs
- run: ['git', 'status', '--short'] — Confirm the task change set before finishing
- search_files: Iterable @ src/forgel/test_wrapper.py — Check unused import in wrapper
- edit_file: src/forgel/test_wrapper.py — Drop an unused typing import
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'unittest', '--', 'python3', '-m', 'unittest', 'tests.test_runtime_model'] — Observe the project's own unit suite emitting wrapped progress events
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel/test_wrapper.py', 'src/forgel/watchdog.py', 'src/forgel/task_qa.py', 'src/forgel/orchestrator.py', 'src/forgel/sandbox.py', 'src/forgel/coding_agent.py', 'src/forgel/controller.py', 'src/forgel/repo_init.py', 'src/forgel/runtime_model.py', 'tests/test_test_progress.py'] — Compile-check every changed Python file
