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
