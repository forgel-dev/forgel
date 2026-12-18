# Agent Run: Carry the end-to-end launch declaration into the acceptance repository

- Task: `20261218102632_carry-the-end-to-end-launch-declaration-`
- Status: `done`
- Repository: `main`
- Steps: 123
- Finished: 2026-12-18T10:42:11+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The acceptance repository's declaration carries the launch fields only: `repo: e2e`, the image or build the working contract declares (the contract format requires one of them), the engine-installing setup, the e2e commands without the working repository's PYTHONPATH assignment, the named scenarios and the e2e requirements, plus non-PYTHONPATH env values. Product-stack declarations (services, ports, health, mounts, the working setup) stay in the working repository as required, so the acceptance declaration does not point at files the acceptance repository does not contain.
- The installed engine version in the preparation is the running engine's declared/released version, which already exists; no new distribution mechanics were introduced.
- The planner reads the project's end-to-end declaration via the existing `load_e2e_environment` (acceptance repository when present, working contract otherwise) so the program-e2e requirement still finds the declared commands after the working repository stops declaring runs; the QA stage's own reading and running from the acceptance repository remains the separate task.
- When the acceptance declaration already declares e2e runs, repeated preparation keeps it as written and only clears any e2e declarations left in the working repository.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 123
- Estimated input tokens (all calls): 12241055
- Provider input/output tokens: 17305882 / 80267
- Provider cache hit/miss tokens: 17169920 / 135962
- Estimated prompt at the end: 144164 tokens
- State: not needed

## Specification (`docs/program/specs/20261218102632_carry-the-end-to-end-launch-declaration-.md`)

# Task Spec: Carry the end-to-end launch declaration into the acceptance repository

## Document Information

| Field | Value |
|-------|-------|
| Feature | Carry the end-to-end launch declaration into the acceptance repository |
| Project | — |
| Task | `20261218102632_carry-the-end-to-end-launch-declaration-` |
| Plan | `20261218100338_on-control-extraction-carry-the-e2e-laun` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-18T10:26:32+00:00 |
| Source | Plan `20261218100338_on-control-extraction-carry-the-e2e-laun` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When a project's end-to-end scenarios live in their own acceptance repository — either because that location exists for them or because the control layer was separated out of the working repository — the declaration that launches those scenarios stays behind in the working repository. The declared scenarios then point at engine sources the acceptance repository does not contain, and nothing launches the scenarios from where they actually live. The writing side of the declaration has to follow the scenarios.

**Outcome:** The end-to-end launch declaration is written into the acceptance repository for every project whose scenarios live there: the declared end-to-end commands, the named scenarios each command exposes, the requirements those commands state, and a preparation step that installs the engine as an installed version. Afterwards the working repository's settings declare no end-to-end runs at all, so exactly one place launches the scenarios, while every other declaration and gate in those settings stays intact. A project whose scenarios live in the repository that owns the code keeps its declaration where it is, and the QA stage logic stays in the engine.

## Product Intent

Recorded decision D-077 and the roadmap item it produced: the end-to-end launch contract travels with the scenarios into the acceptance repository, the scenarios run from there against an installed engine version rather than the working repository's sources, and the QA stage logic stays in the engine. Control extraction must remain a local, contained operation whose result is a project that can be worked and verified without the working repository's sources.

## User Experience

After separating a project's control out of the working repository, or creating its own acceptance location, the owner sees the scenarios and the declaration that launches them in the acceptance repository: the commands, the named scenarios each exposes, the requirements they state, and a preparation step that installs the engine as an installed version. The working repository's settings no longer declare end-to-end runs, but everything else they declare is unchanged, so unrelated gates keep working. For a project whose scenarios live in the repository that owns the code — including the engine's own project — nothing is moved and the project's own declared run keeps passing.

## Roadmap

—

## Goals

- Exactly one place launches a project's end-to-end scenarios, and it is the repository where those scenarios live.
- The declaration carries the commands, the named scenarios each exposes, the requirements they state and a preparation step that installs the engine as an installed version.
- The working repository's settings stop declaring end-to-end runs while keeping every other declaration and gate.
- The QA stage logic stays in the engine.
- A project whose scenarios live in the repository that owns the code keeps its declaration and its declared run.
- The declared real run that separates a project's control proves the new declaration and fails on regression.

## Non-Goals

