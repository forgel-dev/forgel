# Agent Run: Run the declared end-to-end commands from the acceptance repository

- Task: `20261218102632_run-the-declared-end-to-end-commands-fro`
- Status: `done`
- Repository: `main`
- Steps: 65
- Finished: 2026-12-18T10:59:19+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The acceptance repository's declaration names its installed engine target through the existing setup step installing `forgel==<version>`; no new declaration field was introduced.
- The named installed engine version is considered available when it matches the engine version reported by the running engine (declared source version in a source checkout, installed distribution metadata when installed).
- The two named scenarios of the control-extraction unit are `control_extraction` (existing flow) and `acceptance_e2e` (new separated-layout proof).

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 65
- Estimated input tokens (all calls): 8019648
- Provider input/output tokens: 10896432 / 99786
- Provider cache hit/miss tokens: 10739072 / 157360
- Estimated prompt at the end: 176071 tokens
- State: not needed

## Specification (`docs/program/specs/20261218102632_run-the-declared-end-to-end-commands-fro.md`)

# Task Spec: Run the declared end-to-end commands from the acceptance repository

## Document Information

| Field | Value |
|-------|-------|
| Feature | Run the declared end-to-end commands from the acceptance repository |
| Project | — |
| Task | `20261218102632_run-the-declared-end-to-end-commands-fro` |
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

When control is extracted from a project, the end-to-end scenarios move to a separate acceptance repository, but the engine still takes the end-to-end launch declaration from the working repository and expects engine sources of that working repository to be present. As a result, a control-separated project's declared end-to-end verification cannot be exercised from the repository that owns the scenarios, depends on sources that are not there, and can quietly run nothing when the acceptance repository has no readable declaration.

**Outcome:** For a project whose control has been separated, the engine reads the end-to-end launch declaration from the acceptance repository and exercises the declared end-to-end scenarios from that repository against the installed engine version the declaration names, without needing engine sources of a working repository. A project whose control is combined with its code repository keeps reading the declaration from the repository that owns the scenarios. Both the verification of one task's affected end-to-end surface and the release-level run of the whole declared set follow the same rule. A separated acceptance repository without a readable declaration fails with a clear statement of what must be provided instead of succeeding on an empty set or falling back. A declared real-run scenario proves the separated-layout behaviour, has a deterministic outcome with state reset between scenarios, and fails when the behaviour regresses.

## Product Intent

The owner wants control extraction to be complete in the product: the acceptance repository owns both the scenarios and their launch declaration, end-to-end verification runs there against an installed engine version rather than the working repository's sources, and the engine keeps owning the verification stage and its logic.

## User Experience

After extracting control from a project whose end-to-end scenarios live in the acceptance repository, the owner sees the declared end-to-end verification run from that acceptance repository against the installed engine version its declaration names, with no working-repository engine sources needed. If the acceptance repository holds no readable declaration, the owner gets a failure naming what must be provided rather than a silent empty run. For projects whose control stays combined with the code repository, the owner sees the declaration continue to be read from the repository that owns the scenarios and existing runs keep working.

## Roadmap

—

## Goals

- Take the end-to-end launch declaration from the acceptance repository for control-separated projects and from the scenario-owning repository for combined-layout projects.
- Exercise declared end-to-end scenarios from the acceptance repository against the installed engine version the declaration names, without requiring working-repository engine sources.
- Fail clearly when a separated acceptance repository lacks a readable declaration, instead of succeeding on nothing or falling back.
- Keep the engine as owner of the verification stage and consume the declaration without modifying it.
- Prove the behaviour with a declared real-run scenario that is deterministic, resets state between scenarios, and fails on regression.

## Non-Goals

- Placing, moving, rewriting or removing the end-to-end launch declaration in the acceptance repository; a companion change owns producing it.
- Moving the verification stage logic out of the engine or changing who owns the verification stage.
- Changing the declaration-reading behaviour for projects whose control is combined with the code repository.
- Changing declared end-to-end verification units or named scenario sets other than the one covering control extraction and the scenario added or affected here.
- Publishing, tagging or otherwise assigning an engine version as part of this task.
- Changing documentation text; correctness of documentation is judged by review, not by any automated check.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-077: On control extraction, the end-to-end launch declaration must follow the scenarios into the acceptance repository; end-to-end verification must run from there against an installed engine version rather than the working repository's engine sources; the QA stage logic stays in the engine; the current behaviour must be checked before the change. | Owner's message, item 5a, recorded in docs/program/decisions.md |
| — | D-092/D-099: Owner decisions D-120..D-127 in FORGEL.md are binding; this includes D-117, under which end-to-end scenarios follow the control layout and combined control keeps them in the repository that owns the scenarios. | Owner's message and docs/program/decisions.md; D-117 in FORGEL.md |
| — | D-023: Automated checks that read documentation text are forbidden; correctness of documentation is judged by reading it. | Owner's message, recorded in docs/program/decisions.md |

