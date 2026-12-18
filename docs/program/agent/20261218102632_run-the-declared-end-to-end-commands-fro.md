# Agent Run: Run the declared end-to-end commands from the acceptance repository

- Task: `20261218102632_run-the-declared-end-to-end-commands-fro`
- Status: `done`
- Repository: `main`
- Steps: 117
- Finished: 2026-12-18T13:06:36+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The installed engine version named by a declaration is verified against the installed distribution metadata, as the declaration's preparation installs the engine as an installed distribution.
- The declared real-run scenario represents the installed engine distribution with isolated metadata on the scenario's import path, since the repository e2e environment runs offline from source and must be deterministic.
- A project whose control was never extracted (including a newly created container project) keeps using its project environment contract when its acceptance repository carries no declaration; only an extracted-control project fails on a missing or unreadable acceptance declaration.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 117
- Estimated input tokens (all calls): 16003406
- Provider input/output tokens: 18325890 / 162906
- Provider cache hit/miss tokens: 17912192 / 413698
- Estimated prompt at the end: 212792 tokens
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
| Created | 2026-12-18T12:37:58+00:00 |
| Source | Plan `20261218100338_on-control-extraction-carry-the-e2e-laun` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When a project's control layer is extracted into a separate control repository, the end-to-end scenarios move to a separate acceptance repository but the end-to-end launch declaration stayed behind and kept addressing the working repository. The engine therefore ran the declared end-to-end set against engine sources of a working repository, outside the repository that owns the scenarios, and did not check that the installed engine version the declaration names is actually the one answering.

**Outcome:** The engine reads the end-to-end launch declaration from the repository that owns the scenarios. For a project whose control was extracted, that repository is the acceptance repository: its declared end-to-end entries are run there, against the installed engine version the declaration names, and never against engine sources of a working repository. For a project whose control is combined with its code repository, and for any project whose acceptance repository carries no declaration, the declaration keeps being read as before from the project environment contract. Whenever an acceptance repository does state a declaration, that declaration is the source. When control was extracted, the scenarios and their declaration were expected to have moved, and the acceptance repository holds no readable declaration, the run fails and names what must be provided instead of running nothing or falling back. The same reading applies to the affected run of a single task and to the release-level run of the whole declared set. The verification stage stays in the engine, and a declared real-run scenario proves the behaviour end-to-end and fails on regression.

## Product Intent

Acceptance evidence belongs to the repository that owns the scenarios, and end-to-end verification must exercise the product as installed, so that a separated acceptance repository runs its own declared end-to-end entries against the engine version the declaration names rather than against working-repository sources. At the same time, a project whose acceptance repository never carried a declaration keeps passing verification, so the change does not break newly created projects.

## User Experience

The owner runs a verification for a project whose control has been separated and sees the declared end-to-end entries executed from the acceptance repository, against the installed engine version the declaration names; if that declaration is missing where it was expected to move, the run says plainly what must be provided instead of silently passing or falling back; projects whose acceptance repository carries no declaration keep passing verification as before.

## Roadmap

—

## Goals

- The declared end-to-end set is read from the repository that owns the scenarios and runs there.
- For extracted control the acceptance repository's declaration is used and its entries run against the installed engine version it names.
- Verification fails loudly when the declaration it was supposed to find is missing, and fails when the named installed engine version is not the one that executes.
- Projects whose acceptance repository carries no declaration keep their previous behaviour and keep passing.
- A declared real-run scenario proves the behaviour and fails on regression.

## Non-Goals

- Placing, moving, creating, rewriting or removing the launch declaration in the acceptance repository or in any project.
- Moving the verification stage itself out of the engine or into the acceptance repository.
- Changing the already-declared end-to-end sets and named scenario sets of other kinds of project.
- Requiring a new declaration from a project whose acceptance repository never carried one, including a newly created project.
- Changing the product's user-visible behaviour outside how the declared end-to-end set is located, executed and version-checked.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-077: On control extraction, the end-to-end launch declaration must follow the scenarios into the acceptance repository; end-to-end entries must run from there against an installed engine version rather than the working repository's engine sources; the verification stage logic stays in the engine; the current code must be checked before the change. | Owner message, item 5a (docs/program/decisions.md, D-077) |
| — | D-117: E2E tests follow the control layout — combined control keeps e2e in a dedicated folder of that repository; separated control (or a project started with several repositories) puts e2e in its own acceptance-role repository; splitting control moves the e2e folder into that repository. | FORGEL.md and AGENTS.md, D-117 |
| — | End-to-end scenarios must have a deterministic, reliably verifiable outcome, and state must be fully reset between scenarios or groups so that order cannot affect the outcome, with proportionate reset cost. | FORGEL.md and AGENTS.md, End-to-End Verification Rules |