- Reading the acceptance repository's declaration during the QA stage and launching the commands from there — that is the reading side, owned separately; this task only writes.
- Moving any part of the QA stage logic into the acceptance repository or into any repository other than the engine.
- Changing, removing or narrowing any declaration of the working repository's settings other than its end-to-end runs.
- Moving the declaration for a project whose end-to-end scenarios live in the repository that owns the code.
- Changing how the engine or the client is obtained, installed or distributed.
- Re-shaping adoption, planning, task execution or release behaviour unrelated to the end-to-end launch declaration.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | On control extraction, the end-to-end launch declaration must follow the scenarios into the acceptance repository; end-to-end commands must run from there against an installed engine version rather than the working repository's engine sources; the QA stage logic stays in the engine; the current code must be checked before the change. | D-077 — owner's message, item 5a of the deferred follow-ups, recorded in docs/program/decisions.md |
| — | End-to-end tests follow the control layout: when control is combined with the code repository they live in a dedicated folder of that repository; when control is separate, or the project started with several repositories, they live in their own acceptance repository; splitting control moves the end-to-end folder into that repository; with end-to-end disabled no location is created, and enabling it creates one. | D-117 — recorded in FORGEL.md and AGENTS.md |

## Functional Requirements

- **FR-1**: When a project's end-to-end scenarios live in their own acceptance repository, whether that location is created for the first time or is produced by separating the control layer out of the working repository, the declaration that launches those scenarios is written into the acceptance repository.
- **FR-2**: The declaration written into the acceptance repository carries, in the same place, the declared end-to-end commands, the named scenarios each command exposes, the requirements those commands state, and the preparation step of the acceptance repository.
- **FR-3**: The preparation step written into the acceptance repository installs the engine as an installed version, so the declared scenarios are aimed at that installation and not at the working repository's engine sources.
- **FR-4**: The acceptance repository holds only that launch declaration; the QA stage logic remains in the engine.
- **FR-5**: Once the scenarios live in a separate acceptance repository, the working repository's settings declare no end-to-end commands, no named scenarios and no end-to-end requirements, so exactly one place launches the scenarios.
- **FR-6**: Every other declaration of the working repository's settings stays intact and is neither removed nor narrowed — the build and its environment, the preparation step, the services, the ports, the health declaration and the gates.
- **FR-7**: Preparing the same project again leaves exactly one declaration — the acceptance repository's — with no duplicate and nothing left behind in the working repository.
- **FR-8**: When a project's end-to-end scenarios live in the repository that owns the code, the end-to-end commands and named scenarios stay declared in that repository and that project's own declared run keeps working.

## User Stories

- As the owner, I want the end-to-end launch declaration to follow the scenarios into the acceptance repository so that the scenarios are launched from where they live.
- As the owner, I want the declared scenarios to be aimed at an installed engine version so that the acceptance repository does not depend on working-repository sources it does not contain.
- As the owner, I want the working repository's settings to stop declaring the end-to-end runs while keeping everything else they declare, so that unrelated gates continue to work.
- As the owner, I want the QA stage logic to stay in the engine so that the acceptance repository holds only the declaration.
- As the owner, I want a project whose scenarios live in the repository that owns the code — including Forgel itself — to keep its declaration and its own declared run.
- As the owner, I want the declared run that separates a project's control to prove the new declaration and to fail when it regresses.

## Acceptance Criteria

- **AC-1**: For a project whose scenarios are moved into a separate acceptance repository — both when that location is created and when the control layer is separated out — the acceptance repository's declaration exposes the end-to-end commands, the named scenarios each exposes, the requirements they state and the preparation step.
- **AC-2**: The preparation step in the acceptance repository installs the engine as an installed version, and the declared scenarios depend on no engine sources of the working repository.
- **AC-3**: No QA stage logic is present in the acceptance repository while the engine still performs the QA stage.
- **AC-4**: The declared end-to-end run that separates a project's control out of its working repository passes, and within it the separated project's acceptance repository holds the complete declaration while the working repository declares no end-to-end runs; the run has a deterministic, reliably verifiable outcome and resets its state between scenarios.
- **AC-5**: After the move, the working repository's settings contain no end-to-end commands, named scenarios or end-to-end requirements, and every other declaration they made — the build and its environment, the preparation step, the services, the ports, the health declaration and the gates — is unchanged.
- **AC-6**: Repeating the preparation of the same project leaves one declaration only, in the acceptance repository, with no duplicate and none in the working repository.
- **AC-7**: For a project whose end-to-end scenarios live in the repository that owns the code, including the engine's own project, the end-to-end commands and named scenarios stay declared in that repository unchanged and its own declared run still passes.

## Work Packages

