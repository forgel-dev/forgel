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