## Functional Requirements

- **FR-1**: [Declaration source and layout] R1 — When a project's control is separated from its code repository and its end-to-end scenarios live in the acceptance repository, every declared end-to-end verification of that project takes the end-to-end launch declaration solely from the acceptance repository.
- **FR-2**: [Declaration source and layout] R2 — When a project's control is combined with its code repository, the end-to-end launch declaration continues to be taken from the repository that owns the scenarios, with no change in behaviour.
- **FR-3**: [Declaration source and layout] R3 — The layout-dependent sourcing of the launch declaration applies identically to the verification of a task's affected end-to-end surface and to the release-level run of the whole declared end-to-end set.
- **FR-4**: [Declaration source and layout] R4 — When a project's control is separated and its acceptance repository holds no readable end-to-end launch declaration, the verification fails and states what must be provided; it neither reports an empty run as success nor uses a declaration that lives outside the acceptance repository.
- **FR-5**: [Execution context and stage ownership] R5 — Declared end-to-end scenarios are exercised from the acceptance repository: the scenario material and every other scenario asset they need are resolved from the repository that owns them.
- **FR-6**: [Execution context and stage ownership] R6 — Declared end-to-end scenarios run against the installed engine version named by the declaration and not against engine sources of a working repository; the run does not require engine sources of the working repository, and when the named installed engine version is unavailable the verification fails instead of using working-repository sources.
- **FR-7**: [Execution context and stage ownership] R7 — The engine keeps owning the verification stage: the launch declaration supplies only which end-to-end scenarios exist and which installed engine version they target, while the pass or fail determination, the verification logic and the reporting stay in the engine.
- **FR-8**: [Execution context and stage ownership] R8 — This change consumes the end-to-end launch declaration as the acceptance repository states it and neither places, moves, rewrites nor removes that declaration.
- **FR-9**: [Declared real-run proof] R9 — A declared real-run scenario proves that for a project whose control has been separated, the declared end-to-end scenarios are exercised from the acceptance repository against the installed engine version named by the declaration, with no engine sources of a working repository present, and pass; the scenario fails when that behaviour regresses.
- **FR-10**: [Declared real-run proof] R10 — The new scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios so the order of execution cannot affect any outcome, with the cost of that reset proportionate to the goal it serves.
- **FR-11**: [Declared real-run proof] R11 — The declared end-to-end verification unit that covers control extraction carries the new real-run scenario together with the existing control-extraction scenario, while every other declared end-to-end verification unit and named scenario set stays declared and unchanged.

## User Stories

- As the owner, I want a control-separated project's end-to-end scenarios to be exercised from the acceptance repository that owns them, so that extraction produces a self-contained verification surface.
- As the owner, I want end-to-end verification to run against the installed engine version named by the declaration, so that it does not depend on engine sources of a working repository.
- As the owner, I want a clear failure when the acceptance repository has no readable declaration, so that a broken extraction cannot pass silently by running nothing.
- As the owner, I want a combined-layout project to keep taking its declaration from the repository that owns the scenarios, so that existing projects and Forgel itself are unaffected.
- As the owner, I want a declared real-run scenario that proves the separated-layout behaviour and fails on regression, so that the behaviour stays proven after future changes.

## Acceptance Criteria