### 1. Launch declaration in the acceptance repository
- When a project's end-to-end scenarios live in their own acceptance repository, whether that location is created for the first time or is produced by separating the control layer out of the working repository, the declaration that launches those scenarios is written into the acceptance repository.
- The declaration written into the acceptance repository carries, in the same place, the declared end-to-end commands, the named scenarios each command exposes, the requirements those commands state, and the preparation step of the acceptance repository.
- The preparation step written into the acceptance repository installs the engine as an installed version, so the declared scenarios are aimed at that installation and not at the working repository's engine sources.
- The acceptance repository holds only that launch declaration; the QA stage logic remains in the engine.
- For a project whose scenarios are moved into a separate acceptance repository — both when that location is created and when the control layer is separated out — the acceptance repository's declaration exposes the end-to-end commands, the named scenarios each exposes, the requirements they state and the preparation step.
- The preparation step in the acceptance repository installs the engine as an installed version, and the declared scenarios depend on no engine sources of the working repository.
- No QA stage logic is present in the acceptance repository while the engine still performs the QA stage.
- The declared end-to-end run that separates a project's control out of its working repository passes, and within it the separated project's acceptance repository holds the complete declaration while the working repository declares no end-to-end runs; the run has a deterministic, reliably verifiable outcome and resets its state between scenarios.

### 2. Working repository settings after the move
- Once the scenarios live in a separate acceptance repository, the working repository's settings declare no end-to-end commands, no named scenarios and no end-to-end requirements, so exactly one place launches the scenarios.
- Every other declaration of the working repository's settings stays intact and is neither removed nor narrowed — the build and its environment, the preparation step, the services, the ports, the health declaration and the gates.
- Preparing the same project again leaves exactly one declaration — the acceptance repository's — with no duplicate and nothing left behind in the working repository.
- After the move, the working repository's settings contain no end-to-end commands, named scenarios or end-to-end requirements, and every other declaration they made — the build and its environment, the preparation step, the services, the ports, the health declaration and the gates — is unchanged.
- Repeating the preparation of the same project leaves one declaration only, in the acceptance repository, with no duplicate and none in the working repository.

### 3. Combined layout keeps its declaration
- When a project's end-to-end scenarios live in the repository that owns the code, the end-to-end commands and named scenarios stay declared in that repository and that project's own declared run keeps working.
- For a project whose end-to-end scenarios live in the repository that owns the code, including the engine's own project, the end-to-end commands and named scenarios stay declared in that repository unchanged and its own declared run still passes.

## End-to-end Scope

—

## Scope Boundaries

- Writing the end-to-end launch declaration into the acceptance repository, both when that location is first created and when the control layer is separated out of the working repository.
- Carrying the declared end-to-end commands, the named scenarios each command exposes, the requirements those commands state, and the preparation step that installs the engine as an installed version.
- Removing the end-to-end runs from the working repository's settings once the scenarios live in a separate acceptance repository, while leaving every other declaration and gate intact.
- Keeping the declaration where it is for projects whose scenarios live in the repository that owns the code.
- Keeping the QA stage logic in the engine.
- Reading the acceptance repository's declaration during the QA stage and launching the commands from there — that is the reading side, owned separately; this task only writes.
- Moving any part of the QA stage logic into the acceptance repository or into any repository other than the engine.
- Changing, removing or narrowing any declaration of the working repository's settings other than its end-to-end runs.
- Moving the declaration for a project whose end-to-end scenarios live in the repository that owns the code.
- Changing how the engine or the client is obtained, installed or distributed.
- Re-shaping adoption, planning, task execution or release behaviour unrelated to the end-to-end launch declaration.

## Risks

- The preparation declared for the acceptance repository could reference an engine version that is not available yet; the installation must use an engine version that already exists at the time of the change, never one not yet produced.
- The declared run that separates a project's control may keep asserting only on the working repository and never observe the acceptance repository's declaration, leaving the new behaviour unproven; that run must observe the declaration, the installing preparation and the absence of end-to-end runs in the working repository.
- Removing too much from the working repository's settings could break unrelated gates; only the end-to-end declarations may be narrowed.
- Widening the writing side to the combined layout would strip the declaration from a project whose scenarios live in the repository that owns the code, including the engine's own project and its declared run.
- After this change the working repository declares no end-to-end runs for a separated project; any part of the QA stage that still reads the working repository's declaration will see nothing until the reading task lands, so the two tasks must stay together in order.
- A partial declaration — scenarios without their named cases or stated requirements — would leave the acceptance repository's declaration incomplete and unlaunchable.

## Open Questions

- None.

## Assumptions