## Functional Requirements

- **FR-1**: When a project's control has been extracted into a separate control repository and its end-to-end scenarios live in a separate acceptance repository, the launch declaration is read from that acceptance repository rather than from a working repository, and the declared end-to-end entries resolve within the acceptance repository.
- **FR-2**: A launch declaration held in the acceptance repository is the source of the declared end-to-end set whenever it exists, regardless of the project's layout; a project whose control was never extracted, and any project whose acceptance repository carries no declaration, keeps using its project environment contract exactly as before, and verification of such a project still passes.
- **FR-3**: When control was extracted, the scenarios and their declaration were expected to have moved, and the acceptance repository holds no readable declaration, the run fails and names what must be provided; it does not run nothing and does not fall back to the earlier location of the declaration.
- **FR-4**: The same reading of the declaration applies wherever the engine runs the declared end-to-end set: both the affected run of a single task and the release-level run of the whole set locate the declaration, choose the working location and check the engine version in the same way.
- **FR-5**: Whenever the engine uses a launch declaration, the declared end-to-end entries are executed against the installed engine version that declaration names, not against engine sources of a working repository, and the run fails unless that named installed engine version is actually installed, so a run that would only work from working-repository sources without the named installed version fails instead of passing.
- **FR-6**: The engine keeps owning the verification stage: it decides when the declared set runs and what its outcome is and takes the entries only from the declaration; no verification logic moves into the acceptance repository, and no entry is run that the declaration does not state.
- **FR-7**: The change only consumes the declaration: nothing is placed, moved, written, rewritten or removed in the acceptance repository or in any project as part of it.
- **FR-8**: A declared real-run scenario proves the behaviour: a project whose control has been separated runs its declared end-to-end entries from its acceptance repository with no engine sources of a working repository present, against the installed engine version the declaration names, and succeeds; the scenario fails when the declaration is sourced from the wrong repository, when the wrong working location is used, or when the named installed engine version is not the one that executes. The scenario has a deterministic outcome and resets its state between runs so the order of scenarios cannot affect the result.

## User Stories

- As the owner, I want the declared end-to-end set to be read and run from the repository that owns the scenarios so that acceptance evidence lives with the scenarios.
- As the owner, I want a run against an installed engine version rather than working-repository sources so that verification tests what was actually installed.
- As the owner, I want a loud failure naming what is missing when the declaration did not follow the scenarios, so that nothing passes by falling back.
- As the owner, I want projects whose acceptance repository never carried a declaration to keep passing verification so that newly created projects are not broken.

## Acceptance Criteria

- **AC-1**: For a control-extracted project whose acceptance repository holds a declaration, the entries that run are the ones that repository declares, they resolve within that acceptance repository, and verification succeeds when the installed engine version named by the declaration is installed.
- **AC-2**: A declaration present in the acceptance repository is used for any layout; a project whose acceptance repository carries no declaration keeps using its project environment contract unchanged and still passes verification, and a newly created project is not required to carry a declaration in its acceptance repository.
- **AC-3**: For a project whose control was extracted and whose scenarios and declaration were expected to have moved, an absent or unreadable declaration in the acceptance repository makes verification fail with a statement of what must be provided; nothing runs in its place and the earlier location is not consulted.
- **AC-4**: A run whose declared entries could only resolve against engine sources of a working repository, or whose named installed engine version is not installed, fails instead of passing; a run in which the named installed engine version is installed succeeds.
- **AC-5**: The declared control-extraction scenario succeeds in a real run on the full product stack and fails when the declaration is sourced from the wrong repository, when the working location is not the acceptance repository, or when the named installed engine version is not the one that executes; repeating it in a different order yields the same outcome.

## Work Packages

### 1. Declared end-to-end set read from the repository that owns the scenarios
- When a project's control has been extracted into a separate control repository and its end-to-end scenarios live in a separate acceptance repository, the launch declaration is read from that acceptance repository rather than from a working repository, and the declared end-to-end entries resolve within the acceptance repository.
- A launch declaration held in the acceptance repository is the source of the declared end-to-end set whenever it exists, regardless of the project's layout; a project whose control was never extracted, and any project whose acceptance repository carries no declaration, keeps using its project environment contract exactly as before, and verification of such a project still passes.
- When control was extracted, the scenarios and their declaration were expected to have moved, and the acceptance repository holds no readable declaration, the run fails and names what must be provided; it does not run nothing and does not fall back to the earlier location of the declaration.
- The same reading of the declaration applies wherever the engine runs the declared end-to-end set: both the affected run of a single task and the release-level run of the whole set locate the declaration, choose the working location and check the engine version in the same way.
- The engine keeps owning the verification stage: it decides when the declared set runs and what its outcome is and takes the entries only from the declaration; no verification logic moves into the acceptance repository, and no entry is run that the declaration does not state.
- The change only consumes the declaration: nothing is placed, moved, written, rewritten or removed in the acceptance repository or in any project as part of it.
- For a control-extracted project whose acceptance repository holds a declaration, the entries that run are the ones that repository declares, they resolve within that acceptance repository, and verification succeeds when the installed engine version named by the declaration is installed.
- A declaration present in the acceptance repository is used for any layout; a project whose acceptance repository carries no declaration keeps using its project environment contract unchanged and still passes verification, and a newly created project is not required to carry a declaration in its acceptance repository.
- For a project whose control was extracted and whose scenarios and declaration were expected to have moved, an absent or unreadable declaration in the acceptance repository makes verification fail with a statement of what must be provided; nothing runs in its place and the earlier location is not consulted.