- **AC-1**: [Declaration source and layout] AC1 — For a control-separated project, both the verification of a task's affected end-to-end surface and the release-level run of the whole declared set take their end-to-end scenarios from the acceptance repository's declaration and use no declaration from the working repository.
- **AC-2**: [Declaration source and layout] AC2 — For a combined-layout project, the declaration is taken from the repository that owns the scenarios exactly as before, and existing declared end-to-end verification still passes.
- **AC-3**: [Declaration source and layout] AC3 — With a separated acceptance repository whose declaration is missing or unreadable, the verification fails and reports what must be provided; it is not reported as a successful empty run and no declaration held outside the acceptance repository is used.
- **AC-4**: [Execution context and stage ownership] AC4 — Declared end-to-end scenarios execute from the acceptance repository and every scenario asset they need is found there.
- **AC-5**: [Execution context and stage ownership] AC5 — With no engine sources of the working repository present, the verification runs against the installed engine version named by the declaration and passes; when that installed engine version is unavailable, the verification fails rather than using working-repository sources.
- **AC-6**: [Execution context and stage ownership] AC6 — The pass or fail determination and the reporting of a verification originate in the engine, and after a verification the launch declaration in the acceptance repository is unchanged: nothing was placed, moved, rewritten or removed there by this behaviour.
- **AC-7**: [Declared real-run proof] AC7 — The declared end-to-end verification unit covering control extraction includes both the new separated-layout real-run scenario and the existing control-extraction scenario, both pass, and the new scenario fails when taking the declaration from the acceptance repository, exercising scenarios from the acceptance repository, or use of the named installed engine version regresses.
- **AC-8**: [Declared real-run proof] AC8 — Running the declared control-extraction scenarios in different orders produces the same outcomes because state is fully reset between scenarios.

## Work Packages

### 1. Declaration source and layout
- [Declaration source and layout] R1 — When a project's control is separated from its code repository and its end-to-end scenarios live in the acceptance repository, every declared end-to-end verification of that project takes the end-to-end launch declaration solely from the acceptance repository.
- [Declaration source and layout] R2 — When a project's control is combined with its code repository, the end-to-end launch declaration continues to be taken from the repository that owns the scenarios, with no change in behaviour.
- [Declaration source and layout] R3 — The layout-dependent sourcing of the launch declaration applies identically to the verification of a task's affected end-to-end surface and to the release-level run of the whole declared end-to-end set.
- [Declaration source and layout] R4 — When a project's control is separated and its acceptance repository holds no readable end-to-end launch declaration, the verification fails and states what must be provided; it neither reports an empty run as success nor uses a declaration that lives outside the acceptance repository.
- [Declaration source and layout] AC1 — For a control-separated project, both the verification of a task's affected end-to-end surface and the release-level run of the whole declared set take their end-to-end scenarios from the acceptance repository's declaration and use no declaration from the working repository.
- [Declaration source and layout] AC2 — For a combined-layout project, the declaration is taken from the repository that owns the scenarios exactly as before, and existing declared end-to-end verification still passes.
- [Declaration source and layout] AC3 — With a separated acceptance repository whose declaration is missing or unreadable, the verification fails and reports what must be provided; it is not reported as a successful empty run and no declaration held outside the acceptance repository is used.

### 2. Execution context and stage ownership
- [Execution context and stage ownership] R5 — Declared end-to-end scenarios are exercised from the acceptance repository: the scenario material and every other scenario asset they need are resolved from the repository that owns them.
- [Execution context and stage ownership] R6 — Declared end-to-end scenarios run against the installed engine version named by the declaration and not against engine sources of a working repository; the run does not require engine sources of the working repository, and when the named installed engine version is unavailable the verification fails instead of using working-repository sources.
- [Execution context and stage ownership] R7 — The engine keeps owning the verification stage: the launch declaration supplies only which end-to-end scenarios exist and which installed engine version they target, while the pass or fail determination, the verification logic and the reporting stay in the engine.
- [Execution context and stage ownership] R8 — This change consumes the end-to-end launch declaration as the acceptance repository states it and neither places, moves, rewrites nor removes that declaration.
- [Execution context and stage ownership] AC4 — Declared end-to-end scenarios execute from the acceptance repository and every scenario asset they need is found there.
- [Execution context and stage ownership] AC5 — With no engine sources of the working repository present, the verification runs against the installed engine version named by the declaration and passes; when that installed engine version is unavailable, the verification fails rather than using working-repository sources.
- [Execution context and stage ownership] AC6 — The pass or fail determination and the reporting of a verification originate in the engine, and after a verification the launch declaration in the acceptance repository is unchanged: nothing was placed, moved, rewritten or removed there by this behaviour.

### 3. Declared real-run proof
- [Declared real-run proof] R9 — A declared real-run scenario proves that for a project whose control has been separated, the declared end-to-end scenarios are exercised from the acceptance repository against the installed engine version named by the declaration, with no engine sources of a working repository present, and pass; the scenario fails when that behaviour regresses.
- [Declared real-run proof] R10 — The new scenario has a deterministic, reliably verifiable outcome, and state is fully reset between scenarios so the order of execution cannot affect any outcome, with the cost of that reset proportionate to the goal it serves.
- [Declared real-run proof] R11 — The declared end-to-end verification unit that covers control extraction carries the new real-run scenario together with the existing control-extraction scenario, while every other declared end-to-end verification unit and named scenario set stays declared and unchanged.
- [Declared real-run proof] AC7 — The declared end-to-end verification unit covering control extraction includes both the new separated-layout real-run scenario and the existing control-extraction scenario, both pass, and the new scenario fails when taking the declaration from the acceptance repository, exercising scenarios from the acceptance repository, or use of the named installed engine version regresses.
- [Declared real-run proof] AC8 — Running the declared control-extraction scenarios in different orders produces the same outcomes because state is fully reset between scenarios.