- Both ways the separate acceptance location arises — creating it when the project's end-to-end scenarios are given their own repository, and separating the control layer out of the working repository — are in scope of this task's writing side.
- The working repository's settings are the project-level declarations of how it is built, prepared and verified, wherever those declarations live.
- The engine can already be obtained as an installed version; this task only declares that installation as the acceptance repository's preparation and introduces no new distribution mechanics.
- The requirements a scenario states and the named scenarios it exposes travel together with it as one declaration.
- Reading that declaration during the QA stage and launching the scenarios from the acceptance repository belongs to the following task; this task is judged by what the declaration contains and by the declared run that separates a project's control.
- The combined layout stays as today for the engine's own project, so the engine's own declared run and its named scenarios keep working unchanged.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/program/decisions.md
- environment.yaml

## Revision History

- 1.0.0 — initial specification: writing side of the end-to-end launch declaration for the acceptance repository, working-repository settings narrowed to end-to-end runs only, combined layout unchanged, QA stage logic kept in the engine.
- 1.1.0 — grouped requirements and acceptance criteria into cohesive work packages with at most four acceptance criteria each, and restated them as observable behaviour only.
- 1.2.0 — titled each work package and removed implementation-flavoured wording from requirements, acceptance, constraints, goals, user stories, risks and assumptions.


## Summary

The end-to-end launch declaration now travels with the scenarios into the acceptance repository on both paths, and the working repository stops declaring end-to-end runs while keeping every other declaration.

What changed:
- `src/forgel/e2e_layout.py`: added `write_launch_declaration`, which builds the acceptance repository's `environment.yaml` — the declared e2e commands (the working repository's `PYTHONPATH` env assignment removed), the named scenarios re-keyed to those commands, the `e2e_requires` the commands state, `repo: e2e`, and a `setup` that installs the engine as an installed version (`python -m pip install forgel==<running engine version>`) — commits it in the acceptance repository, and clears `e2e`/`e2e_scenarios`/`e2e_requires` from the working repository's contract, leaving its image/build, setup, services, ports, health, mounts and env intact. It is idempotent: when the acceptance declaration already declares e2e runs it is kept as written, and a repeated preparation leaves exactly one declaration with nothing in the working repository. `ensure_e2e_location` now writes the declaration when it creates the acceptance repository for the first time and repairs an existing one; the combined layout is untouched.
- `src/forgel/adopt.py`: control extraction uses the shared writer instead of its inline block, and commits the changed working repository contract along with the moved folder.
- `src/forgel/environment.py`: `render_environment` now emits `e2e_scenarios`, so a rendered declaration keeps the named scenarios each command exposes.
- `src/forgel/planner.py`: the planner reads the project's end-to-end declaration through the existing `load_e2e_environment` (acceptance repository when one exists, working contract otherwise), so a separated project whose working contract no longer declares e2e runs is not reported as missing its required program e2e.
- `tests/e2e/run_control_e2e.py`: the declared control-extraction run now also checks the acceptance repository's declaration (commands, named scenarios, engine-installing preparation without the working repository's source path), the emptied working repository settings with its own declarations intact, the absence of QA stage logic in the acceptance repository, and that preparing the project again keeps the single declaration. Its fixture declares a named scenario set and a working-repository source path so the move is exercised.
- Tests: `tests/test_e2e_layout.py` gained cases for a newly created acceptance repository, repeated preparation, the complete declaration on extraction, and the combined layout keeping its declaration; `tests/test_environment.py` covers rendering round-trip of named scenarios and requirements.
- `docs/engine-behaviour.md`: states where the launch declaration lives and that the working repository stops declaring end-to-end runs.