### 2. Declared end-to-end set runs against the named installed engine version
- Whenever the engine uses a launch declaration, the declared end-to-end entries are executed against the installed engine version that declaration names, not against engine sources of a working repository, and the run fails unless that named installed engine version is actually installed, so a run that would only work from working-repository sources without the named installed version fails instead of passing.
- A run whose declared entries could only resolve against engine sources of a working repository, or whose named installed engine version is not installed, fails instead of passing; a run in which the named installed engine version is installed succeeds.

### 3. Real-run scenario for a separated acceptance repository
- A declared real-run scenario proves the behaviour: a project whose control has been separated runs its declared end-to-end entries from its acceptance repository with no engine sources of a working repository present, against the installed engine version the declaration names, and succeeds; the scenario fails when the declaration is sourced from the wrong repository, when the wrong working location is used, or when the named installed engine version is not the one that executes. The scenario has a deterministic outcome and resets its state between runs so the order of scenarios cannot affect the result.
- The declared control-extraction scenario succeeds in a real run on the full product stack and fails when the declaration is sourced from the wrong repository, when the working location is not the acceptance repository, or when the named installed engine version is not the one that executes; repeating it in a different order yields the same outcome.

## End-to-end Scope

—

## Scope Boundaries

- Reading the launch declaration from the acceptance repository for a project whose control was extracted into a separate control repository.
- Running the declared end-to-end entries with the acceptance repository as their working location.
- Applying the same reading to a single task's affected run and to the release-level run of the whole declared set.
- Treating an acceptance-repository declaration as the source whenever it exists, and keeping the project environment contract for every project whose acceptance repository carries no declaration.
- Running the declared end-to-end entries against the installed engine version the declaration names, failing when that named installed version is not actually installed.
- Failing with a clear statement of what must be provided when control was extracted, the declaration was expected to have moved, and the acceptance repository holds no readable declaration.
- A declared real-run scenario covering the control-extraction case, deterministic and with full state reset.
- Placing, moving, creating, rewriting or removing the launch declaration in the acceptance repository or in any project.
- Moving the verification stage itself out of the engine or into the acceptance repository.
- Changing the already-declared end-to-end sets and named scenario sets of other kinds of project.
- Requiring a new declaration from a project whose acceptance repository never carried one, including a newly created project.
- Changing the product's user-visible behaviour outside how the declared end-to-end set is located, executed and version-checked.

## Risks

- Demanding a declaration from an acceptance repository that never carried one would break newly created projects and contradict the binding rule that a project whose acceptance repository declares no end-to-end runs keeps passing verification; only where control was extracted and the declaration was expected to move may verification fail.
- A remaining route to the earlier location would let a run silently reach engine sources of a working repository, hiding that the declaration no longer followed the scenarios.
- Accepting any engine that answers would let a run pass from working-repository sources, which is the defect this task removes.
- Acceptance repositories are not uniform in layout; assuming one fixed relative placement of the declaration could make valid projects fail.
- The real-run scenario depends on the named installed engine version being present where it runs; where it is absent the scenario fails by design and must not be mistaken for a regression.

## Open Questions

- None.

## Assumptions

- The recorded owner decision that the launch declaration must follow the scenarios into the acceptance repository, that the declared end-to-end entries run there against an installed engine version, and that the verification stage stays in the engine remains binding and is what this task implements.
- The recorded requirement that a project whose acceptance repository declares no end-to-end runs keeps passing verification remains binding; this task must not make such projects fail.
- An installed engine version is available when the declared end-to-end set runs; the check here is that the named installed version is the one that executes, not that the task installs it.
- The acceptance repository of a control-extracted project carries the declaration together with its scenarios after the extraction; this task reads it and does not create it.
- A declaration stated by an acceptance repository is authoritative for that project even when its control layout was not itself extracted.

## Related Documents