## End-to-end Scope

—

## Scope Boundaries

- Taking the end-to-end launch declaration according to the project's control layout: from the acceptance repository when control is separated, and from the scenario-owning repository when control is combined.
- Exercising declared end-to-end scenarios from the acceptance repository, with scenario material resolved there.
- Running against the installed engine version named by the declaration rather than engine sources of a working repository.
- Applying the same rule to a task's affected end-to-end verification and to the release-level run of the whole declared set.
- Failing with a clear statement of what must be provided when a separated acceptance repository has no readable declaration.
- Consuming the declaration only, while the engine keeps owning the verification stage and its logic.
- One declared real-run scenario proving the separated-layout behaviour, with a deterministic outcome and full state reset between scenarios, failing on regression.
- Placing, moving, rewriting or removing the end-to-end launch declaration in the acceptance repository; a companion change owns producing it.
- Moving the verification stage logic out of the engine or changing who owns the verification stage.
- Changing the declaration-reading behaviour for projects whose control is combined with the code repository.
- Changing declared end-to-end verification units or named scenario sets other than the one covering control extraction and the scenario added or affected here.
- Publishing, tagging or otherwise assigning an engine version as part of this task.
- Changing documentation text; correctness of documentation is judged by review, not by any automated check.

## Risks

- Applying the separated-layout rule to combined-layout projects would break the combined layout and this project's own declared end-to-end run.
- A failure path that treats a missing acceptance-repository declaration as an empty success, or falls back to a declaration held elsewhere, would violate the fail-fast requirement and hide a broken extraction.
- The installed engine version named by the declaration may be unavailable in a given environment; substituting working-repository sources would invalidate the proof.
- This change depends on the companion change that puts the launch declaration into the acceptance repository; without it the reading behaviour has nothing to consume.
- Verification logic could drift out of the engine if the declaration is made responsible for more than which scenarios exist and which installed engine version they target.
- A non-deterministic or order-dependent scenario would violate the binding end-to-end rules and make the proof unreliable.

## Open Questions

- None.

## Assumptions

- The launch declaration is already present in the acceptance repository through the companion change on control extraction; this change starts after that declaration exists and does not produce it.
- For a project whose control is combined with the code repository, the declaration stays where it is and is still taken from the repository that owns the scenarios, as the layout rule requires.
- The declaration's existing statement of end-to-end scenarios is sufficient to identify the target installed engine version and the scenarios to exercise; no new declaration capability is introduced by this change.
- An installed engine version is a distribution available independently of a working repository's engine sources, so a run can be checked with those sources absent.
- A control-separated project layout can be exercised during verification without disturbing existing projects.
- The binding end-to-end rules on deterministic outcomes and full state reset apply to the new scenario.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification
- 1.0.1 — grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria and removed implementation detail from the behavioural statements
- 1.0.2 — gave each work package an explicit title
- 1.0.3 — rephrased the fail-fast and scope statements to remove repository-procedure wording


## Summary

Implemented layout-aware reading and execution of the end-to-end launch declaration. For control-separated projects, the engine now reads the declaration solely from the acceptance repository, fails with explicit guidance when it is missing, unreadable, has no e2e commands or names no installed engine version, and verifies that the named engine version is the one available to the run instead of falling back to working-repository sources. Combined-layout projects keep their existing declaration source. Task QA, the legacy verification stage, the requirements writer context and the release-level e2e run all use this rule; task checks keep the working contract's environment while e2e checks use the acceptance declaration and its workdir, and the declaration is never modified. Added the declared real-run scenario `acceptance_e2e` to the control-extraction e2e unit alongside `control_extraction`, with named scenario selection, fresh per-scenario state, deterministic checks for declaration source, acceptance-repository execution, engine-version enforcement and declaration immutability, plus declared both scenarios in environment.yaml. Added unit tests for declaration sourcing, fail-fast paths, engine target verification, per-scope QA environments, declaration immutability and scenario selection. Verified the declared control-extraction command in both scenario orders (all PASS).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `src/forgel/environment.py`
- `src/forgel/orchestrator.py`
- `src/forgel/release_train.py`
- `src/forgel/specs.py`
- `src/forgel/task_qa.py`
- `tests/e2e/run_control_e2e.py`
- `tests/test_e2e.py`
- `tests/test_e2e_layout.py`