Verification: the new and affected unit tests pass (`python3 -m unittest tests.test_e2e_layout tests.test_environment tests.test_e2e`; also ran `tests.test_adopt`, `tests.test_planner`, `tests.test_integration`, `tests.test_task_qa`, `tests.test_release_train`, `tests.test_controller`, `tests.test_daemon`, `tests.test_container`, `tests.test_activity_stream`, `tests.test_task_review`, `tests.test_task_review_own_change`). The declared control-extraction run `env PYTHONPATH=src python tests/e2e/run_control_e2e.py` was run locally as verification of the scenario and is green, including the new declaration checks.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/engine-behaviour.md`
- `src/forgel/adopt.py`
- `src/forgel/e2e_layout.py`
- `src/forgel/environment.py`
- `src/forgel/planner.py`
- `tests/e2e/run_control_e2e.py`
- `tests/test_e2e_layout.py`
- `tests/test_environment.py`

## Commands

- `["git", "log", "--oneline", "-5"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "HEAD", "--stat"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "-5", "--", "src/forgel/adopt.py"]` → exit 0
- `["git", "log", "--oneline", "-5", "--", "tests/test_e2e_layout.py"]` → exit 0
- `["git", "show", "--stat", "1e950d8"]` → exit 0
- `["git", "log", "--oneline", "-15"]` → exit 0
- `["git", "tag", "--contains", "1e950d8"]` → exit 0
- `["git", "log", "--oneline", "--all", "-8"]` → exit 0
- `["wc", "-l", "docs/program/agent/20261218102632_carry-the-end-to-end-launch-declaration-.transcript.jsonl"]` → exit 0
- `["tail", "-c", "6000", "docs/program/agent/20261218102632_carry-the-end-to-end-launch-declaration-.transcript.jsonl"]` → exit 0
- `["head", "-c", "8000", "docs/program/agent/20261218102632_carry-the-end-to-end-launch-declaration-.transcript.jsonl"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_environment", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_environment", "tests.test_adopt", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_environment", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "-v"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_environment", "tests.test_adopt", "tests.test_planner", "tests.test_integration", "tests.test_task_qa", "tests.test_e2e_policy"]` → exit 0
- `["git", "ls-files", "docs/program/program.yaml", ".forgelpaths"]` → exit 0
- `["python3", "-m", "ruff", "check", "src/forgel/e2e_layout.py", "src/forgel/adopt.py", "src/forgel/environment.py", "src/forgel/planner.py", "tests/test_e2e_layout.py", "tests/test_environment.py", "tests/e2e/run_control_e2e.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_release_train", "tests.test_controller", "tests.test_daemon"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_container", "tests.test_activity_stream", "tests.test_task_review", "tests.test_task_review_own_change"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e", "tests.test_e2e_layout", "tests.test_environment"]` → exit 0
- `["git", "diff", "--", "src/forgel/e2e_layout.py", "src/forgel/adopt.py", "src/forgel/planner.py", "src/forgel/environment.py"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_environment", "tests.test_e2e", "tests.test_adopt", "tests.test_planner", "tests.test_integration", "tests.test_task_qa"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_environment", "tests.test_e2e"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_environment", "tests.test_e2e"]` → exit 0

## Final Test Output

```
............................................................................................
----------------------------------------------------------------------
Ran 92 tests in 13.144s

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

- bash: ls docs/program/specs/ | tail -20; echo "---"; ls tests/ | head -50 — Locate the spec and test layout
- search_files: e2e|environment.yaml|declaration @ src/forgel — Find e2e declaration code paths
- bash: wc -l docs/program/agent/20261218102632_carry-the-end-to-end-launch-declaration-.transcript.jsonl 2>/dev/null; ls -la docs/program/agent/ | grep 20261218102632 — Check whether a transcript exists for this task
- bash: ls docs/program/specs/ | tail; echo ---; ls src/forgel/e2e_layout.py src/forgel/adopt.py src/forgel/environment.py 2>&1 — List spec files and relevant modules
- list_files — List spec files
- read_file: src/forgel/e2e_layout.py — Inspect the e2e layout module
- read_file: src/forgel/adopt.py — Inspect the control-extraction e2e move code left by the previous attempt
- search_files: def render_environment|e2e_scenarios|e2e_requires @ src/forgel — Find environment declaration rendering
- search_files: 20261218102632_carry @ docs/program *carry* — Locate the task artifacts (review/qa/state)
- search_files: 20261218100338|20261218102632 @ docs/program — Find plan and task artifacts
- list_files — List control artifacts
- search_files: pip install forgel== @ . — Find tests around the new declaration
- search_files: extract_control|e2e_entry @ tests — Find tests covering control extraction
- search_files: carry-the-end-to-end @ docs/program — Locate task state artifacts
- read_file: tests/test_e2e_layout.py — Inspect tests for e2e layout and declaration
- read_file: tests/e2e/run_control_e2e.py — Read the declared control e2e scenario
- read_file: src/forgel/environment.py — Inspect Environment dataclass
- run: ['git', 'log', '--oneline', '-5'] — See recent commits to know what the previous attempt landed
- run: ['git', 'diff', '--stat'] — See the uncommitted change set from the previous attempt
- run: ['git', 'diff', 'HEAD', '--stat'] — See all uncommitted work including staged files
- run: ['git', 'status', '--porcelain'] — Know which files the previous attempt modified
- run: ['git', 'log', '--oneline', '-5', '--', 'src/forgel/adopt.py'] — Which commit introduced the e2e declaration code
- run: ['git', 'log', '--oneline', '-5', '--', 'tests/test_e2e_layout.py'] — Check history of the e2e layout tests
- read_file: docs/program/plans/20261218100338_on-control-extraction-carry-the-e2e-laun.md — Read the release plan to see all tasks and what is already done
- read_file: docs/program/tasks/20261218102632_carry-the-end-to-end-launch-declaration-.json — Read the task record
- run: ['git', 'show', '--stat', '1e950d8'] — See what the prior commit changed
- run: ['git', 'log', '--oneline', '-15'] — See recent history including the task branch
- run: ['git', 'tag', '--contains', '1e950d8'] — Determine whether that commit is already released
- run: ['git', 'log', '--oneline', '--all', '-8'] — See all refs including branches
- run: ['wc', '-l', 'docs/program/agent/20261218102632_carry-the-end-to-end-launch-declaration-.transcript.jsonl'] — Check transcript size
- run: ['tail', '-c', '6000', 'docs/program/agent/20261218102632_carry-the-end-to-end-launch-declaration-.transcript.jsonl'] — Read the tail of the previous attempt transcript
- run: ['head', '-c', '8000', 'docs/program/agent/20261218102632_carry-the-end-to-end-launch-declaration-.transcript.jsonl'] — Read the earlier steps of this task
- read_file: src/forgel/environment.py — Read environment loading and rendering helpers
- search_files: ensure_e2e_location @ . — Find all callers of ensure_e2e_location
- search_files: __version__|^from .* import|^import @ src/forgel/adopt.py — Check imports and version in adopt.py
- read_file: src/forgel/__init__.py — Check engine version constant
- read_file: docs/program/specs/20261218102632_run-the-declared-end-to-end-commands-fro.md — Read the sibling spec to align contracts
- read_file: src/forgel/engine_version.py — Check how the engine version is computed
- read_file: CHANGELOG.md — See released versions and notes
- read_file: pyproject.toml — Check declared engine version
- search_files: render_environment @ . — Find render_environment users
- search_files: e2e_scenarios @ tests — See existing tests for named scenarios
- read_file: environment.yaml — Check the engine's own declared e2e runs
- read_file: tests/test_environment.py — Check environment round-trip test
- search_files: load_e2e_environment|e2e_requires|capabilities @ src/forgel — Find where e2e declaration is consumed at runtime
- read_file: src/forgel/task_qa.py — See how QA runs declared e2e for a task
- read_file: src/forgel/release_train.py — See how release audit reads e2e declaration
- read_file: src/forgel/cli.py — See how the CLI enables e2e location
- read_file: src/forgel/chat.py — See how chat enables e2e location
- search_files: def commit_paths|def commit_all @ src/forgel/git_ops.py — Inspect git staging helper semantics
- read_file: src/forgel/e2e_layout.py — Check imports of e2e_layout
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_environment', '-v'] — Baseline check of the relevant unit tests
- read_file: src/forgel/environment.py — Check parse_environment required fields
- read_file: src/forgel/environment.py — Check e2e entries parsing rules
- search_files: acceptance repository|launch declaration|launch contract @ docs/program — Look for recorded decisions about the acceptance declaration shape
- read_file: src/forgel/git_ops.py — Check commit_paths behavior for deleted/multiple paths
- read_file: src/forgel/adopt.py — Check rest of extract_control and _init_local_repository
- read_file: src/forgel/adopt.py — Check adopt.py imports including environment helpers
- search_files: def repo_path|def _init_local_repository @ src/forgel — Check repo_path resolution for linked entries
- read_file: src/forgel/layout.py — Check repo_path semantics for linked projects
- read_file: src/forgel/environment.py — Check environment.py imports for cycles
- edit_file: src/forgel/environment.py — Render named scenarios so a rewritten contract keeps them
- search_files: def write_text @ src/forgel/artifacts.py — Check whether write_text creates parent directories
- read_file: src/forgel/artifacts.py — Read artifacts helpers
- edit_file: src/forgel/e2e_layout.py — Prepare imports for the launch declaration writer
- edit_file: src/forgel/e2e_layout.py — Add the shared launch declaration writer
- edit_file: src/forgel/e2e_layout.py — Make the declaration writer safe on repeated preparation
- edit_file: src/forgel/e2e_layout.py — Import the parse helper at module level
- edit_file: src/forgel/e2e_layout.py — Drop the redundant local import
- read_file: src/forgel/e2e_layout.py — Read ensure_e2e_location to wire in the declaration
- search_files: def entries|def add_entry @ src/forgel/program_manifest.py — Check where program manifest entries are stored
- read_file: src/forgel/program_manifest.py — Read entries and add_entry
- search_files: def metadata @ src/forgel/layout.py — Check whether metadata is cached
- read_file: src/forgel/layout.py — Read metadata method
- edit_file: src/forgel/e2e_layout.py — Keep the declaration in place when the acceptance repository already exists
- edit_file: src/forgel/e2e_layout.py — Write the launch declaration when the acceptance repository is created
- search_files: def _known_path @ src/forgel/git_ops.py — Check how commit_paths resolves relative paths
- read_file: src/forgel/git_ops.py — Read _known_path
- edit_file: src/forgel/e2e_layout.py — Commit the acceptance repository's declaration
- edit_file: src/forgel/e2e_layout.py — Commit only the declaration file in the acceptance repository
- edit_file: src/forgel/e2e_layout.py — Let the writer commit instead of the caller
- edit_file: src/forgel/e2e_layout.py — Let the declaration writer commit the declaration
- read_file: src/forgel/adopt.py — Prepare the adopt.py edit
- edit_file: src/forgel/adopt.py — Use the shared launch declaration writer on control extraction
- search_files: replace\(|render_environment|__version__|environment_path|load_environment|\bre\. @ src/forgel/adopt.py — Find now-unused imports in adopt.py
- read_file: src/forgel/adopt.py — View adopt.py import block
- search_files: \bEnvironment\b @ src/forgel/adopt.py — Check Environment usage in adopt.py
- edit_file: src/forgel/adopt.py — Drop imports no longer used by adopt.py
- edit_file: src/forgel/adopt.py — Import the shared declaration writer in adopt.py
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_environment', 'tests.test_adopt', '-v'] — Verify the refactor did not break existing tests
- edit_file: tests/test_environment.py — Cover named scenario round-tripping through rendering
- search_files: ^def [a-z_]+\( @ src/forgel/task_qa.py — Find task_qa public function to assert the engine keeps QA
- edit_file: tests/test_e2e_layout.py — Add tests for the acceptance declaration on creation and repeated preparation
- edit_file: tests/test_e2e_layout.py — Cover the complete declaration and intact working settings on extraction
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_environment', '-v'] — Run the new tests
- read_file: src/forgel/adopt.py — Check what _init_local_repository writes into the e2e repository
- edit_file: tests/test_e2e_layout.py — Resolve paths before comparing on symlinked temp roots
- edit_file: tests/test_e2e_layout.py — Match the repository scaffolding the extraction creates
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', '-v'] — Re-run the layout tests
- read_file: src/forgel/task_qa.py — Check local e2e execution inputs
- edit_file: tests/e2e/run_control_e2e.py — Declare named scenarios and a source path in the fixture
- edit_file: tests/e2e/run_control_e2e.py — Read the declarations in the declared run
- edit_file: tests/e2e/run_control_e2e.py — Prove the new declaration and the emptied working settings in the declared run
- read_file: src/forgel/task_qa.py — Confirm task QA does not run environment e2e for the fixture task
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Run the declared control-extraction end-to-end scenario
- read_file: src/forgel/task_qa.py — See which contract task QA loads
- read_file: src/forgel/daemon.py — See what triggers handle_failure in the task run
- edit_file: tests/e2e/run_control_e2e.py — Temporarily print logs to diagnose the task failure
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Run the e2e scenario with logs to see the failure
- search_files: declare the program e2e|Declare the program e2e @ src/forgel — Find where this task is created
- read_file: src/forgel/planner.py — See when the planner adds the e2e declaration task
- search_files: integration|e2e @ src/forgel/planner.py — Find the planner's e2e integration check
- read_file: src/forgel/integration.py — Read the integration problem check
- read_file: src/forgel/planner.py — Read the planner's program e2e handling
- read_file: src/forgel/planner.py — See how the planner loads the environment
- search_files: \benvironment\b @ src/forgel/planner.py — Find all planner uses of the environment contract
- search_files: integration_problem|integration_warning|integration_required @ src/forgel — Find all program-e2e requirement checks
- read_file: src/forgel/planner.py — Read the planner context environment lines
- edit_file: src/forgel/planner.py — The planner reads the end-to-end declaration where the scenarios live
- edit_file: src/forgel/planner.py — Show the declared e2e commands in the planner context
- edit_file: src/forgel/planner.py — Judge the program-e2e requirement from the declaration that launches it
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Re-run the control-extraction e2e scenario
- edit_file: tests/e2e/run_control_e2e.py — Match the acceptance repository the creation path produces
- edit_file: tests/e2e/run_control_e2e.py — Restore the quiet log of the declared run
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Verify the declared control e2e passes
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_environment', 'tests.test_adopt', 'tests.test_planner', 'tests.test_integration', 'tests.test_task_qa', 'tests.test_e2e_policy'] — Run the unit tests around the changed modules
- run: ['git', 'ls-files', 'docs/program/program.yaml', '.forgelpaths'] — Check the repository's own program manifest and paths
- read_file: .forgelpaths — Read the configured project paths
- run: ['python3', '-m', 'ruff', 'check', 'src/forgel/e2e_layout.py', 'src/forgel/adopt.py', 'src/forgel/environment.py', 'src/forgel/planner.py', 'tests/test_e2e_layout.py', 'tests/test_environment.py', 'tests/e2e/run_control_e2e.py'] — Lint the changed files
- run: ['python3', '-m', 'unittest', 'tests.test_release_train', 'tests.test_controller', 'tests.test_daemon'] — Run tests around the release train, controller and daemon
- run: ['python3', '-m', 'unittest', 'tests.test_container', 'tests.test_activity_stream', 'tests.test_task_review', 'tests.test_task_review_own_change'] — Check other environment-rendering consumers
- search_files: load_environment\( @ src/forgel — Find remaining readers of the working contract
- search_files: run_control_e2e @ . — Check whether docs describe this declared command
- read_file: tests/test_e2e.py — Inspect tests that prove the declared run fails on regression
- run: ['python3', '-m', 'unittest', 'tests.test_e2e'] — Run the e2e driver contract tests
- edit_file: tests/e2e/run_control_e2e.py — Prepare to repeat the preparation inside the declared run
- edit_file: tests/e2e/run_control_e2e.py — Prove repeated preparation keeps the single declaration
- run: ['env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_control_e2e.py'] — Re-run the declared control e2e with the repeat check
- run: ['git', 'diff', '--stat'] — Review the change set of this session
- run: ['python3', '-m', 'unittest', 'tests.test_e2e', 'tests.test_e2e_layout', 'tests.test_environment'] — Re-run the affected unit tests
- run: ['git', 'diff', '--', 'src/forgel/e2e_layout.py', 'src/forgel/adopt.py', 'src/forgel/planner.py', 'src/forgel/environment.py'] — Review the product code diff
- run: ['python3', '-c', "import sys,pathlib\nfor p in ['src/forgel/e2e_layout.py','src/forgel/adopt.py','src/forgel/planner.py','src/forgel/environment.py','tests/test_e2e_layout.py','tests/test_environment.py','tests/e2e/run_control_e2e.py']:\n t=pathlib.Path(p).read_text().splitlines()\n bad=[f'{p}:{i+1}:{len(l)}' for i,l in enumerate(t) if len(l)>100]\n print('\\n'.join(bad) if bad else f'{p}: ok')"] — Check line length against the project's ruff limit
- search_files: ^.{101,}$ @ src/forgel/e2e_layout.py — Check for overlong lines
- search_files: ^.{101,}$ @ tests/test_e2e_layout.py — Check for overlong lines in the new tests
- search_files: ^.{101,}$ @ src/forgel/adopt.py — Check overlong lines in adopt.py
- search_files: ^.{101,}$ @ tests/e2e/run_control_e2e.py — Check overlong lines in the e2e script
- search_files: ^.{101,}$ @ tests/test_environment.py — Check overlong lines in the environment tests
- search_files: ^.{101,}$ @ src/forgel/planner.py — Check overlong lines in planner.py
- search_files: environment\.yaml @ docs — Find documentation describing the environment contract location
- search_files: acceptance|e2e repository|end-to-end @ docs — Check docs for statements about the e2e declaration location
- read_file: docs/engine-behaviour.md — Read the documented e2e layout behaviour
- read_file: docs/engine-behaviour.md — Read the documented control-extraction behaviour
- edit_file: docs/engine-behaviour.md — Document where the launch declaration lives
- edit_file: docs/engine-behaviour.md — Keep the behaviour summary consistent with the new statement
- search_files: e2e tests|acceptance repository @ docs/engine-behaviour-audit.md — Check whether the audit document mirrors the layout statement
- search_files: control @ tests/e2e/README.md — Check whether the e2e README describes the control scenario
- read_file: src/forgel/task_qa.py — See which environment fields the sandbox run needs
- search_files: def session|\.base|services|ports|health|mounts @ src/forgel/sandbox.py — Check how the sandbox resolves build and service paths
- read_file: src/forgel/sandbox.py — Read sandbox session setup
- search_files: \.services|\.ports|\.health @ src/forgel — Find consumers of the product stack declarations
- run: ['git', 'status', '--porcelain'] — Confirm only intended files changed
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_environment', 'tests.test_e2e', 'tests.test_adopt', 'tests.test_planner', 'tests.test_integration', 'tests.test_task_qa'] — Final verification of the tests this change touches
- edit_file: src/forgel/e2e_layout.py — Keep the declaration builder internal to the module
- edit_file: src/forgel/e2e_layout.py — Update the internal call site
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_environment', 'tests.test_e2e'] — Re-verify after the rename