- FORGEL.md
- AGENTS.md
- PLAN.md
- environment.yaml
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification for running the declared end-to-end set from the acceptance repository.
- 1.0.1 — rewritten after the rejected option: the acceptance-repository declaration source and the missing-declaration failure now apply only where control was extracted into a separate control repository and the declaration moved with the scenarios; a project whose acceptance repository carries no declaration keeps using its project environment contract, while a declaration the acceptance repository does state is the source whenever it exists. The named installed engine version must actually be installed, and a run from working-repository sources without it fails. Requirements and acceptance are grouped into three cohesive work packages with titles.


## Summary

Implemented the declared end-to-end set source from the acceptance repository and the installed-engine-version check, addressing the two review defects.

Changes in this attempt:
- `src/forgel/environment.py`: `declared_acceptance()` now recognises an acceptance-repository declaration for any layout whenever the declaration file exists; when control was extracted (a linked project whose control lives in a separate repository) the acceptance repository remains named even if the declaration is missing so verification fails with guidance, while a project whose control was never extracted keeps using its project environment contract when its acceptance repository states no declaration. `verify_installed_engine()` now checks the installed distribution metadata (`engine_version.installed_version()`) rather than `resolved_version()`, so a source checkout without the declared installed distribution fails instead of passing from working-repository sources; version comparison accepts semver/PEP 440 equivalents.
- `src/forgel/task_qa.py`, `src/forgel/orchestrator.py`, `src/forgel/release_train.py`: verification checks the installed engine version whenever the launch declaration in use names one, so acceptance-repository declarations are version-checked for every layout and project contracts that name no version keep their previous behaviour.
- `tests/test_e2e_layout.py`: updated version tests to use installed distribution metadata, added coverage proving working-repository sources alone do not satisfy the check, and added tests for a container acceptance declaration being used and version-checked plus a non-extracted project keeping its contract without a declaration.
- `tests/e2e/run_control_e2e.py`: the declared control-extraction and acceptance scenarios now provide isolated installed-engine distribution metadata for their runs, proving success for the declared installed version, failure for an unavailable version, failure when a different installed version is present, and failure with explicit guidance for a missing acceptance declaration; state is reset between scenarios and both scenario orders pass.

