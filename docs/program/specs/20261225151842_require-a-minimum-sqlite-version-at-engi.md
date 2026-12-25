# Task Spec: Require a minimum SQLite version at engine start and in the doctor

## Document Information

| Field | Value |
|-------|-------|
| Feature | Require a minimum SQLite version at engine start and in the doctor |
| Project | — |
| Task | `20261225151842_require-a-minimum-sqlite-version-at-engi` |
| Plan | `20261225142331_parallel-work-on-several-projects-in-one` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-25T15:18:42+00:00 |
| Source | Plan `20261225142331_parallel-work-on-several-projects-in-one` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine keeps its durable state in a database library running in write-ahead-logging mode. Releases of that library from 3.7.0 through 3.51.2 carry the WAL-reset defect: when two connections in different threads or processes write or checkpoint the same database at the same instant, pages can be overwritten and the database corrupted — this already happened in practice, with an environment shipping 3.46.1 and an index page overwriting the database header. An engine that starts on such a library opens a database it can destroy, and today nothing tells the owner that the library in use is unsafe: the engine just starts and the installation health report says nothing about it.

**Outcome:** An engine running on a database library older than 3.51.3 refuses to start work: it creates, opens and modifies no database, starts no background service, and ends unsuccessfully with a message naming the version found, the required minimum 3.51.3 and the next action the owner can take. The installation health report shows a storage-library check with the version in use, passes it on a compliant library and fails it, with the same message, on an older one — and while failing it opens no database. The installation requirements state the minimum supported version 3.51.3 as a stable requirement of the product. The comparison boundaries are proven by checks independent of the library installed on the machine running them, no substituted reported version is offered as end-to-end evidence, and the real background service still starts and completes its lifecycle on a compliant library.

## Product Intent

Forgel must never open or modify durable state on a database library that can silently corrupt it, and must tell its owner plainly and as early as possible that the runtime is below the minimum supported version and what to do about it; the installation requirements carry that minimum as a stable product requirement so an operator can prepare a compliant machine before running anything.

## User Experience

An owner whose machine has a database library older than 3.51.3 gets a clear refusal instead of a silently corrupted project database: the engine does not start, names the version it found, names the minimum 3.51.3 and says what to do next. The installation health report on the same machine shows the failing storage-library check with the same wording and ends unsuccessfully, without touching a database on the way. On a compliant machine nothing changes: the engine starts as before, the report shows the check passed together with the version it found, and the background service's own lifecycle works unchanged. Reading the installation requirements tells an operator that 3.51.3 is the minimum before installing.

## Roadmap

—

## Goals

- Never create, open or modify a database when the database library in use is older than 3.51.3.
- Report the refusal clearly, naming the version found, the minimum 3.51.3 and the next action, on every path a caller can take.
- Show the storage-library check with the version in use in the installation health report, failing it and ending unsuccessfully on an older library without touching a database.
- State the minimum supported database library version in the installation requirements.
- Prove the comparison boundaries without depending on the library of the machine that runs the checks, never accept a substituted reported version as end-to-end evidence, and keep the existing suite and the background service's lifecycle green on a compliant library.

## Non-Goals