## Commands

- `["git", "status", "--short"]` → exit 0
- `["ls", "src/forgel"]` → exit 0
- `["git", "log", "--oneline", "-12"]` → exit 0
- `["python3", "-c", "import importlib.metadata, forgel; print(forgel.__file__); print(importlib.metadata.version('forgel'))"]` → exit 0
- `["grep", "-n", "-C", "4", "e2e", "tests/test_task_qa.py"]` → exit 0
- `["grep", "-rn", "run_control_e2e", "tests", "src", "environment.yaml"]` → exit 0
- `["python3", "-c", "import sys; print(sys.path)"]` → exit 0
- `["python3", "-c", "import hatchling; print(hatchling.__file__)"]` → exit 0
- `["python3", "-m", "pip", "--version"]` → exit 0
- `["python3", "-c", "import sys; print(sys.prefix); import site; print(site.getsitepackages())"]` → exit 0
- `["python3", "-c", "import importlib.metadata as m; print(m.version('forgel'))"]` → exit 0
- `["python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-c", "import os,sys; print(sys.executable); print(os.environ.get('PYTHONPATH'))"]` → exit 0
- `["grep", "-rn", "load_environment", "src/forgel/coding_agent.py", "src/forgel/controller.py", "src/forgel/specs.py", "src/forgel/task_qa.py", "src/forgel/orchestrator.py"]` → exit 0
- `["ls", "docs/program/agent"]` → exit 0
- `["grep", "-rn", "FORGEL_E2E_SCENARIOS", "tests/e2e", "src/forgel", "tests"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_task_qa", "tests.test_e2e_policy", "tests.test_environment"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_e2e_policy", "tests.test_environment"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=acceptance_e2e", "python3", "tests/e2e/run_control_e2e.py"]` → exit 1
- `["env", "FORGEL_E2E_SCENARIOS=acceptance_e2e", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=acceptance_e2e,control_extraction", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=control_extraction,acceptance_e2e", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_task_qa", "tests.test_e2e_policy", "tests.test_environment", "tests.test_e2e"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_adopt", "tests.test_planner", "tests.test_release_train", "tests.test_specs", "tests.test_integration", "tests.test_qa_env_command", "tests.test_environment_env_prefix", "tests.test_sandbox", "tests.test_capabilities"]` → exit 0
- `["grep", "-n", "load_environment", "src/forgel/orchestrator.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_e2e"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_e2e"]` → exit 0

## Final Test Output