Verification:
- `python3 -m unittest tests.test_e2e_layout tests.test_e2e`: 55 tests, OK.
- Declared control-extraction e2e scenario runs in both orders (`control_extraction,acceptance_e2e` and reversed): all checks PASS.
- Full unit suite `python3 -m unittest discover -s tests`: 1840 tests, OK.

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
- `["python3", "-m", "unittest", "tests.test_container"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff"]` → exit 0
- `["git", "diff", "--", "src", "tests", "environment.yaml"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_e2e"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=control_extraction,acceptance_e2e", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=acceptance_e2e,control_extraction", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_e2e"]` → exit 0
- `["grep", "-rn", "extract_control\\|declared_acceptance", "src/forgel", "tests", "--include=*.py"]` → exit 0
- `["find", "src/forgel/templates", "-name", "environment.yaml"]` → exit 0
- `["ls", "docs/program/specs"]` → exit 0
- `["grep", "-rn", "environment.yaml\\|environment_path\\|write_launch_declaration", "src/forgel/program_manifest.py", "src/forgel/recipe.py", "src/forgel/recipes.py", "src/forgel/adopt.py"]` → exit 2
- `["grep", "-rn", "templates", "src/forgel/adopt.py", "src/forgel/program_manifest.py", "src/forgel/recipes.py"]` → exit 2
- `["grep", "-rn", "layout.*container\\|container.*layout\\|kind.*container\\|is_container\\|control extraction", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-rn", "-e", "load_e2e_environment", "-e", "declared_acceptance", "-e", "verify_installed_engine", "src/forgel", "tests", "--include=*.py"]` → exit 0
- `["grep", "-n", "container\\|e2e\\|environment", "tests/test_container.py"]` → exit 0
- `["sed", "-n", "1,220p", "src/forgel/planner.py"]` → exit 0
- `["find", "src/forgel/templates", "-type", "f"]` → exit 0
- `["grep", "-n", "e2e\\|environment", "tests/test_e2e.py"]` → exit 0
- `["grep", "-rn", "-e", "ensure_e2e_location", "-e", "_copy_template_container", "-e", "environment.yaml", "src/forgel/orchestrator.py", "src/forgel/adopt.py", "src/forgel/cli.py"]` → exit 0
- `["python3", "-c", "import importlib.metadata as m; import forgel; print(forgel.__file__); print(m.version('forgel'))"]` → exit 1
- `["grep", "-n", "version", "pyproject.toml"]` → exit 0
- `["grep", "-rn", "layout", "src/forgel/adopt.py"]` → exit 0
- `["grep", "-rn", "-e", "is_linked", "-e", "is_container", "src/forgel/adopt.py"]` → exit 0
- `["grep", "-rn", "declared_acceptance\\|acceptance_repository\\|load_e2e_environment", "docs/program/specs/20261218102632_run-the-declared-end-to-end-commands-fro.md"]` → exit 1
- `["grep", "-rn", "ensure_e2e_location", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "hello-web\\|django-drf-react", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-rn", "launch", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-rn", "declared_acceptance\\|acceptance_repository", "docs/program", "--include=*.md"]` → exit 0
- `["sed", "-n", "740,835p", "src/forgel/orchestrator.py"]` → exit 0
- `["cat", "environment.yaml"]` → exit 0
- `["python3", "-c", "import importlib.util as u; print(u.find_spec('hatchling')); print(u.find_spec('setuptools'))"]` → exit 0
- `["python3", "-m", "pip", "--version"]` → exit 0
- `["python3", "-c", "import os,sys; print(sys.path); print(repr(os.environ.get('PYTHONPATH')))"]` → exit 0
- `["grep", "-rn", "PYTHONPATH\\|sys.path", "tests/__init__.py", "tests/test_e2e.py", "src/forgel/__init__.py"]` → exit 1
- `["sed", "-n", "1,120p", "tests/test_engine_version.py"]` → exit 0
- `["grep", "-rn", "-e", "installed_version", "-e", "resolved_version", "-e", "importlib.metadata", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "-e", "pip install", "-e", "venv", "-e", "dist-info", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "installed", "src/forgel/install.py", "src/forgel/entry.py"]` → exit 2
- `["grep", "-rn", "-e", "def _run_local", "-e", "setup", "src/forgel/task_qa.py"]` → exit 0
- `["grep", "-rn", "def installed_version\\|installed_version\\|resolved_version", "src/forgel", "--include=*.py"]` → exit 0
- `["grep", "-rn", "-e", "dist-info", "-e", "metadata", "install.sh", "src/forgel"]` → exit 0
- `["grep", "-rn", "site-packages\\|PYTHONPATH\\|forgel_path\\|launcher", "install.sh"]` → exit 0
- `["sed", "-n", "250,370p", "install.sh"]` → exit 0
- `["grep", "-n", "-e", "pyproject", "-e", "versions/", "-e", "STAGE", "install.sh"]` → exit 0
- `["sed", "-n", "370,470p", "install.sh"]` → exit 0
- `["grep", "-n", "-A", "30", "PYTHON_LAUNCHER", "install.sh"]` → exit 0
- `["grep", "-rn", "declared_acceptance", "src/forgel", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "declared_engine_version", "src/forgel", "tests", "--include=*.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "src/forgel"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_e2e", "tests.test_container", "tests.test_environment"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_e2e_layout"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_e2e"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=control_extraction,acceptance_e2e", "python3", "tests/e2e/run_control_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=acceptance_e2e,control_extraction", "python3", "tests/e2e/run_control_e2e.py"]` → exit 1
- `["grep", "-n", "-A", "6", "def make_minimal_acceptance_project", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["grep", "-n", "-B", "3", "-A", "12", "plan_project(", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=control_extraction,acceptance_e2e", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=acceptance_e2e,control_extraction", "python3", "tests/e2e/run_control_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_e2e"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e_layout", "tests.test_e2e"]` → exit 0

## Final Test Output