- Building and installing the database library from sources at a pinned fresh version in the project's own images, with build-time version verification — that is a separate task of the same release and lands before this one.
- One connection per project worker thread, short transactions, busy timeout, migrations before threads start, keeping the service lock with the supervisor and a single checkpointer.
- Per-project worker threads, the supervisor, project routing and the parallel end-to-end scenarios.
- Exercising the refusal against a genuinely older database library end to end — that is later work of the release; this task's declared end-to-end scope covers only the existing background-service lifecycle on a compliant library, and a substituted reported version is never presented as end-to-end evidence.
- Checking anything about the storage library beyond its version — journal settings, feature availability, page size or other behaviour.
- Extending the installer to install or upgrade the database library.
- Stating the storage-library minimum anywhere other than the installation requirements.
- Adding any automated test, guard or assertion that reads a documentation file.
- Rewriting Forgel Code, the SDK, the Telegram bot or the web interface.
- Any change to the documented daemon API semantics — operations, results, error envelopes, protocol versions, live event stream, questions and answers, interruption.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-141: The engine may be changed if that is required to achieve the goal. | Recorded user decision log, D-141. |
| — | D-142: e2e rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and release audit — every scenario has a deterministic verifiable outcome (change the criterion or delete the scenario with justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Recorded user decision log, D-142. |
| — | D-143: Automated tests that read documentation files are forbidden; correctness of documentation is established by review of the text. | Recorded user decision log, D-143. |

## Functional Requirements

- **FR-1**: WP1-R1: When the database library the engine runs on is older than 3.51.3, the engine refuses to start work: before any database is created, opened or modified, and before the background service is started, the operation ends unsuccessfully, and no database is created, opened or changed.
- **FR-2**: WP1-R2: The refusal names the version found, the required minimum 3.51.3 and the next action the owner can take to obtain a compliant library; it never reports success, never continues in a reduced mode and never starts the background service.
- **FR-3**: WP1-R3: Versions are compared by numeric release components rather than as text: 3.51.2 is refused, 3.51.3 is accepted, and a newer library whose component has more digits (3.51.10, 3.100.0) is accepted; every version older than 3.51.3 is refused, including earlier-series releases that carry a backported fix, because the reported version alone cannot tell them apart.
- **FR-4**: WP1-R4: On a library at or above 3.51.3 the engine behaves exactly as before and no existing behaviour changes; the refusal on an older library reaches the caller on both paths — an operation the engine carries out itself and an operation a client relays to the engine — as a readable failure carrying the message of WP1-R2, never as a silent wait or an unexplained crash.
- **FR-5**: WP2-R1: The installation health report shows a storage-library check: passed, together with the version in use, when the library meets the minimum; failed, with the version found, the minimum 3.51.3 and the next action, when it is older; a failed check counts as an issue and ends the report unsuccessfully.
- **FR-6**: WP2-R2: While the database library is older than the minimum, the installation health report creates, opens and modifies no database, still runs to completion and reports the remaining checks it can perform, and ends unsuccessfully naming the failed check; the engine's own identity report stays available on such a machine because it reads no database and writes nothing.
- **FR-7**: WP3-R1: The installation requirements text of the product states the minimum supported database library version 3.51.3 as a stable requirement, that the engine checks it at start and the installation health report shows it, and what the owner does on a machine below the minimum; correctness of that text is established by review of its wording, and no automated check reads it.
- **FR-8**: WP3-R2: The comparison boundaries — refusal below the minimum and acceptance at or above it — are proven by checks that do not depend on which library the machine running them has, and a substituted reported version is never offered as end-to-end evidence for the refusal; every existing guarantee of the engine keeps passing on a compliant environment with nothing removed, skipped or weakened, and the real background service still starts and completes its own lifecycle on a compliant library.

## User Stories

- As the owner, I want the engine to refuse to start on a database library older than 3.51.3 and tell me what to do, so that no project database is corrupted by the write-ahead-log defect.
- As the owner, I want the installation health report to show the storage-library check with the version in use and fail it with instructions on an older library, so that I see the problem before any work starts.
- As an operator installing Forgel, I want the installation requirements to state the minimum database library version, so that I can prepare a compliant machine.
- As the owner, I want a substituted reported version never to count as proof of the refusal, so that the safety rule is trusted only on real behaviour.

## Acceptance Criteria

- **AC-1**: WP1-AC1: On a runtime reported as older than 3.51.3 the operation ends unsuccessfully, no database is created, opened or modified, and the background service is not started. Check: repository test gate.
- **AC-2**: WP1-AC2: The refusal names the version found, the minimum 3.51.3 and the next action the owner can take. Check: repository test gate.
- **AC-3**: WP1-AC3: The comparison boundaries hold: 3.51.2 is refused, 3.51.3 is accepted, and 3.51.10 and 3.100.0 are accepted rather than treated as older than 3.51.3. Check: repository test gate.
- **AC-4**: WP1-AC4: An operation a client relays to the engine on an older library surfaces the refusal message to the caller instead of hanging or failing with an unrelated error. Check: repository test gate.
- **AC-5**: WP2-AC1: On a compliant library the installation health report shows the storage-library check as passed together with the version in use and ends successfully when nothing else is wrong. Check: repository test gate.
- **AC-6**: WP2-AC2: On a runtime reported as older than 3.51.3 the report shows the storage-library check as failed with the version found, the minimum 3.51.3 and the next action, ends unsuccessfully, and creates, opens or modifies no database. Check: repository test gate.
- **AC-7**: WP2-AC3: With the storage-library check failing the report still runs to completion and shows the remaining checks it can perform, instead of aborting. Check: repository test gate.
- **AC-8**: WP3-AC1: The installation requirements state the minimum supported version 3.51.3, what happens at start and in the installation health report below it, and what the owner does then; no automated check reads that document. Check: review of the text.
- **AC-9**: WP3-AC2: Both the refused and the accepted comparison case are exercised in the same run regardless of the library installed on the machine running the checks, and every existing engine guarantee stays green on a compliant environment with no check removed, skipped or weakened. Check: repository test gate.
- **AC-10**: WP3-AC3: The real background service still starts and completes its own lifecycle on a compliant library. Check: the declared end-to-end scenario for the service lifecycle.
- **AC-11**: WP3-AC4: This task's evidence offers no substituted reported version as end-to-end proof for the refusal; the refused and accepted comparison cases are proven by the machine-independent checks, and the declared end-to-end run of the background service proves the start path is intact on a compliant library. Check: review of the task's evidence.

## Work Packages

### 1. Refusal to start work below the minimum library version, and acceptance at or above it
- WP1-R1: When the database library the engine runs on is older than 3.51.3, the engine refuses to start work: before any database is created, opened or modified, and before the background service is started, the operation ends unsuccessfully, and no database is created, opened or changed.
- WP1-R2: The refusal names the version found, the required minimum 3.51.3 and the next action the owner can take to obtain a compliant library; it never reports success, never continues in a reduced mode and never starts the background service.
- WP1-R3: Versions are compared by numeric release components rather than as text: 3.51.2 is refused, 3.51.3 is accepted, and a newer library whose component has more digits (3.51.10, 3.100.0) is accepted; every version older than 3.51.3 is refused, including earlier-series releases that carry a backported fix, because the reported version alone cannot tell them apart.
- WP1-R4: On a library at or above 3.51.3 the engine behaves exactly as before and no existing behaviour changes; the refusal on an older library reaches the caller on both paths — an operation the engine carries out itself and an operation a client relays to the engine — as a readable failure carrying the message of WP1-R2, never as a silent wait or an unexplained crash.
- WP1-AC1: On a runtime reported as older than 3.51.3 the operation ends unsuccessfully, no database is created, opened or modified, and the background service is not started. Check: repository test gate.
- WP1-AC2: The refusal names the version found, the minimum 3.51.3 and the next action the owner can take. Check: repository test gate.
- WP1-AC3: The comparison boundaries hold: 3.51.2 is refused, 3.51.3 is accepted, and 3.51.10 and 3.100.0 are accepted rather than treated as older than 3.51.3. Check: repository test gate.
- WP1-AC4: An operation a client relays to the engine on an older library surfaces the refusal message to the caller instead of hanging or failing with an unrelated error. Check: repository test gate.

### 2. Storage-library check in the installation health report without touching a database
- WP2-R1: The installation health report shows a storage-library check: passed, together with the version in use, when the library meets the minimum; failed, with the version found, the minimum 3.51.3 and the next action, when it is older; a failed check counts as an issue and ends the report unsuccessfully.
- WP2-R2: While the database library is older than the minimum, the installation health report creates, opens and modifies no database, still runs to completion and reports the remaining checks it can perform, and ends unsuccessfully naming the failed check; the engine's own identity report stays available on such a machine because it reads no database and writes nothing.
- WP2-AC1: On a compliant library the installation health report shows the storage-library check as passed together with the version in use and ends successfully when nothing else is wrong. Check: repository test gate.
- WP2-AC2: On a runtime reported as older than 3.51.3 the report shows the storage-library check as failed with the version found, the minimum 3.51.3 and the next action, ends unsuccessfully, and creates, opens or modifies no database. Check: repository test gate.
- WP2-AC3: With the storage-library check failing the report still runs to completion and shows the remaining checks it can perform, instead of aborting. Check: repository test gate.

### 3. Stated minimum in the installation requirements and machine-independent proof with the start path kept intact
- WP3-R1: The installation requirements text of the product states the minimum supported database library version 3.51.3 as a stable requirement, that the engine checks it at start and the installation health report shows it, and what the owner does on a machine below the minimum; correctness of that text is established by review of its wording, and no automated check reads it.
- WP3-R2: The comparison boundaries — refusal below the minimum and acceptance at or above it — are proven by checks that do not depend on which library the machine running them has, and a substituted reported version is never offered as end-to-end evidence for the refusal; every existing guarantee of the engine keeps passing on a compliant environment with nothing removed, skipped or weakened, and the real background service still starts and completes its own lifecycle on a compliant library.
- WP3-AC1: The installation requirements state the minimum supported version 3.51.3, what happens at start and in the installation health report below it, and what the owner does then; no automated check reads that document. Check: review of the text.
- WP3-AC2: Both the refused and the accepted comparison case are exercised in the same run regardless of the library installed on the machine running the checks, and every existing engine guarantee stays green on a compliant environment with no check removed, skipped or weakened. Check: repository test gate.
- WP3-AC3: The real background service still starts and completes its own lifecycle on a compliant library. Check: the declared end-to-end scenario for the service lifecycle.
- WP3-AC4: This task's evidence offers no substituted reported version as end-to-end proof for the refusal; the refused and accepted comparison cases are proven by the machine-independent checks, and the declared end-to-end run of the background service proves the start path is intact on a compliant library. Check: review of the task's evidence.

## End-to-end Scope

—

## Scope Boundaries

- A start-time refusal of the engine when the database library it runs on is older than 3.51.3, taking effect before any database is created, opened or modified and before the background service starts.
- The wording of that refusal: the version found, the required minimum 3.51.3 and the next action the owner can take.
- Comparing versions by numeric release components, so 3.51.2 is refused while 3.51.3, 3.51.10 and 3.100.0 are accepted.
- The same refusal reaching a caller that relays its operation to the engine, as a readable failure rather than a silent wait or an unexplained crash.
- A storage-library check in the installation health report that passes with the version in use on a compliant library and fails on an older one, counting as an issue and ending the report unsuccessfully.
- The installation health report creating, opening and modifying no database while the library is older, and still reporting the other checks it can perform.
- The engine's own identity report staying available on an older library, because it reads no database and writes nothing.
- The minimum supported database library version 3.51.3 stated in the installation requirements, judged by review of the text.
- Checks that prove the refusal and the acceptance at comparison level independently of the library installed on the machine running them.
- The existing declared end-to-end run of the background service, which still starts and completes its lifecycle on a compliant library after the start path changes.
- Building and installing the database library from sources at a pinned fresh version in the project's own images, with build-time version verification — that is a separate task of the same release and lands before this one.
- One connection per project worker thread, short transactions, busy timeout, migrations before threads start, keeping the service lock with the supervisor and a single checkpointer.
- Per-project worker threads, the supervisor, project routing and the parallel end-to-end scenarios.
- Exercising the refusal against a genuinely older database library end to end — that is later work of the release; this task's declared end-to-end scope covers only the existing background-service lifecycle on a compliant library, and a substituted reported version is never presented as end-to-end evidence.
- Checking anything about the storage library beyond its version — journal settings, feature availability, page size or other behaviour.
- Extending the installer to install or upgrade the database library.
- Stating the storage-library minimum anywhere other than the installation requirements.
- Adding any automated test, guard or assertion that reads a documentation file.
- Rewriting Forgel Code, the SDK, the Telegram bot or the web interface.
- Any change to the documented daemon API semantics — operations, results, error envelopes, protocol versions, live event stream, questions and answers, interruption.

## Risks

- If the project's check environment does not yet carry a compliant library, the start refusal makes every unit run and every end-to-end run of the project fail on that environment.
- Comparing versions as text instead of by numeric components would refuse 3.51.10 or accept 3.51.2 while looking correct on the common case.
- The check must cover every path that would open a database — starting the background service, database-backed operations and the path a client relays through the engine; a missed path still opens a database on an unsafe library.
- The installation health report opens a database today; if the check does not take effect before that open, the report itself touches a database that could be corrupted.
- The runtime may use an older library than the one installed on the machine, so a check that inspects the machine rather than the library the engine actually uses would pass while the engine is unsafe.
- Checks that substitute only one entry point can give false assurance while another entry point still starts on an old library.
- The project's check environment carries a compliant library, so the refusal on an older library can never appear in this task's declared end-to-end run; this task therefore proves the boundaries at comparison level and runs the existing service-lifecycle scenario, and must not present a substituted reported version as end-to-end evidence.
- Changes to the start path or the installation health report can regress existing behaviour; existing guarantees must be kept rather than weakened, and the declared service-lifecycle scenario is the check that catches a broken start path on a compliant library.

## Open Questions

- None.

## Assumptions

- "Engine start" means any engine process that would perform work backed by its databases — starting the background service or carrying out an operation; the identity report and the installation health report stay runnable so a non-compliant machine can be diagnosed.
- The service-lifecycle scenario of the declared daemon end-to-end set is the one whose start path this change alters, because it starts the real background service and stops it again; it is therefore the scenario this task runs on a compliant library.
- The refusal on a genuinely older database library is exercised outside this task: this task's declared end-to-end scope contains only the existing service-lifecycle scenario, and the comparison-level checks never present a substituted reported version as end-to-end evidence.
- The minimum is stated in the installation requirements text, which already carries the other installation prerequisites; no other document is required to repeat it.
- Earlier-series releases carrying a backported fix stay refused, following the recorded minimum 3.51.3; accepting them later would be a new product decision.
- The installation health report already shows a failed check as an issue and ends unsuccessfully, so the storage-library check follows that same reporting shape.
- The project's images already ship a compliant library by the time this task is verified, because that change is ordered earlier in the same release.

## Related Documents

- docs/install.md
- docs/daemon-api.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0 — initial specification: refusal at engine start and a storage-library check in the installation health report for the minimum database library version 3.51.3, the stated installation requirement, and checks independent of the host library.
- 1.1 — split the requirements and acceptance into three cohesive work packages with integer indices, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2 — gave every work package a title alongside its integer id.
- 1.3 — removed the claim that the refusal cannot be exercised end to end and recorded that the refusal is proven against a genuinely older database library present in the declared end-to-end stack, never through a substituted reported version.
- 1.4 — restored the explicit work-package grouping with integer indices and one acceptance criterion added for the end-to-end ownership of the refusal, and removed the remaining implementation wording from assumptions, constraints, goals, risks and user stories.
- 1.5 — narrowed this task's declared end-to-end scope to the existing declared daemon end-to-end command with the existing service-lifecycle scenario, which is the start path this change actually touches on a compliant library; removed the refusal scenario from the declaration, the assumptions and the ownership statements, and reworded scope, non-goals, outcome, requirement WP3-R2, acceptance WP3-AC4, constraints, goals, user stories, external dependencies and risks so the refusal's real older-library end-to-end exercise and its single name belong elsewhere in the release only while every other requirement, assumption, risk and acceptance criterion stays unchanged.
- 1.6 — emitted the work packages as their own field with JSON integer indices so each package carries at most four acceptance criteria and every requirement and acceptance index appears exactly once, and removed the remaining tooling and environment wording from constraints, risks, assumptions and goals.
- 1.7 — gave every work package its title field.