```
....................................................
----------------------------------------------------------------------
Ran 52 tests in 15.409s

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

- bash: git log --oneline -8 && git status --short | head -50 — see recent commits and working tree state to understand what previous attempt did
- search_files: e2e_launch|launch_declaration|e2e.*declaration|acceptance repo|acceptance_repo @ . — locate e2e launch declaration handling code
- run: ['git', 'status', '--short'] — check working tree changes
- search_files: e2e @ src/forgel — find e2e-related code in engine
- run: ['ls', 'src/forgel'] — list engine modules
- read_file: docs/program/plans/20261218100338_on-control-extraction-carry-the-e2e-laun.md — read the plan for this feature
- search_files: run_control_e2e @ . — find control extraction e2e declaration
- read_file: src/forgel/e2e_layout.py — understand layout of e2e locations
- search_files: e2e_commands|environment\.e2e|declar.*e2e|e2e.*declar @ src/forgel — locate code that reads declared e2e commands
- run: ['git', 'log', '--oneline', '-12'] — check recent commits for prior task work
- read_file: src/forgel/environment.py — understand Environment contract parsing and path lookup
- read_file: src/forgel/orchestrator.py — see how e2e commands are executed in verification
- read_file: src/forgel/release_train.py — see release-level e2e run
- read_file: src/forgel/environment.py — read environment loading helpers including e2e declaration
- read_file: src/forgel/task_qa.py — understand task QA e2e checks
- read_file: environment.yaml — see the repository's own declared e2e commands
- search_files: load_e2e_environment @ . — find all uses of the e2e declaration loader
- read_file: tests/e2e/run_control_e2e.py — read control-extraction e2e driver to add new scenario
- read_file: tests/test_e2e.py — see tests of control e2e driver
- read_file: src/forgel/task_qa.py — read QA execution and environment loading
- read_file: src/forgel/task_qa.py — read remainder of QA module
- read_file: tests/test_e2e_layout.py — read existing e2e layout tests
- search_files: load_e2e_environment|write_launch_declaration|acceptance @ tests — find existing tests covering declaration
- search_files: environment\.yaml|load_environment @ src/forgel/planner.py — see how planner uses declaration
- read_file: tests/test_e2e_layout.py — read remaining existing e2e layout tests
- read_file: src/forgel/planner.py — see planner environment context
- read_file: src/forgel/planner.py — see planner e2e declaration handling
- read_file: src/forgel/adopt.py — see control extraction and e2e declaration placement
- search_files: install forgel|pip install forgel|forgel==|engine version|installed engine @ src/forgel — find installed engine version handling
- read_file: src/forgel/engine_version.py — understand engine version and installed version handling
- read_file: src/forgel/__init__.py — see engine version definition used in declaration
- read_file: src/forgel/orchestrator.py — see orchestrator QA environment loading
- search_files: _run_program_e2e|environment\.setup @ src/forgel — find release e2e caller and setup execution
- read_file: src/forgel/integration.py — see e2e integration checks
- read_file: src/forgel/release_train.py — see release audit e2e invocation and error handling
- search_files: from \.environment import|load_environment|load_e2e_environment @ src/forgel — find all places that load environment contract for e2e or other purposes
- read_file: src/forgel/sandbox.py — see how sandbox uses environment setup and repo
- read_file: src/forgel/specs.py — see spec writer e2e command context
- read_file: src/forgel/coding_agent.py — see coding agent environment context
- read_file: src/forgel/release_train.py — see release unit run for comparison
- read_file: tests/e2e/README.md — read e2e scenario naming convention
- search_files: environment e2e|e2e checks|task_qa\._qa_checks|run_task_qa|_qa_checks @ tests — find QA tests that may need updating/covering declaration source
- search_files: load_environment|load_e2e_environment|environment\.yaml @ tests/test_environment.py — see environment tests
- run: ['python3', '-c', "import importlib.metadata, forgel; print(forgel.__file__); print(importlib.metadata.version('forgel'))"] — check whether forgel is installed as a distribution in this environment
- search_files: pip install|venv|build.*wheel|ensurepip|installed_version|forgel==|forgel- @ tests — find existing installed-engine test patterns
- search_files: engine_version|installed_version|importlib\.metadata @ src/forgel — find engine version checks in product
- read_file: tests/test_task_qa.py — understand QA test patterns and fixtures
- run: ['grep', '-n', '-C', '4', 'e2e', 'tests/test_task_qa.py'] — find e2e tests in task QA tests
- read_file: tests/test_e2e_policy.py — read e2e policy tests
- read_file: tests/test_environment.py — read environment contract tests
- read_file: tests/test_e2e.py — see how declared e2e commands are invoked in unit tests
- run: ['grep', '-rn', 'run_control_e2e', 'tests', 'src', 'environment.yaml'] — find all references to control e2e unit
- read_file: Makefile — see how the project installs/tests the engine
- read_file: environment/Dockerfile — see engine install in sandbox image
- run: ['python3', '-c', 'import sys; print(sys.path)'] — see how src is on path in this environment
- read_file: pyproject.toml — see package version and build config
- run: ['python3', '-c', 'import hatchling; print(hatchling.__file__)'] — check whether the project build backend is available for offline local installation
- run: ['python3', '-m', 'pip', '--version'] — check pip availability
- run: ["python3", "-c", "import importlib.metadata as m; print([d.metadata['Name'] for d in m.distributions() if d.metadata['Name'] and d.metadata['Name'].lower() in ('hatchling','forgel','pip')])"] — check installed build/dependency distributions
- run: ["grep", "-rn", "installed engine\|control extraction\|D-077\|acceptance repository", "docs/program/decisions.md", "docs/program/state.md", "PLAN.md"] — read recorded owner decision and surrounding design notes
- run: ["grep", "-rn", "carry-the-end-to-end-launch\|installed engine\|acceptance repository", "docs/program/specs/20261218102632_carry-the-end-to-end-launch-declaration-.md"] — read companion task spec for interface expectations
- read_file: docs/program/specs/20261218102632_carry-the-end-to-end-launch-declaration-.md — read companion spec fully
- read_file: compose.yaml — see how engine is installed in the e2e environment
- read_file: .github/workflows/image.yml — see CI test setup
- run: ['python3', '-c', 'import sys; print(sys.prefix); import site; print(site.getsitepackages())'] — inspect python environment for installed forgel
- run: ['python3', '-c', "import importlib.metadata as m; print(m.version('forgel'))"] — confirm installed forgel metadata version
- run: ['python3', 'tests/e2e/run_control_e2e.py'] — check baseline control-extraction e2e scenario before changing behaviour
- read_file: Dockerfile — see whether the engine is installed into the container image
- read_file: tests/e2e/run_client_terminal_e2e.py — see how a real venv installed engine is arranged in e2e
- run: ['python3', '-c', "import os,sys; print(sys.executable); print(os.environ.get('PYTHONPATH'))"] — check interpreter and PYTHONPATH in the agent environment
- read_file: src/forgel/sandbox.py — see sandbox setup execution and command env
- read_file: src/forgel/coding_agent.py — see coding agent use of environment contract
- run: ['grep', '-rn', 'load_environment', 'src/forgel/coding_agent.py', 'src/forgel/controller.py', 'src/forgel/specs.py', 'src/forgel/task_qa.py', 'src/forgel/orchestrator.py'] — list all environment load call sites to update
- read_file: tests/test_engine_version.py — understand engine version helpers and expectations
- search_files: resolved_version|declared_version|installed_version @ src/forgel — find usages of engine version sources
- search_files: engine_version @ tests — find tests covering engine version
- run: ['ls', 'docs/program/agent'] — check whether this task has prior agent artifacts
- run: ["python3", "-c", "from pathlib import Path; p=Path('docs/program/agent/20261218102632_run-the-declared-end-to-end-commands-fro.transcript.jsonl'); print(p.exists(), p.stat().st_size if p.exists() else 0)"] — check transcript size for this task
- run: ['grep', '-rn', 'FORGEL_E2E_SCENARIOS', 'tests/e2e', 'src/forgel', 'tests'] — see scenario selection convention in e2e drivers
- read_file: tests/e2e/run_release_session_e2e.py — see how named scenarios and reset are structured in another driver
- read_file: tests/e2e/run_self_hosting_e2e.py — see scenario driver structure and report/args
- read_file: tests/e2e/run_release_session_e2e.py — see FORGEL_E2E_SCENARIOS handling
- read_file: tests/e2e/run_client_terminal_e2e.py — see scenario selection and reset reporting
- search_files: def scenario_selection @ src/forgel — locate scenario selection helper
- search_files: scenario_selection @ tests/e2e — find scenario_selection usage in drivers
- read_file: tests/e2e/run_client_terminal_e2e.py — read scenario_selection implementation and scenario reset pattern
- read_file: tests/e2e/run_release_session_e2e.py — see how named scenarios run in reverse orders with reset
- read_file: src/forgel/project_config.py — check project_config imports for cycles
- read_file: src/forgel/layout.py — understand layout paths and repo_path for acceptance repo detection
- edit_file: src/forgel/environment.py — use replace to route an acceptance declaration to its own repository
- edit_file: src/forgel/environment.py — read the declaration solely from the acceptance repository and fail clearly when it is missing or incomplete
- edit_file: src/forgel/task_qa.py — load the e2e launch declaration from the acceptance repository and verify its engine target
- edit_file: src/forgel/task_qa.py — let task QA use the acceptance declaration for e2e checks while preserving the working contract for task checks
- edit_file: src/forgel/task_qa.py — apply each check's own contract environment so e2e never inherits working-repository sources
- edit_file: src/forgel/task_qa.py — run each sandbox check group with the contract that owns its workdir
- read_file: src/forgel/task_qa.py — re-read task QA main flow after edits
- edit_file: src/forgel/task_qa.py — fail task QA clearly when the separated declaration is missing or its named engine version is unavailable
- edit_file: src/forgel/task_qa.py — report deferred e2e against the acceptance declaration workdir
- edit_file: src/forgel/task_qa.py — report runtime against the loaded e2e declaration
- edit_file: src/forgel/task_qa.py — catch the engine's EnvironmentError rather than the builtin OSError alias
- edit_file: src/forgel/release_train.py — fail the release-level e2e run clearly for a missing declaration or unavailable engine version
- edit_file: src/forgel/specs.py — let the requirements writer see the e2e commands the acceptance repository declares
- edit_file: src/forgel/orchestrator.py — run the legacy verification stage from the same layout-dependent declaration
- read_file: src/forgel/orchestrator.py — check orchestrator environment imports
- edit_file: src/forgel/orchestrator.py — import the declaration loader and engine-target verification used by QA
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel'] — check the edited engine modules compile
- read_file: src/forgel/program_manifest.py — verify how entries(layout) reads repository metadata for fixtures
- search_files: def update_task|def create_task @ src/forgel/tasks.py — check task creation/update signatures for e2e fixture
- read_file: src/forgel/layout.py — verify repo_path resolution for minimal linked fixture
- read_file: src/forgel/tasks.py — check create_task and update_task arguments
- read_file: src/forgel/tasks.py — check update_task allowed keys
- edit_file: tests/e2e/run_control_e2e.py — declare named control-extraction scenarios and build a fresh fixture for the separated-layout proof
- read_file: tests/e2e/run_control_e2e.py — read scenario runner opening and report section
- read_file: tests/e2e/run_control_e2e.py — read scenario runner closing section
- read_file: tests/e2e/run_control_e2e.py — read the start of the existing scenario function
- edit_file: tests/e2e/run_control_e2e.py — let each named scenario start from its own fresh temporary tree
- edit_file: tests/e2e/run_control_e2e.py — return the existing scenario's checks to the shared reporter
- edit_file: tests/e2e/run_control_e2e.py — add the declared separated-layout real-run scenario with fresh state per scenario and named selection
- edit_file: environment.yaml — declare the control-extraction unit's two named scenarios, leaving the other declared sets unchanged
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_task_qa', 'tests.test_e2e_policy', 'tests.test_environment'] — run affected existing unit tests after engine changes
- edit_file: src/forgel/environment.py — treat only an actual separate acceptance repository as the declaration source so legacy and combined layouts stay unchanged
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_e2e_policy', 'tests.test_environment'] — verify legacy and combined layout tests pass after the acceptance detection fix
- run: ['env', 'FORGEL_E2E_SCENARIOS=acceptance_e2e', 'python3', 'tests/e2e/run_control_e2e.py'] — run the new separated-layout end-to-end scenario
- edit_file: tests/e2e/run_control_e2e.py — keep the standard e2e folder free at adoption so the local fixture chooses the default layout
- edit_file: tests/e2e/run_control_e2e.py — add the acceptance scenario script and declaration before control extraction
- edit_file: tests/e2e/run_control_e2e.py — prepare the scenario assets in the working repository before extracting control
- run: ['env', 'FORGEL_E2E_SCENARIOS=acceptance_e2e', 'python3', 'tests/e2e/run_control_e2e.py'] — rerun the new separated-layout scenario after fixture adjustment
- run: ['env', 'FORGEL_E2E_SCENARIOS=acceptance_e2e,control_extraction', 'python3', 'tests/e2e/run_control_e2e.py'] — run both declared control-extraction scenarios in reverse order to confirm order independence
- run: ['env', 'FORGEL_E2E_SCENARIOS=control_extraction,acceptance_e2e', 'python3', 'tests/e2e/run_control_e2e.py'] — run both declared scenarios in declared order after the new one
- edit_file: tests/test_e2e_layout.py — prepare imports for declaration source and real-run declaration tests
- edit_file: tests/test_e2e_layout.py — assert the combined layout reads the same declaration through both loaders
- edit_file: tests/test_e2e_layout.py — cover declaration sourcing, fail-fast, engine target verification and workdir/immutability
- edit_file: tests/test_e2e.py — cover deterministic named scenario selection and order independence
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_task_qa', 'tests.test_e2e_policy', 'tests.test_environment', 'tests.test_e2e'] — run added and affected unit tests
- run: ['ls', 'tests'] — choose related test modules to verify the core edits
- run: ['python3', '-m', 'unittest', 'tests.test_adopt', 'tests.test_planner', 'tests.test_release_train', 'tests.test_specs', 'tests.test_integration', 'tests.test_qa_env_command', 'tests.test_environment_env_prefix', 'tests.test_sandbox', 'tests.test_capabilities'] — verify callers of the changed environment loading and QA paths
- run: ['grep', '-n', 'load_environment', 'src/forgel/orchestrator.py'] — confirm whether orchestrator still needs the old import
- run: ['python3', '-m', 'compileall', '-q', 'src', 'tests'] — compile the whole source and test tree after edits
- run: ["git", "diff", "--stat"] — review the change set size and files
- edit_file: src/forgel/orchestrator.py — drop the now-unused import after QA switched to the declaration loader
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_e2e'] — run the exact changed test modules for the final verification
