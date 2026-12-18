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