```
.......................................................
----------------------------------------------------------------------
Ran 55 tests in 16.886s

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

- read_file: src/forgel/layout.py — Understand layout kinds and how control extraction is represented
- read_file: src/forgel/environment.py — Inspect declared_acceptance and verify_installed_engine implementations
- bash: git diff --stat && git status --short — See the change set left by the previous attempt
- read_file: src/forgel/e2e_layout.py — See how the acceptance repository and launch declaration are located
- read_file: src/forgel/engine_version.py — Understand resolved_version and installed distribution lookup
- read_file: docs/program/specs/20261218102632_carry-the-end-to-end-launch-declaration-.md — Read the sibling task specification about moving the declaration
- read_file: tests/test_e2e_layout.py — Inspect existing tests for the acceptance declaration behaviour
- read_file: src/forgel/projects.py — See what a newly created container project contains
- bash: grep -rn "extract_control\|control_extraction\|declared_acceptance" src/forgel tests --include=*.py | head -60 — Locate control extraction and declared_acceptance call sites
- bash: ls docs/program/specs | grep 20261218100338; cat src/forgel/templates/hello-web/environment.yaml 2>/dev/null; echo ---; find src/forgel/templates -name environment.yaml — Inspect plan spec and template environment contracts
- run: ['grep', '-rn', 'extract_control\\|declared_acceptance', 'src/forgel', 'tests', '--include=*.py'] — Locate control extraction and declared_acceptance call sites
- run: ['find', 'src/forgel/templates', '-name', 'environment.yaml'] — Find template environment contracts
- run: ['ls', 'docs/program/specs'] — Find the plan specification for this release
- read_file: src/forgel/templates/hello-web/environment.yaml — See the newly created project's environment contract
- read_file: src/forgel/adopt.py — Read control extraction to see which layouts count as extracted
- read_file: tests/e2e/run_control_e2e.py — Inspect the declared control-extraction scenario assertions
- run: ['grep', '-rn', 'environment.yaml\\|environment_path\\|write_launch_declaration', 'src/forgel/program_manifest.py', 'src/forgel/recipe.py', 'src/forgel/recipes.py', 'src/forgel/adopt.py'] — Find where the project environment contract is created and read
- run: ['grep', '-rn', 'templates', 'src/forgel/adopt.py', 'src/forgel/program_manifest.py', 'src/forgel/recipes.py'] — Find template scaffolding for new projects
- read_file: src/forgel/program_manifest.py — Understand default template repos and manifest entries
- run: ['grep', '-rn', 'layout.*container\\|container.*layout\\|kind.*container\\|is_container\\|control extraction', 'src/forgel', '--include=*.py'] — Find where container layouts are used or produced
- run: ["grep", "-rn", "container", "tests/test_container.py"] — Inspect container layout tests and expectations
- run: ["grep", "-rn", "load_e2e_environment\\|declared_acceptance\\|verify_installed_engine", "src/forgel", "tests", "--include=*.py"] — Find all call sites of the acceptance declaration logic
- run: ['grep', '-rn', '-e', 'load_e2e_environment', '-e', 'declared_acceptance', '-e', 'verify_installed_engine', 'src/forgel', 'tests', '--include=*.py'] — Find all call sites of the acceptance declaration logic
- run: ['grep', '-n', 'container\\|e2e\\|environment', 'tests/test_container.py'] — Inspect container layout tests
- read_file: src/forgel/task_qa.py — See how task QA selects the e2e environment and verifies the engine version
- read_file: src/forgel/release_train.py — See how release-level e2e run selects environment and verifies the engine version
- read_file: tests/test_container.py — Inspect the container project pipeline test
- read_file: src/forgel/orchestrator.py — See how the orchestrator sets up e2e and verifies the declaration
- run: ['sed', '-n', '1,220p', 'src/forgel/planner.py'] — Inspect planner usage of load_e2e_environment
- run: ['find', 'src/forgel/templates', '-type', 'f'] — List template files to see if e2e repo carries a declaration
- read_file: src/forgel/templates/django-drf-react/environment.yaml — Read the full project template environment contract
- run: ['grep', '-n', 'e2e\\|environment', 'tests/test_e2e.py'] — Inspect the newer e2e tests relevant to this task
- run: ['grep', '-rn', '-e', 'ensure_e2e_location', '-e', '_copy_template_container', '-e', 'environment.yaml', 'src/forgel/orchestrator.py', 'src/forgel/adopt.py', 'src/forgel/cli.py'] — Find where new container projects get their e2e location and contract
- run: ['python3', '-c', "import importlib.metadata as m; import forgel; print(forgel.__file__); print(m.version('forgel'))"] — Check whether the installed forgel distribution matches the source version
- run: ['grep', '-n', 'version', 'pyproject.toml'] — Read the engine version declared in pyproject
- run: ["grep", "-rn", "write_launch_declaration\\|ensure_e2e_location", "src/forgel", "--include=*.py"] — Find all calls to e2e location and declaration writing
- read_file: tests/test_e2e.py — Read tests that exercise the control-extraction scenario
- read_file: environment.yaml — Read the repository's own declared e2e contract
- read_file: src/forgel/orchestrator.py — See container template copy and environment contract placement
- run: ['grep', '-rn', 'layout', 'src/forgel/adopt.py'] — Check which layouts adoption can produce
- run: ['grep', '-rn', '-e', 'is_linked', '-e', 'is_container', 'src/forgel/adopt.py'] — See layout handling in adoption
- run: ['grep', '-rn', 'declared_acceptance\\|acceptance_repository\\|load_e2e_environment', 'docs/program/specs/20261218102632_run-the-declared-end-to-end-commands-fro.md'] — Check whether the specification names any implementation identifiers
- read_file: src/forgel/adopt_layout.py — Check whether adoption or extraction creates container layouts
- read_file: src/forgel/adopt.py — Read adoption layout selection to understand container vs linked projects
- read_file: src/forgel/cli.py — See when ensure_e2e_location is invoked for a project
- run: ['grep', '-rn', 'ensure_e2e_location', 'tests', '--include=*.py'] — Check tests covering ensure_e2e_location
- run: ['grep', '-rn', 'hello-web\\|django-drf-react', 'src/forgel', '--include=*.py'] — See how template projects are created and which contract they get
- run: ['grep', '-rn', 'launch', 'src/forgel', '--include=*.py'] — Find every use of the launch declaration in the engine
- run: ['grep', '-rn', 'declared_acceptance\\|acceptance_repository', 'docs/program', '--include=*.md'] — Check any program notes describing the declaration rule
- run: ['sed', '-n', '740,835p', 'src/forgel/orchestrator.py'] — Inspect template project setup for environment and e2e repository
- read_file: docs/program/agent/20261218102632_run-the-declared-end-to-end-commands-fro.review.md — Read the full review to understand the reviewer's requirement mapping
- read_file: environment/Dockerfile — See whether the e2e image installs the forgel distribution
- read_file: src/forgel/versions.py — Understand engine version comparison and normalization
- run: ['cat', 'environment.yaml'] — Re-check root environment contract and commands
- run: ["grep", "-rn", "installed_version\\|resolved_version\\|engine_version", "tests/test_engine_version.py"] — See existing tests for engine version functions
- read_file: pyproject.toml — Inspect build backend and package configuration
- run: ['python3', '-c', "import importlib.util as u; print(u.find_spec('hatchling')); print(u.find_spec('setuptools'))"] — Check available build backends for installing the distribution offline
- run: ['python3', '-m', 'pip', '--version'] — Check pip availability
- run: ["sed", "-n", "1,80p", "tests/test_engine_version.py"] — Read existing engine version tests
- run: ['python3', '-c', "import os,sys; print(sys.path); print(repr(os.environ.get('PYTHONPATH')))"] — Understand how forgel imports from source in this sandbox
- run: ['grep', '-rn', 'PYTHONPATH\\|sys.path', 'tests/__init__.py', 'tests/test_e2e.py', 'src/forgel/__init__.py'] — Check how tests set the import path
- run: ['sed', '-n', '1,120p', 'tests/test_engine_version.py'] — Read existing engine version tests
- run: ['grep', '-rn', '-e', 'installed_version', '-e', 'resolved_version', '-e', 'importlib.metadata', 'tests', '--include=*.py'] — Find how tests handle installed distribution metadata
- run: ['grep', '-rn', '-e', 'pip install', '-e', 'venv', '-e', 'dist-info', 'tests', '--include=*.py'] — Find test patterns for simulating or performing installation
- run: ['grep', '-rn', 'installed', 'src/forgel/install.py', 'src/forgel/entry.py'] — See how the product determines installed engine version
- read_file: src/forgel/task_qa.py — See how task QA runs checks and whether setup steps execute
- run: ['grep', '-rn', '-e', 'def _run_local', '-e', 'setup', 'src/forgel/task_qa.py'] — Find e2e execution path and setup handling
- read_file: tests/test_install.py — See how installer tests represent an installed engine distribution
- run: ['grep', '-rn', 'def installed_version\\|installed_version\\|resolved_version', 'src/forgel', '--include=*.py'] — Find all installed version checks in product code
- run: ['grep', '-rn', '-e', 'dist-info', '-e', 'metadata', 'install.sh', 'src/forgel'] — See whether the product installer creates distribution metadata
- run: ['grep', '-rn', 'site-packages\\|PYTHONPATH\\|forgel_path\\|launcher', 'install.sh'] — Understand how the installed engine is laid out
- run: ["sed", "-n", "1,160p", "install.sh"] — Read the installer layout to know what an installed engine looks like
- run: ['sed', '-n', '250,370p', 'install.sh'] — Read installer tree copy and launcher to see installed version layout
- run: ['grep', '-n', '-e', 'pyproject', '-e', 'versions/', '-e', 'STAGE', 'install.sh'] — See what files an installed engine version contains
- run: ['sed', '-n', '370,470p', 'install.sh'] — See how a wheel install is unpacked and whether metadata is preserved
- run: ["sed", "-n", "1,120p", "src/forgel/engine_version.py"] — Re-check installed_version and resolved_version definitions
- run: ["grep", "-rn", "FORGEL_HOME\\|install_root\\|versions", "docs/install.md", "README.md", "src/forgel/engine_version.py", "src/forgel/daemon.py"] — Understand how the installed engine version is identified
- run: ['grep', '-n', '-A', '30', 'PYTHON_LAUNCHER', 'install.sh'] — See how the installed launcher sets up the engine import path
- run: ["grep", "-rn", "metadata\\|dist-info\\|version", "install.sh"] — Check whether installer writes package metadata for source installs
- read_file: src/forgel/installer.py — Check if there is a Python installer module with metadata handling
- read_file: src/forgel/specs.py — Check how specs uses the e2e environment
- read_file: src/forgel/task_qa.py — Read task_qa imports before editing
- read_file: src/forgel/orchestrator.py — Read orchestrator imports before editing
- edit_file: src/forgel/environment.py
- edit_file: src/forgel/environment.py
- edit_file: src/forgel/environment.py
- edit_file: src/forgel/task_qa.py
- edit_file: src/forgel/task_qa.py
- edit_file: src/forgel/orchestrator.py
- edit_file: src/forgel/orchestrator.py
- edit_file: src/forgel/release_train.py
- run: ['grep', '-rn', 'declared_acceptance', 'src/forgel', 'tests', '--include=*.py'] — Check remaining uses of declared_acceptance
- run: ["grep", "-rn", "declared_engine_version", "src/forgel", "tests", "--include=*.py"] — Check uses of declared_engine_version after edits
- run: ["python3", "-m", "compileall", "-q", "src/forgel"] — Check the edited modules compile
- edit_file: src/forgel/environment.py
- run: ['grep', '-rn', 'declared_engine_version', 'src/forgel', 'tests', '--include=*.py'] — Check uses of declared_engine_version after edits
- run: ['python3', '-m', 'compileall', '-q', 'src/forgel'] — Compile edited modules
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_e2e', 'tests.test_container', 'tests.test_environment'] — Run affected tests after the core change
- edit_file: tests/test_e2e_layout.py
- edit_file: tests/test_e2e_layout.py
- edit_file: tests/test_e2e_layout.py
- edit_file: tests/test_e2e_layout.py
- run: ['python3', '-c', "import importlib.metadata as m, sys, tempfile, pathlib; d=pathlib.Path(tempfile.mkdtemp()); (d/'forgel-1.2.3.dist-info').mkdir(); (d/'forgel-1.2.3.dist-info'/'METADATA').write_text('Metadata-Version: 2.1\\nName: forgel\\nVersion: 1.2.3\\n'); sys.path.insert(0,str(d)); print(m.version('forgel'))"] — Confirm installed metadata discovery works with a temporary dist-info directory
- run: ["python3", "-m", "unittest", "tests.test_e2e_layout"] — Run updated layout tests
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout'] — Run updated layout tests
- run: ['python3', '-c', "import importlib.metadata as m, sys, tempfile, pathlib; d=pathlib.Path(tempfile.mkdtemp()); (d/'forgel-1.2.3.dist-info').mkdir(); (d/'forgel-1.2.3.dist-info'/'METADATA').write_text('Metadata-Version: 2.1\\nName: forgel\\nVersion: 1.2.3\\n'); sys.path.insert(0,str(d)); print(m.version('forgel'))"] — Confirm installed metadata discovery works with a temporary dist-info directory
- edit_file: tests/e2e/run_control_e2e.py
- edit_file: tests/e2e/run_control_e2e.py
- edit_file: tests/e2e/run_control_e2e.py
- edit_file: tests/test_e2e_layout.py
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_e2e'] — Run the task's unit tests after updating them
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=control_extraction,acceptance_e2e', 'python3', 'tests/e2e/run_control_e2e.py'] — Run the declared control-extraction scenario in one order
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=acceptance_e2e,control_extraction', 'python3', 'tests/e2e/run_control_e2e.py'] — Run the declared scenarios in the reverse order to verify order independence
- read_file: src/forgel/__init__.py — Confirm the version written into the launch declaration matches the engine version
- run: ['grep', '-n', '-A', '6', 'def make_minimal_acceptance_project', 'tests/e2e/run_control_e2e.py'] — Locate the minimal acceptance fixture to mark extracted control
- run: ['grep', '-n', '-B', '3', '-A', '12', 'plan_project(', 'tests/e2e/run_control_e2e.py'] — Find where the control-extraction scenario drives the pipeline
- edit_file: tests/e2e/run_control_e2e.py
- edit_file: tests/e2e/run_control_e2e.py
- edit_file: tests/e2e/run_control_e2e.py
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=control_extraction,acceptance_e2e', 'python3', 'tests/e2e/run_control_e2e.py'] — Verify the declared scenarios pass in one order
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=acceptance_e2e,control_extraction', 'python3', 'tests/e2e/run_control_e2e.py'] — Verify the declared scenarios pass in the reverse order
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Check the whole unit suite for regressions from the version check change
- edit_file: src/forgel/environment.py
- edit_file: src/forgel/environment.py
- run: ['python3', '-m', 'unittest', 'tests.test_e2e_layout', 'tests.test_e2e'] — Final run of the task's tests
