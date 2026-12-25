# Agent Run: Prove parallel projects, preserved invariants and the SQLite version check in a declared end-to-end run

- Task: `20261225151842_prove-parallel-projects-preserved-invari`
- Status: `done`
- Repository: `main`
- Steps: 189
- Finished: 2026-12-25T20:53:35+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The pinned older SQLite release is 3.46.1 from the published 2024 source archive, below the required minimum 3.51.3; the declared stack keeps it at /opt/forgel-e2e/sqlite-old/lib without installing it as the runtime library.
- The engine start exercised by the refusal scenario is the daemon gate's own direct life-cycle start (`forgel daemon --ensure`).
- The new scenarios extend the existing daemon API end-to-end gate under the names parallel_projects, parallel_invariants and sqlite_version_refusal.
- The built end-to-end stack image supplies the older SQLite library in the release environment; this sandbox does not build that image, so the present-library path is covered by unit tests of the fact and helper logic while the missing-capability path was run locally.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 189
- Estimated input tokens (all calls): 54135691
- Provider input/output tokens: 72434944 / 238097
- Provider cache hit/miss tokens: 72026496 / 408448
- Estimated prompt at the end: 441022 tokens
- State: not needed

## Specification (`docs/program/specs/20261225151842_prove-parallel-projects-preserved-invari.md`)

# Task Spec: Prove parallel projects, preserved invariants and the SQLite version check in a declared end-to-end run

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove parallel projects, preserved invariants and the SQLite version check in a declared end-to-end run |
| Project | — |
| Task | `20261225151842_prove-parallel-projects-preserved-invari` |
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

The release moves the daemon from one sequential project loop to one synchronous worker per project inside a single supervising daemon, with per-thread storage discipline and a minimum database-library version gate against the WAL-reset corruption bug. Unit coverage of the coordination, storage rules and version check cannot show that two projects actually run at the same time in the real product while the old per-project guarantees survive, nor that an unsafe database library is refused on the real start and diagnostic path by the shipped product itself. That proof must exist as a declared real end-to-end run, deterministic, isolated, judged on really loaded libraries and failing with the name of the broken property, otherwise the release would ship a behaviour that was never observed as a whole.

**Outcome:** The project's declared end-to-end set contains new named scenarios that start the real daemon with its real storage and services, run two projects at the same time, hold a long command in one project and show the other project continuing, show that the previous per-project guarantees still hold while projects run in parallel, and show that the engine's start and the installation diagnostic refuse a real SQLite library older than 3.51.3 — a genuine older library present in the declared end-to-end stack and actually loaded by the unmodified engine process — with a clear message and instructions, while accepting a compliant one. No version value is injected into the check and no library is replaced by a stand-in. The new scenarios are part of the declared end-to-end set, start from fully reset state, report their progress, are order-independent, and fail naming the violated property; the gate documentation describes them.

## Product Intent

One daemon works on several independent projects at the same time without losing the ordered, interruptible, fully attributed behaviour each project already had, and it refuses to run on a database library that can corrupt WAL databases. The owner relies on the declared end-to-end set as the evidence that this is true of the shipped product, not of stand-ins.

## User Experience

The owner starts one daemon and works on two projects at once: a long test run in one project no longer freezes the other, questions, messages and interruptions still reach the project they are addressed to, and each project keeps its strict internal order. If the machine's database library is older than the supported minimum, starting the engine and the installation diagnostic both fail immediately with a message naming the version found, the required minimum and how to obtain a compliant library, and nothing is started or written. The project's declared end-to-end run exercises all of this from a clean start on genuinely present libraries — including a real older SQLite library built for the end-to-end stack, not a reported version — and when any property does not hold the run is red and names the broken property instead of passing or skipping.

## Roadmap

—

## Goals

- Prove in one declared real end-to-end run that two projects work at the same time in one daemon and that a long command in one project does not block the other.
- Prove in the same declared run that the previous per-project guarantees stay in force while projects run in parallel: strict ordering and one operation at a time inside a project with no fixed order between projects, one event stream with per-project attribution, global operations answered separately, owner questions and answers, request interruption, step-level interruption by an owner message, structured errors and protocol-version refusal.
- Prove that the engine start and the installation diagnostic refuse a genuinely older, really loaded SQLite library with a clear message and instructions, refuse cleanly, and accept a compliant library, with no version value injected into the check and no library substituted.
- Make the new proof part of the declared end-to-end set, deterministic, order-independent, isolated in its state, reporting progress and failing with the name of the violated property.
- Keep the gate documentation and the previously declared scenarios and checks intact.

## Non-Goals

- Implementing the per-project worker coordination, the supervisor routing, the per-thread storage discipline or the database-library version check themselves — those are delivered alongside this task in the same release.
- Rewriting the engine to an asynchronous model or starting a separate daemon per project.
- Changing the documented ordering and concurrency semantics of the daemon interface or the installation requirements documentation — those belong to other parts of the same release.
- Any change outside the engine repository: the client, the SDK, the Telegram bot and the web interface are separate future releases.
- Removing, skipping or weakening any existing declared scenario, check or test.
- Adding any automated check that reads documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | One daemon with one synchronous worker per project; inside a project everything stays as before (strict order, one task or operation at a time, step-level interruption, owner questions, request interruption); different projects run in parallel; no asynchronous model and no separate daemon per project; the number of simultaneously active projects is configurable with a sensible default. | Owner message recorded as roadmap entry 'Parallel work on several projects inside one daemon', items 1–3 |
| — | Daemon as supervisor: one interface and one event stream for all projects, routing of client operations, owner messages and interruptions to the addressed project, global operations served separately; the documented semantics state that operations of one project are serialized, operations of different projects may run simultaneously, and the relative order between projects is undefined, with the existing event, version, error, interruption and preemption guarantees preserved. | Owner message recorded as roadmap entry 'Parallel work on several projects inside one daemon', items 2 and 4 |
| — | Database library requirement: minimum version 3.51.3 checked at engine start and in the doctor with a clear error and instructions and documented in the installation requirements; container images build and pin a compliant library with a build-time version verification; connections are never shared between threads, transactions are short, a busy timeout applies, schema migrations run before workers start, the daemon lock stays with the supervisor, and concurrent write and checkpoint from different connections is minimised. | Owner message recorded as roadmap entry 'Parallel work on several projects inside one daemon', item 5 |
| — | Prove with unit and end-to-end tests that two projects work in parallel (a long command in one does not block the other), that all previous invariants hold, that the version check works, and that the behaviour is documented. | Owner message recorded as roadmap entry 'Parallel work on several projects inside one daemon', item 6 |
| — | End-to-end rules are binding on plans, specifications, acceptance criteria, implementation, QA, review and release audit: every scenario has a deterministic verifiable outcome (otherwise the criterion changes or the scenario is removed with justification), and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal; user behaviour is never replaced by a stub, fake, recorded transcript or bypass, and a product component, storage or database is never treated as external or replaced by a stand-in. | D-122 / D-142 and the binding End-to-End Verification Rules |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123 / D-143 (earlier owner messages on the rule prohibiting documentation tests) |
| — | User messages and all command-line operations are processed inside the daemon; a user message preempts background work after one completed step for any agent and the chat agent routes the request — this routing and preemption behaviour is preserved per project. | D-120 / D-140 (owner message on moving user-message handling and command processing into the daemon) |
| — | Any test at any stage runs only through the single internal test-progress path that emits structured real-time progress events suitable for the watchdog. | D-129 / D-144 (owner message, replan request item 1) |
| — | The engine may be changed where that is required to achieve the goal. | D-121 / D-141 (owner message allowing engine changes) |

## Functional Requirements

- **FR-1**: With one daemon serving two independent projects, a long-running command in one project does not block the other project: while that command is still running, the other project's operations are accepted and completed by the same daemon and its progress and results are observable.
- **FR-2**: Two projects are active at the same time under the daemon's shipped default settings, with no configuration change required to run two projects concurrently.
- **FR-3**: Inside one project operations remain serialised and strictly ordered, one operation or task at a time; the relative order between operations of different projects is not fixed and is never asserted.
- **FR-4**: One event stream serves all projects and every event carries the project it belongs to; global operations — project list, status, project selection and sessions — are answered while project work runs and are not queued behind a long-running project operation.
- **FR-5**: Client operations, owner messages and interruptions addressed to a project take effect in that project and leave the other project's work unchanged.
- **FR-6**: Under concurrent project work the existing guarantees stay in force: a structured error for an invalid request, the clear incompatibility statement for an unsupported protocol version, and events delivered in order.
- **FR-7**: Owner questions of every supported form — a single-select question, a multi-select question answered with several choices and free text, and several questions as one ordered list — reach the addressed project, the recorded answer is applied, and the agent continues with it while the other project keeps working.
- **FR-8**: An in-flight request can be interrupted, and an owner message preempts background work after one completed step; both take effect in the addressed project only, the part already delivered is recorded, and the other project's current work continues to its own outcome.
- **FR-9**: Every previously declared daemon behaviour stays proven: no existing scenario, check or test is removed, skipped or weakened, and the previously declared scenarios keep their outcomes.
- **FR-10**: When the SQLite library actually loaded by the engine process is genuinely older than version 3.51.3, the engine refuses to start and fails with a clear message naming the version it read from that loaded library, the required minimum version and how to obtain a compliant library, and no project work starts; the version the engine compares is the one its running process reads from the library it really loaded, never a value supplied to, reported to or injected into the check.
- **FR-11**: The installation diagnostic performs the same check on the same real path: run in the runtime whose actually loaded SQLite library is the genuinely older one, it reports failure with the same clear message and instruction naming the version it read; run on the compliant library, it reports success for a version at or above 3.51.3.
- **FR-12**: With a compliant database library the engine starts and serves projects normally.
- **FR-13**: A refusal is clean: no daemon is left running, no project data is created or changed by the refused start, and a later start with a compliant library succeeds. The declared end-to-end stack carries, alongside the compliant library, a real SQLite library whose actual version is below 3.51.3, built from real SQLite source at a pinned older version and present in the stack before the scenario runs; the refusing case launches the unmodified engine start and the unmodified installation diagnostic in the runtime that actually loads that older library, and when no such library is present the scenario is red naming the missing capability instead of skipping, passing, substituting the library or supplying a version value.
- **FR-14**: The new end-to-end behaviours are declared as named scenarios in the project's end-to-end contract, so the pipeline runs them as the affected scenarios of this task and the release audit runs them in the full set; what the contract declares matches the scenarios the gate actually offers.
- **FR-15**: Each new scenario starts from a fully clean state, resets its state between its cases so that scenario order cannot change an outcome, reports its progress through the project's test-progress path, and fails naming the violated property, never passing or skipping when a property does not hold.
- **FR-16**: The gate documentation describes the new scenarios and what each proves, and is judged by reading the text.

## User Stories

- As the owner, I want a long test run in one project not to freeze my other projects, so that I can run all my work through one daemon.
- As the owner, I want the engine to refuse an unsafe database library with a clear message and instructions, so that my project data cannot be corrupted by the WAL-reset bug.
- As a maintainer, I want the parallel behaviour, the preserved guarantees and the version refusal proven by a declared end-to-end run on real libraries that names the broken property when it fails, so that a regression is caught before a release.

## Acceptance Criteria

- **AC-1**: The declared run drives the real daemon with its real storage and two projects, holds a long-running command in one project until the scenario releases it, and shows the other project accepting, completing and reporting its work while the command is still held; the run is red and names the blocked project when that is not observed. [judged by the affected declared end-to-end scenarios]
- **AC-2**: In the same run, operations of one project execute one at a time in the order they were accepted while operations of the two different projects overlap in time, and no order between projects is asserted. [judged by the affected declared end-to-end scenarios]
- **AC-3**: Events of both projects appear on the one event stream, each attributed to its own project, and project list, status, project selection and sessions are answered while the held command is still running. [judged by the affected declared end-to-end scenarios]
- **AC-4**: The scenario's outcome does not depend on machine speed or elapsed time: the held command ends only when the scenario releases it, and the scenario gives the same outcome alone, together with the other new scenarios, and in another order. [judged by the affected declared end-to-end scenarios]
- **AC-5**: With two projects active at once, the run shows an owner question of each supported form answered in its project with the agent continuing from the recorded answer, while the other project's work proceeds undisturbed. [judged by the affected declared end-to-end scenarios]
- **AC-6**: With two projects active at once, the run shows an in-flight request interrupted and an owner message preempting background work after one completed step, both in the addressed project only, the part already delivered recorded, and the other project's work continuing to its own outcome. [judged by the affected declared end-to-end scenarios]
- **AC-7**: With two projects active at once, an invalid request returns the structured error, an unsupported protocol version receives the clear incompatibility statement, events arrive in order, and the daemon keeps serving both projects afterwards. [judged by the affected declared end-to-end scenarios]
- **AC-8**: No existing declared scenario, check or test is deleted, skipped or weakened, and the previously declared scenarios keep passing unchanged. [judged by review]
- **AC-9**: In the declared run, the unmodified engine start and the unmodified installation diagnostic run in the runtime that actually loads the real SQLite library older than 3.51.3 present in the end-to-end stack, and both fail with a clear message naming the version that running process read from the library it loaded, the required minimum version and how to obtain a compliant library, with no project work started; the run is red if the version is not the one actually loaded, if any version value was supplied to the check, or if the engine or the library was replaced by a stand-in. [judged by the affected declared end-to-end scenarios]
- **AC-10**: In the same declared run, with the compliant database library the engine starts and the installation diagnostic reports the check as passed with the version it actually loaded. [judged by the affected declared end-to-end scenarios]
- **AC-11**: After a refusal no daemon is left running and no project data was created or modified, and a subsequent start with a compliant library succeeds. [judged by the affected declared end-to-end scenarios]
- **AC-12**: The project's end-to-end contract declares the new named scenarios and what it declares for the daemon gate matches exactly the scenarios the gate offers; the repository checks pass with that declaration. [judged by the repository checks]
- **AC-13**: Each new scenario is red and names the broken property when any asserted property fails (blocking of another project, ordering inside a project, event attribution, a question, an interruption, the version refusal, a wrong or supplied version value, a substituted library, the absence of the genuinely older library in the stack, state isolation), never reports a pass or a skip for a missing property, and reports progress while it runs. [judged by review]
- **AC-14**: The gate documentation describes the new scenarios and the properties each proves, and no automated check of documentation text is added. [judged by review]

## Work Packages

### 1. Two projects worked in parallel by one daemon
- With one daemon serving two independent projects, a long-running command in one project does not block the other project: while that command is still running, the other project's operations are accepted and completed by the same daemon and its progress and results are observable.
- Two projects are active at the same time under the daemon's shipped default settings, with no configuration change required to run two projects concurrently.
- Inside one project operations remain serialised and strictly ordered, one operation or task at a time; the relative order between operations of different projects is not fixed and is never asserted.
- One event stream serves all projects and every event carries the project it belongs to; global operations — project list, status, project selection and sessions — are answered while project work runs and are not queued behind a long-running project operation.
- Client operations, owner messages and interruptions addressed to a project take effect in that project and leave the other project's work unchanged.
- The declared run drives the real daemon with its real storage and two projects, holds a long-running command in one project until the scenario releases it, and shows the other project accepting, completing and reporting its work while the command is still held; the run is red and names the blocked project when that is not observed. [judged by the affected declared end-to-end scenarios]
- In the same run, operations of one project execute one at a time in the order they were accepted while operations of the two different projects overlap in time, and no order between projects is asserted. [judged by the affected declared end-to-end scenarios]
- Events of both projects appear on the one event stream, each attributed to its own project, and project list, status, project selection and sessions are answered while the held command is still running. [judged by the affected declared end-to-end scenarios]
- The scenario's outcome does not depend on machine speed or elapsed time: the held command ends only when the scenario releases it, and the scenario gives the same outcome alone, together with the other new scenarios, and in another order. [judged by the affected declared end-to-end scenarios]

### 2. Previous per-project guarantees preserved under concurrent project work
- Under concurrent project work the existing guarantees stay in force: a structured error for an invalid request, the clear incompatibility statement for an unsupported protocol version, and events delivered in order.
- Owner questions of every supported form — a single-select question, a multi-select question answered with several choices and free text, and several questions as one ordered list — reach the addressed project, the recorded answer is applied, and the agent continues with it while the other project keeps working.
- An in-flight request can be interrupted, and an owner message preempts background work after one completed step; both take effect in the addressed project only, the part already delivered is recorded, and the other project's current work continues to its own outcome.
- Every previously declared daemon behaviour stays proven: no existing scenario, check or test is removed, skipped or weakened, and the previously declared scenarios keep their outcomes.
- With two projects active at once, the run shows an owner question of each supported form answered in its project with the agent continuing from the recorded answer, while the other project's work proceeds undisturbed. [judged by the affected declared end-to-end scenarios]
- With two projects active at once, the run shows an in-flight request interrupted and an owner message preempting background work after one completed step, both in the addressed project only, the part already delivered recorded, and the other project's work continuing to its own outcome. [judged by the affected declared end-to-end scenarios]
- With two projects active at once, an invalid request returns the structured error, an unsupported protocol version receives the clear incompatibility statement, events arrive in order, and the daemon keeps serving both projects afterwards. [judged by the affected declared end-to-end scenarios]
- No existing declared scenario, check or test is deleted, skipped or weakened, and the previously declared scenarios keep passing unchanged. [judged by review]

### 3. Refusal of an unsupported database library version on the real path
- When the SQLite library actually loaded by the engine process is genuinely older than version 3.51.3, the engine refuses to start and fails with a clear message naming the version it read from that loaded library, the required minimum version and how to obtain a compliant library, and no project work starts; the version the engine compares is the one its running process reads from the library it really loaded, never a value supplied to, reported to or injected into the check.
- The installation diagnostic performs the same check on the same real path: run in the runtime whose actually loaded SQLite library is the genuinely older one, it reports failure with the same clear message and instruction naming the version it read; run on the compliant library, it reports success for a version at or above 3.51.3.
- With a compliant database library the engine starts and serves projects normally.
- A refusal is clean: no daemon is left running, no project data is created or changed by the refused start, and a later start with a compliant library succeeds. The declared end-to-end stack carries, alongside the compliant library, a real SQLite library whose actual version is below 3.51.3, built from real SQLite source at a pinned older version and present in the stack before the scenario runs; the refusing case launches the unmodified engine start and the unmodified installation diagnostic in the runtime that actually loads that older library, and when no such library is present the scenario is red naming the missing capability instead of skipping, passing, substituting the library or supplying a version value.
- In the declared run, the unmodified engine start and the unmodified installation diagnostic run in the runtime that actually loads the real SQLite library older than 3.51.3 present in the end-to-end stack, and both fail with a clear message naming the version that running process read from the library it loaded, the required minimum version and how to obtain a compliant library, with no project work started; the run is red if the version is not the one actually loaded, if any version value was supplied to the check, or if the engine or the library was replaced by a stand-in. [judged by the affected declared end-to-end scenarios]
- In the same declared run, with the compliant database library the engine starts and the installation diagnostic reports the check as passed with the version it actually loaded. [judged by the affected declared end-to-end scenarios]
- After a refusal no daemon is left running and no project data was created or modified, and a subsequent start with a compliant library succeeds. [judged by the affected declared end-to-end scenarios]

### 4. Declared, deterministic and documented end-to-end proof
- The new end-to-end behaviours are declared as named scenarios in the project's end-to-end contract, so the pipeline runs them as the affected scenarios of this task and the release audit runs them in the full set; what the contract declares matches the scenarios the gate actually offers.
- Each new scenario starts from a fully clean state, resets its state between its cases so that scenario order cannot change an outcome, reports its progress through the project's test-progress path, and fails naming the violated property, never passing or skipping when a property does not hold.
- The gate documentation describes the new scenarios and what each proves, and is judged by reading the text.
- The project's end-to-end contract declares the new named scenarios and what it declares for the daemon gate matches exactly the scenarios the gate offers; the repository checks pass with that declaration. [judged by the repository checks]
- Each new scenario is red and names the broken property when any asserted property fails (blocking of another project, ordering inside a project, event attribution, a question, an interruption, the version refusal, a wrong or supplied version value, a substituted library, the absence of the genuinely older library in the stack, state isolation), never reports a pass or a skip for a missing property, and reports progress while it runs. [judged by review]
- The gate documentation describes the new scenarios and the properties each proves, and no automated check of documentation text is added. [judged by review]

## End-to-end Scope

—

## Scope Boundaries

- Adding new declared end-to-end scenarios to the existing daemon end-to-end gate in the engine repository: parallel work on two projects in one daemon, the preserved per-project guarantees under concurrent project work, and the refusal of a genuinely older, really loaded SQLite library by the real engine start and the real installation diagnostic.
- Making the declared end-to-end stack provide, alongside the compliant database library the release requires, a real SQLite library older than the supported minimum that the refusing case actually loads, so that the refusal is exercised on the real path without an injected version value.
- Declaring the new named scenarios in the project's end-to-end contract so this task's own verification runs them and the release audit runs them in the full declared set.
- Updating the gate documentation that describes the gate and the behaviour each new scenario proves.
- Implementing the per-project worker coordination, the supervisor routing, the per-thread storage discipline or the database-library version check themselves — those are delivered alongside this task in the same release.
- Rewriting the engine to an asynchronous model or starting a separate daemon per project.
- Changing the documented ordering and concurrency semantics of the daemon interface or the installation requirements documentation — those belong to other parts of the same release.
- Any change outside the engine repository: the client, the SDK, the Telegram bot and the web interface are separate future releases.
- Removing, skipping or weakening any existing declared scenario, check or test.
- Adding any automated check that reads documentation text.

## Risks

- The proof depends on behaviour delivered alongside this task in the same release; if that behaviour is incomplete when this task runs, the declared scenarios will be red and the finding must be routed to the owning work rather than weakened or worked around here.
- The refusing case needs a real SQLite library older than 3.51.3 genuinely present in the declared end-to-end stack; if that library is not built into the stack, the scenario must be red naming the missing capability, and producing it belongs to the end-to-end stack build rather than to a per-scenario download, build or substitution.
- There is a real temptation to make the refusing case pass by supplying or patching a version value or by swapping the library with a fake; that is exactly what the binding end-to-end rules forbid and must be rejected in review, even when the scenario would otherwise be green.
- Proving that a project is not blocked is easy to make unstable; a scenario relying on relative timing or a fixed wait will change outcome on a loaded machine and must instead hold the long command until the scenario releases it.
- Adding scenarios to the gate changes the declared scenario set; any check that compares the declared set with the scenarios the gate offers will fail unless both are updated together.
- Holding a command in one project while running another lengthens the declared gate; if the reset cost per scenario grows out of proportion to the goal, the approach must change rather than the cost be accepted.
- Shipping a second, genuinely older SQLite library inside the end-to-end stack enlarges that stack and must not leak into the product runtime: the engine's own runtime keeps the compliant library, and only the refusing case's runtime loads the older one.
- If the shipped defaults allowed fewer than two active projects, the scenario would either need configuration, weakening 'works as shipped', or could not prove parallelism at all.
- The WAL-reset bug is rare, so a green parallel run does not by itself prove the absence of corruption beyond the version gate; the version refusal, the per-thread storage discipline and the single checkpointer are the protections, and this task proves the visible gate rather than the absence of the race.
- Because the scenarios assert many properties in one run, a failure must name the violated property; otherwise a red run gives no actionable diagnosis and rework loops.
- The earlier engine-side task assumed the refusal cannot be exercised end to end; this specification supersedes that assumption, and the two must not be left stating opposite things about how the refusal is proven.

## Open Questions

- None.

## Assumptions

- The minimum supported SQLite version is 3.51.3 as the owner required; the compliant library in the end-to-end stack is the pinned fresh build the release installs, and the refusing case proves the gate boundary at 3.51.3 with a real library below it and a real library at or above it.
- The declared end-to-end stack is the environment image the project builds for its own gates; that build produces, next to the compliant SQLite library, a real SQLite library of a pinned older version (below 3.51.3) that is present in the stack before any scenario runs, so the refusing case needs no network, no download and no build at scenario time and loads the real older library in the unmodified engine process and in the unmodified diagnostic.
- Producing that older library alongside the compliant one is part of this task's end-to-end proof, so that the refusal is exercised on the real path; the earlier engine-side task's assumption that the refusal cannot be exercised end to end is superseded by this specification and the refusal is proven here on the real start and diagnostic path.
- The daemon's shipped defaults allow at least two projects to be active simultaneously, so the scenario proves parallel work under shipped defaults without tuning a limit; configuring a higher limit belongs to the supervisor part of the release.
- The new scenarios extend the existing declared daemon end-to-end gate, which already starts the real daemon through its own life-cycle operations, speaks the documented interface contract and answers the external model service deterministically; the scenario names recorded in the end-to-end declaration are the names chosen for the new scenarios.
- The per-project worker coordination, the supervisor routing, the per-thread storage discipline and the version check are delivered alongside this task in the same release; this task owns the declared end-to-end proof, the declaration of the new scenarios and the genuinely older library the refusing case loads, and does not re-implement the behaviour under test.
- The owner's separate requirement to remove character truncation of command output does not change this task: the scenarios assert outcomes and name properties, and long command output does not decide their result.

## Related Documents

- environment.yaml
- tests/e2e/README.md
- docs/daemon-api.md
- docs/install.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0.0 — initial specification of the declared end-to-end proof task for parallel projects, preserved guarantees and the minimum database-library version refusal.
- 1.1.0 — grouped requirements and acceptance into four cohesive work packages and restated requirements, acceptance, constraints, goals, user stories, risks and assumptions as observable behaviour only.
- 1.2.0 — gave every work package an explicit title.
- 1.3.0 — removed the substituted reported version from the refusing case: the refusal is now proven by running the unmodified engine start and the unmodified installation diagnostic in the runtime that actually loads a real SQLite library older than 3.51.3, genuinely present in the declared end-to-end stack; updated External dependencies, requirements, acceptance, constraints, assumptions and risks accordingly, and recorded that the earlier engine-side assumption about the refusal cannot be exercised end to end is superseded. Parallel-projects and preserved-invariant parts unchanged.


## Summary

Declared and implemented the end-to-end proof for parallel projects, preserved per-project guarantees and the SQLite minimum-version refusal, plus the genuinely older SQLite library the refusal case loads.

- Added three named scenarios to the daemon API end-to-end gate (`parallel_projects`, `parallel_invariants`, `sqlite_version_refusal`) and declared them in `environment.yaml` under the daemon gate so the declaration matches the scenarios the gate offers.
- `parallel_projects` drives the real daemon with two adopted projects and real git repositories: both projects start work concurrently under shipped defaults, a real long-running command in one project is held until the scenario releases it, the other project completes work and answers operations, global operations answer while held, one event stream attributes every event and keeps order, per-project operations stay serial and ordered while projects overlap, an invalid request and unsupported protocol version get their statements, and both projects reach their outcomes.
- `parallel_invariants` runs three independently reset cases: owner questions of every supported form (single-select, multi-select with several choices and free text, and several questions as one ordered list) answered in their project with continuation while the other project works; an in-flight request interrupted with the partial delivered recorded while the other project continues; and an owner message preempting background work after one completed step with the completed step recorded and the task resumed, while the other project continues undisturbed.
- `sqlite_version_refusal` checks the declared stack carries a genuine older SQLite library, runs the unmodified engine start and installation diagnostic in the runtime that really loads it, requires clear refusal naming the actually loaded version, the minimum and instructions with clean state, and requires the compliant library to start the engine, serve projects and pass the diagnostic; a missing older library turns the scenario red naming the missing capability.
- Extended `environment/sqlite_version.py`, `environment/build_sqlite.sh` and `environment/Dockerfile` so the declared end-to-end stack compiles and keeps the pinned older SQLite release beside the compliant one without installing it as the runtime library; the engine product image is unchanged.
- Updated gate documentation in `tests/e2e/README.md` and the environment contract comment; added unit tests for declarations, fact regressions and the SQLite stack contract.

Verification: the added/changed unit tests pass; the two new parallel scenarios pass locally on the real daemon and give the same outcomes in reversed order; existing daemon API scenarios touched by shared responder changes still pass; the SQLite scenario locally reports the red missing-capability path because the built stack image is not present in this sandbox, and its present-library logic is covered by unit fact/helper tests.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `environment/Dockerfile`
- `environment/build_sqlite.sh`
- `environment/sqlite_version.py`
- `tests/e2e/README.md`
- `tests/e2e/run_daemon_api_e2e.py`
- `tests/test_daemon_api_e2e.py`
- `tests/test_image_sqlite.py`

## Commands

- `["wc", "-l", "tests/e2e/run_daemon_api_e2e.py", "tests/test_daemon_api_e2e.py", "tests/e2e/scenario_progress.py", "tests/e2e/gate_report.py", "src/forgel/daemon_api.py", "src/forgel/daemon.py", "src/forgel/daemon_http.py", "tests/test_parallel_projects.py", "tests/test_supervisor_routing.py", "tests/test_sqlite_requirement.py"]` → exit 2
- `["python3", "--version"]` → exit 0
- `["python3", "-c", "import sqlite3; print(sqlite3.sqlite_version)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_image_sqlite"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_daemon_api_e2e.py"]` → exit 2
- `["python3", "-c", "import py_compile; py_compile.compile('tests/e2e/run_daemon_api_e2e.py', doraise=True); print('ok')"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest", "tests.test_daemon_api_e2e.ScenarioSelectionTest", "tests.test_daemon_api_e2e.ProgressCoverageTest"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=parallel_projects", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=parallel_projects", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=parallel_invariants", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["python3", "-c", "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); o,r=m._parallel_questions_case(); print('RESET',r); print(json.dumps(o, indent=2, default=str))"]` → exit 0
- `["python3", "-c", "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); orig=m._bounded_call\ndef logged(client, operation, params=None, timeout=20.0, **kw):\n    r=orig(client, operation, params, timeout, **kw)\n    if operation in ('plan','questions','answer'):\n        print('CALL', operation, params, '->', None if r is None else {'ok': r.ok, 'code': r.code, 'error': r.error, 'payload': r.payload})\n    return r\nm._bounded_call=logged\no,r=m._parallel_questions_case(); print(json.dumps(o, indent=2, default=str))"]` → exit 0
- `["python3", "-c", "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); o,r=m._parallel_questions_case(); print('RESET',r); print(json.dumps(o, indent=2, default=str)); print(m.parallel_questions_facts(o))"]` → exit 0
- `["python3", "-c", "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); orig=m.ScenarioState.start_bridge\ndef start(self, answer):\n    def logged(role, system, prompt, messages):\n        a=answer(role,system,prompt,messages)\n        if a is None: print('UNHANDLED', role, repr(system[:80]))\n        return a\n    return orig(self, logged)\nm.ScenarioState.start_bridge=start\no,r=m._parallel_questions_case(); print('provider_clean', o.get('provider_clean'))"]` → exit 0
- `["python3", "-c", "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); bridges=[]; orig=m.ScenarioState.start_bridge\ndef start(self, answer):\n    b=orig(self, answer); bridges.append(b); return b\nm.ScenarioState.start_bridge=start\norig_cls=m.TaskWorkBridge\nclass TB(orig_cls):\n    def __init__(self,*a,**k):\n        super().__init__(*a,**k); bridges.append(self)\nm.TaskWorkBridge=TB\no,r=m._parallel_questions_case(); b=bridges[0]; t=bridges[1]; print('unhandled', b.unhandled); print('failures', b.failures); print('calls', t.calls); print('unexpected', t.unexpected); print('order', t.order[:20])"]` → exit 1
- `["python3", "-c", "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); bridges=[]; orig=m.ScenarioState.start_bridge\ndef start(self, answer):\n    b=orig(self, answer); bridges.append(b); return b\nm.ScenarioState.start_bridge=start\norig_cls=m.TaskWorkBridge\nclass TB(orig_cls):\n    def __init__(self,*a,**k):\n        super().__init__(*a,**k); bridges.append(self)\nm.TaskWorkBridge=TB\no,r=m._parallel_questions_case(); b=bridges[1]; t=bridges[0]; print('unhandled', b.unhandled); print('failures', b.failures); print('calls', t.calls); print('unexpected', t.unexpected); print('order', t.order[:30])"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=parallel_invariants", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=sqlite_version_refusal", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e"]` → exit 0
- `["curl", "-sI", "--max-time", "15", "https://www.sqlite.org/2024/sqlite-autoconf-3460100.tar.gz"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_image_sqlite", "tests.test_daemon_api_e2e", "tests.test_e2e_policy", "tests.test_sqlite_requirement", "tests.test_e2e.DeclaredE2ETest"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=parallel_projects,parallel_invariants", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_environment", "tests.test_test_progress.RepoProgressTest", "tests.test_converted_roles_native"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=questions_and_answers,live_delivery,interrupt_in_flight", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_image_sqlite"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_image_sqlite", "tests.test_project_test_environment.DeclaredProjectEnvironmentTest", "tests.test_test_progress.ProjectEnvironmentSwitchTest"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_image_sqlite"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
FORGEL_TEST_EVENT {"duration": 0.000697, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.082s)
FORGEL_TEST_EVENT {"duration": 0.081775, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.003s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
FORGEL_TEST_EVENT {"duration": 0.002898, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001482, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.003s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003164, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002351, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002074, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001987, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002015, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002064, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002047, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.001974, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002031, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate
FORGEL_TEST_EVENT {"duration": 0.002145, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate (0.003s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002983, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002034, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002133, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression (0.009s)
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions
FORGEL_TEST_EVENT {"duration": 0.009085, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions (0.002s)
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions
FORGEL_TEST_EVENT {"duration": 0.002094, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions (0.002s)
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions
FORGEL_TEST_EVENT {"duration": 0.00184, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions (0.002s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered
FORGEL_TEST_EVENT {"duration": 0.001826, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered (0.003s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract
FORGEL_TEST_EVENT {"duration": 0.002724, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract (0.049s)
FORGEL_TEST_EVENT {"duration": 0.048614, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.003s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.002858, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002058, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.006s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.006489, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.002s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.001909, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.002s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.001669, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.003s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.002505, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.002s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
FORGEL_TEST_EVENT {"duration": 0.001829, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.003s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.003125, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.006s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
FORGEL_TEST_EVENT {"duration": 0.006497, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.002s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.002015, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001752, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
running tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source", "type": "test_start"}
passed tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023832, "status": "passed", "test": "tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002062, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image (0.002s)
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version
FORGEL_TEST_EVENT {"duration": 0.001759, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version (0.001s)
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads
FORGEL_TEST_EVENT {"duration": 0.00147, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads (0.001s)
running tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime
FORGEL_TEST_EVENT {"duration": 0.001469, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime (0.001s)
running tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release
FORGEL_TEST_EVENT {"duration": 0.001479, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release (0.002s)
running tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive
FORGEL_TEST_EVENT {"duration": 0.001521, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive (0.001s)
running tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library
FORGEL_TEST_EVENT {"duration": 0.001448, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library (0.002s)
running tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library
FORGEL_TEST_EVENT {"duration": 0.001597, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library (0.002s)
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version
FORGEL_TEST_EVENT {"duration": 0.001545, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version (0.044s)
FORGEL_TEST_EVENT {"duration": 0.043676, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three (0.123s)
FORGEL_TEST_EVENT {"duration": 0.123426, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204396, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile (0.083s)
FORGEL_TEST_EVENT {"duration": 0.083304, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected (0.002s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected
FORGEL_TEST_EVENT {"duration": 0.001887, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected (0.001s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected
FORGEL_TEST_EVENT {"duration": 0.001384, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected (0.002s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected
FORGEL_TEST_EVENT {"duration": 0.001545, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected (0.002s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected
FORGEL_TEST_EVENT {"duration": 0.001617, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected (0.001s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted
FORGEL_TEST_EVENT {"duration": 0.001367, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted (0.001s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering
FORGEL_TEST_EVENT {"duration": 0.001365, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering (0.001s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version
FORGEL_TEST_EVENT {"duration": 0.001378, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version (0.001s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct
FORGEL_TEST_EVENT {"duration": 0.001443, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct (0.001s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum
FORGEL_TEST_EVENT {"duration": 0.001367, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum (0.001s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering
FORGEL_TEST_EVENT {"duration": 0.001368, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering (0.001s)
FORGEL_TEST_EVENT {"duration": 0.001375, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering", "type": "test_finish"}

----------------------------------------------------------------------
Ran 59 tests in 0.727s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 59, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_files: 4 file(s) — Understand the declared e2e gate and the daemon api e2e scenario
- read_file: environment/Dockerfile — Inspect the declared e2e stack image and SQLite build
- read_file: environment/build_sqlite.sh — Inspect how the compliant SQLite library is built
- read_file: environment.yaml — Read complete environment contract including declared e2e scenarios
- read_file: tests/e2e/README.md — Read gate documentation
- read_file: src/forgel/sqlite_requirement.py — Inspect database library version check implementation
- read_file: environment/sqlite_version.py — Inspect version helper used in the build and check
- read_file: environment.yaml — Read the end of environment.yaml where commands and scenarios are declared
- search_files: scenario|Scenario @ environment.yaml — Find declared scenario structure
- read_file: tests/test_e2e_policy.py — Understand e2e policy tests enforcing declared scenarios
- read_file: tests/test_e2e.py — Understand how e2e tests are invoked
- run: ['wc', '-l', 'tests/e2e/run_daemon_api_e2e.py', 'tests/test_daemon_api_e2e.py', 'tests/e2e/scenario_progress.py', 'tests/e2e/gate_report.py', 'src/forgel/daemon_api.py', 'src/forgel/daemon.py', 'src/forgel/daemon_http.py', 'tests/test_parallel_projects.py', 'tests/test_supervisor_routing.py', 'tests/test_sqlite_requirement.py'] — Check sizes of relevant files before reading
- read_file: tests/e2e/scenario_progress.py — Understand scenario progress reporting
- read_file: tests/e2e/gate_report.py — Understand gate report helper
- search_files: ^def |^SCENARIOS|^class |scenario_selection|FORGEL_E2E_SCENARIOS|def main @ tests/e2e/run_daemon_api_e2e.py — Find scenario registration and main in daemon API e2e driver
- search_files: class |def test_ @ tests/test_daemon_api_e2e.py — Find tests covering the daemon API e2e driver
- search_files: def |class |SCENARIOS @ tests/e2e/run_release_session_e2e.py — Compare scenario selection structure in another driver
- read_file: tests/test_parallel_projects.py — Understand implemented parallel project behaviour and its tests
- read_file: tests/test_sqlite_requirement.py — Understand database version check tests and messaging
- read_file: tests/test_supervisor_routing.py — Understand supervisor routing behaviour
- read_file: tests/e2e/run_daemon_api_e2e.py — Read imports and scenario selection in daemon API e2e driver
- read_file: tests/e2e/run_daemon_api_e2e.py — Read scenario runner, main and report functions
- read_file: tests/test_daemon_api_e2e.py — Read declared entry tests and scenario selection tests
- read_file: tests/test_daemon_api_e2e.py — Read the declaration test for new daemon api scenarios
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the contract client and connection helpers
- read_file: tests/e2e/run_daemon_api_e2e.py — Read lifecycle, model bridge, and scenario state helpers
- read_file: tests/e2e/run_daemon_api_e2e.py — Read connection send and contract client helpers
- read_file: tests/e2e/run_daemon_api_e2e.py — Read model bridge end, scenario state, lifecycle facts
- read_file: tests/e2e/run_daemon_api_e2e.py — Read fresh home and client operation helpers
- read_file: tests/e2e/run_daemon_api_e2e.py — Read ContractClient operations and subscribe helper
- read_file: tests/e2e/run_daemon_api_e2e.py — Read live delivery scenario as a model for parallel scenario
- read_file: tests/e2e/run_daemon_api_e2e.py — Read protocol version scenario
- search_files: ^def |^class |worker|Thread|pause|max_projects|MAX|def _loop|def run_daemon @ src/forgel/daemon.py — Understand daemon supervisor and worker model
- read_file: src/forgel/daemon_api.py — Read daemon API operations and contract
- search_files: max_parallel|max_active|parallel|concurrent @ src/forgel — Find default concurrency setting
- read_file: src/forgel/daemon_config.py — Read daemon concurrency config defaults
- read_file: src/forgel/daemon_http.py — Read daemon HTTP API server implementation
- read_file: src/forgel/daemon.py — Read project cycle execution and worker supervision
- read_file: src/forgel/daemon.py — Read daemon main loop
- search_files: def create_project @ src/forgel/projects.py — Find project creation signature
- search_files: "action"|action ==|def _task_operation|def _operation_task|task_action @ src/forgel/forwarding.py — Inspect task operation supported actions
- read_file: src/forgel/daemon.py — Read parallel worker supervision implementation
- read_file: tests/test_parallel_projects.py — Read parallel project tests to see how work is held and checked
- search_files: create_task|set_entries|task\"|"task"|action.*create|plan\" @ tests/e2e/run_daemon_api_e2e.py — Find how daemon API e2e creates tasks or drives work
- read_file: tests/e2e/run_daemon_api_e2e.py — Read daemon lifecycle scenario to see real project setup
- read_file: tests/e2e/run_daemon_api_e2e.py — Read contract errors scenario
- read_file: tests/e2e/run_daemon_api_e2e.py — Read questions scenario and responder
- read_file: tests/e2e/run_daemon_api_e2e.py — Read interrupt scenario
- search_files: sleep|long-running|long running|hold @ tests/e2e — Find existing patterns of holding a command or sleep in e2e drivers
- search_files: parallel|two projects|long-running @ tests/e2e/run_release_session_e2e.py — Check release session e2e for parallel project patterns
- search_files: preemption|step_boundary|owner_message|long|command @ tests/test_supervisor_routing.py — Look at how supervisor routing tests simulate long commands
- read_file: tests/test_supervisor_routing.py — Read supervisor routing tests for invariants
- read_file: tests/test_parallel_projects.py — Read parallel project invariant tests
- read_file: tests/test_supervisor_routing.py — Read routing invariants tests
- read_file: tests/test_parallel_projects.py — Read preserved invariant tests
- read_file: tests/e2e/run_daemon_api_e2e.py — Read engine environment helper for daemon child
- read_file: src/forgel/projects.py — Read project creation to understand fixture projects
- search_files: def eligible_pending_task|def waiting_pending|def list_tasks|def create_task @ src/forgel/tasks.py — Find task lifecycle helpers used by daemon
- search_files: class CodingAgent|def run\( @ src/forgel/coding_agent.py — Understand coding agent steps and preemption points
- search_files: FORGEL_MODEL_MODE|bridge @ src/forgel/model.py — Find model bridge client implementation
- read_file: src/forgel/coding_agent.py — Read coding agent run loop and preemption checkpoints
- search_files: def native|tool_calls|def complete|bridge @ src/forgel/model.py — Inspect model bridge and tool calls
- read_file: src/forgel/model.py — Read file bridge client and tool-call handling
- search_files: def _converse|preemption.checkpoint|checkpoint\(\) @ src/forgel/coding_agent.py — Find preemption checkpoints in coding agent
- search_files: def _request_async|def _request\( @ tests/test_supervisor_routing.py — See how tests issue async daemon operations
- read_file: src/forgel/model.py — Inspect local client tool-calling fallback for bridge
- read_file: src/forgel/coding_agent.py — Read coding agent converse loop for model interaction
- search_files: complete_with_tools @ src/forgel — Find tool-calling request path
- search_files: SYSTEM_PROMPT|NATIVE_SYSTEM_PROMPT|"run"|"command"|reply_format|json.loads @ src/forgel/coding_agent.py — Inspect coding agent model response format
- search_files: def _parse|parse_coding|kind.*"run|"command" @ src/forgel/native_tools.py — Inspect native tool fallback parsing
- read_file: src/forgel/daemon.py — Read task execution flow in the daemon
- read_file: tests/e2e/run_release_session_e2e.py — Read fixture creation in release session e2e
- read_file: tests/e2e/run_release_session_e2e.py — Read OwnerMessageRun setup with real daemon and tasks
- search_files: ^def _owner_|^def _selection_settings|^class OwnerMessageBridge|^def render_project_config|render_project_config @ tests/e2e/run_release_session_e2e.py — Locate fixture helpers and bridge in release session e2e
- read_file: tests/e2e/run_release_session_e2e.py — Read OwnerMessageBridge implementation
- read_file: tests/e2e/run_release_session_e2e.py — Read coding and completion answers in bridge
- read_file: tests/e2e/run_release_session_e2e.py — Read owner task and release fixture helpers
- read_file: tests/e2e/run_release_session_e2e.py — Read role markers and constants
- search_files: _MARKER = |TASK_TEST_COMMAND|class OwnerMessage @ tests/e2e/run_release_session_e2e.py — Find role marker strings for the model bridge
- read_file: src/forgel/project_config.py — Read project config renderer and defaults
- search_files: def _selection_settings @ tests/e2e/run_release_session_e2e.py — Locate settings helper
- read_file: tests/e2e/run_release_session_e2e.py — Read fixture constants and role markers
- read_file: tests/e2e/run_release_session_e2e.py — Read selection settings helper
- read_file: tests/e2e/run_release_session_e2e.py — Read completion answer helper
- search_files: quality|QUALITY|review verdict|_review_verdict @ tests/e2e/run_release_session_e2e.py — Check quality check and review verdict bridge answers
- search_files: def process_task_result|task_qa|quality|MODEL|marker @ src/forgel/daemon.py — Find task result processing and QA flow in daemon
- search_files: def process_task_result|You are|marker|quality @ src/forgel/task_qa.py — Inspect task QA flow and model stages
- search_files: def process_task_result|process_task_result\( @ src/forgel — Locate processing of a coding result
- read_file: src/forgel/daemon.py — Read rest of task run after coding
- search_files: task_qa|task_review|free_text_spec @ src/forgel/config.py — Check default QA and review settings
- search_files: FORGEL_TASK_QA|FORGEL_TASK_REVIEW|task_qa @ src/forgel/cli.py — Check daemon CLI flags for task QA/review
- search_files: FORGEL_TASK_QA|FORGEL_TASK_REVIEW|FORGEL_FREE_TEXT_SPEC @ src/forgel — Find env controls for task QA/review
- read_file: src/forgel/task_review.py — Read task pipeline after coding (QA and review)
- search_files: You are|SYSTEM|MARKER|quality|model_client|complete @ src/forgel/task_qa.py — Inspect task QA model usage
- search_files: You are|SYSTEM|MARKER @ src/forgel/task_review.py — Find review role system prompts
- read_file: tests/e2e/run_daemon_api_e2e.py — Read questions scenario implementation
- read_file: tests/e2e/run_daemon_api_e2e.py — Read live delivery scenario rest
- read_file: tests/e2e/run_daemon_api_e2e.py — Read questions scenario continuation and facts
- read_file: tests/e2e/run_daemon_api_e2e.py — Read GOAL_A definitions and question options
- search_files: GOAL_A =|GOAL_B =|QUESTION_A =|CHOSEN_A =|FREE_TEXT_A = @ tests/e2e/run_daemon_api_e2e.py — Find question constants
- read_file: src/forgel/coding_agent.py — Read coding agent command execution for long-running command support
- search_files: timeout|def run_command|def run\(|class CommandRunner @ src/forgel/sandbox.py — Check command runner timeouts
- search_files: def _testing_policy|def _ensure_formal_spec|free_text_spec @ src/forgel/daemon.py — Check formal spec requirement before coding
- search_files: def _run_command|def _open_runner|def _command\( @ src/forgel/coding_agent.py — Locate command execution helpers
- read_file: src/forgel/sandbox.py — Read sandbox command runner interface and local runner
- read_file: src/forgel/config.py — Read Settings fields including sandbox and qa
- read_file: src/forgel/coding_agent.py — Read runner setup for coding agent
- read_file: src/forgel/coding_agent.py — Read command execution helper
- search_files: class LocalSandbox|def run\(|def available|class .*Sandbox @ src/forgel/sandbox.py — Find local command runner
- read_file: src/forgel/preemption.py — Check preemption model wrapper tool-calling support
- search_files: supports_tools|complete_with_tools @ src/forgel/model.py — Check which model clients support native tools
- search_files: supports_tools|answers_local @ src/forgel/model.py — Find supports_tools attributes
- search_files: sqlite_requirement|require_supported|UnsupportedSqlite|refuse\(|EXEMPT_COMMANDS @ src/forgel — Find where the version check is enforced on start and doctor
- search_files: def cmd_doctor|doctor|sqlite @ src/forgel/cli.py — Read doctor command implementation
- read_file: src/forgel/entry.py — Read engine entry dispatch and sqlite refusal
- read_file: src/forgel/cli.py — Read daemon CLI command handling including sqlite refusal
- read_file: src/forgel/cli.py — Read doctor command output
- search_files: def should_forward|daemon.*ensure|--ensure|--status|--stop @ src/forgel/forwarding.py — Understand forwarding and daemon lifecycle routing
- read_file: tests/test_image_sqlite.py — Read existing image SQLite tests
- read_file: tests/test_environment.py — Read environment contract tests
- read_file: tests/test_container.py — Read container tests for Dockerfile expectations
- read_file: tests/test_image_sqlite.py — Read image SQLite build tests
- read_file: Dockerfile — Read engine Dockerfile for SQLite build
- read_file: src/forgel/deploy.py — Check deploy image build references
- read_file: src/forgel/forwarding.py — Read forwarding selection for daemon commands
- search_files: def maybe_dispatch|daemon|doctor|version|cost @ src/forgel/client.py — Check client dispatch of daemon commands
- search_files: def _say\(|def _settings\(|def _ledger\( @ src/forgel/cli.py — Find say/settings/ledger helpers in cli
- search_files: cli_doctor_sqlite|cli_doctor_result_issues|cli_error|cli_doctor_sqlite @ src/forgel/locales/en.json — Check doctor and error output text
- read_file: src/forgel/client.py — Read maybe_dispatch handling of daemon
- search_files: def daemon @ src/forgel/client_cli.py — Find client_cli daemon handler
- search_files: DIRECT_COMMANDS @ src/forgel/forwarding.py — Check direct commands list
- read_file: src/forgel/cli.py — Read say/settings helpers
- read_file: src/forgel/client_cli.py — Read client_cli daemon lifecycle handler
- read_file: src/forgel/forwarding.py — Read direct commands
- read_file: src/forgel/client.py — Read client command sets
- read_file: src/forgel/daemon.py — Read formal spec check before task work
- read_file: tests/e2e/run_release_session_e2e.py — Read spec helper used by fixture
- search_files: def plan_release|def create_task @ src/forgel — Get signatures for task and release fixtures
- search_files: def adopt_repository @ src/forgel/adopt.py — Check adopt_repository signature and result
- read_file: src/forgel/tasks.py — Read create_task signature
- read_file: src/forgel/release_train.py — Read plan_release signature
- read_file: tests/e2e/run_release_session_e2e.py — Read _spec helper
- search_files: def eligible_pending_task @ src/forgel — Locate eligible pending task selection
- read_file: src/forgel/release_train.py — Read eligible pending task rules
- read_file: src/forgel/adopt.py — Read adopt_repository contract for fixture
- read_file: src/forgel/program_manifest.py — Check default template repos
- search_files: def _adopt_linked @ src/forgel/adopt.py — Locate local adoption implementation
- read_file: src/forgel/adopt.py — Check adopt_repository result fields
- read_file: src/forgel/adopt.py — Read local linked adoption implementation
- read_file: src/forgel/daemon.py — Read project releases advance and unique projects
- read_file: src/forgel/daemon.py — Read project work detection
- search_files: def _project_releases|def run_release|def advance_release @ src/forgel/daemon.py — Find release actions inside daemon cycle
- search_files: def blocking_release|def process_releases|RELEASE_WORK_ACTIONS|def run_release_audit @ src/forgel — Find release advance behaviour during daemon cycles
- read_file: src/forgel/release_train.py — Read rest of plan_release including task updates and status
- read_file: src/forgel/release_train.py — Read process_releases actions and model usage
- read_file: tests/e2e/run_release_session_e2e.py — Read review verdict and gate decision JSON shapes
- search_files: def run_task_review|SYSTEM_PROMPT|verdict_gate|verdict|status @ src/forgel/task_review.py — Understand reviewer expected answer format
- search_files: def run_task_qa|model|client @ src/forgel/task_qa.py — Confirm task QA uses no model
- read_file: tests/e2e/run_release_session_e2e.py — Read acceptance parsing for review verdict
- read_file: src/forgel/task_review.py — Read review prompt structure for acceptance criteria
- read_file: src/forgel/verdict_gate.py — Read verdict gate expected decision shape
- read_file: src/forgel/coding_agent.py — Read allowed command handling for coding agent
- search_files: def is_test_command|TEST_PATTERN|unittest|pytest @ src/forgel/test_wrapper.py — Check if our command is treated as a test command
- read_file: src/forgel/coding_agent.py — Read coding agent system prompt action constraints
- search_files: def run_command|def diagnoser_from|class Diagnoser|def diagnoser_for_home|alive|interval|check @ src/forgel/watchdog.py — Understand liveness judging of long-running commands
- search_files: def run_command|class CallContext|diagnoser @ src/forgel/watchdog.py — Locate watchdog command runner
- read_file: src/forgel/watchdog.py — Read watchdog intervals and thresholds
- read_file: src/forgel/watchdog.py — Read diagnoser creation from model client
- read_file: src/forgel/watchdog.py — Read run_command liveness check flow
- read_file: src/forgel/watchdog.py — Read watchdog after and interval defaults
- search_files: def candidates|def active_release|def run_selection @ src/forgel/release_train.py — Find release selection candidates logic
- search_files: def candidates|def active_release|def run_selection @ src/forgel — Locate selection module
- read_file: src/forgel/selection.py — Read release selection candidates
- search_files: def _init_test_commands @ src/forgel/adopt.py — Find test command initialization on adoption
- read_file: src/forgel/adopt.py — Read adoption test command selection
- read_file: src/forgel/adopt.py — Read adoption test command defaults
- read_file: src/forgel/selection.py — Check selection with no candidates
- read_file: src/forgel/selection.py — Read active_release and candidate start
- search_files: serve the client operation|acquire_project|project_worker_elsewhere|queued|activity.step @ src/forgel/forwarding.py — Understand how client operations are queued and emitted
- search_files: def _operation_thread|def _dispatch_operation|SUPERVISOR_OPERATIONS|def _serve_operation|def _handle_operation @ src/forgel/forwarding.py — Locate operation routing implementation
- read_file: src/forgel/forwarding.py — Read operation dispatch lanes
- read_file: src/forgel/forwarding.py — Read dispatch of an operation to the daemon loop
- search_files: begin_operation|serve the client operation|activity\.step|action="serve|queue @ src/forgel — Find activity events emitted for client operations
- read_file: src/forgel/event_stream.py — Read operation event emission
- read_file: src/forgel/preemption.py — Read preemption controller and step boundary mechanics
- read_file: src/forgel/preemption.py — Read checkpoint message pickup implementation
- read_file: src/forgel/forwarding.py — Read HTTP request acceptance in the daemon server
- search_files: def recent_connection|def serve_pending|def take_pending_request|_incoming|_deferred @ src/forgel/forwarding.py — Locate server acceptance and pending request methods
- read_file: src/forgel/forwarding.py — Read server accept and connection handling loop
- read_file: src/forgel/forwarding.py — Read request queue and recent connection tracking
- read_file: src/forgel/forwarding.py — Read accept loop and connection dispatch
- read_file: src/forgel/forwarding.py — Read accept loop thread body
- search_files: def _accept_loop|def _handle_connection|def _serve_client|_accept_thread @ src/forgel/forwarding.py — Find accept loop definition
- read_file: src/forgel/forwarding.py — Read connection accept and serve loop
- search_files: def status\(|client_status|pending|queue @ src/forgel/client_cli.py — Check status output fields for pending operations
- search_files: def error_facts|def _error_summary @ tests/e2e/run_daemon_api_e2e.py — Look at existing error fact helpers
- read_file: tests/test_daemon_api_e2e.py — Read test setup and driver loader
- read_file: tests/test_daemon_api_e2e.py — Read fact regression tests patterns
- read_file: tests/test_daemon_api_e2e.py — Read progress coverage tests
- search_files: build_sqlite|/opt/sqlite|sqlite-old|libsqlite3 @ tests — Find tests referencing SQLite build and paths
- search_files: run_daemon_api_e2e|Daemon API @ tests/e2e/README.md — Find daemon API section in gate documentation
- run: ['python3', '--version'] — Check local Python and environment
- run: ['python3', '-c', 'import sqlite3; print(sqlite3.sqlite_version)'] — Check local SQLite version for awareness
- read_file: tests/e2e/README.md — Read daemon API gate documentation section
- read_file: tests/e2e/README.md — Read rest of daemon API gate documentation
- read_file: src/forgel/daemon.py — Read ensure_daemon child spawn and log
- search_files: def ask|class Question|multi_select|questions"|list|form|single @ src/forgel/questions.py — Inspect supported owner question forms
- search_files: ask_questions|questions\.ask|ask_many|question_list|multi_select @ src/forgel/agent.py — See how agents ask questions (single, multi, list)
- read_file: src/forgel/questions.py — Read questions module doc and question request shape
- search_files: question|questions" @ src/forgel/product.py — Find how product agent asks questions
- search_files: questions @ src/forgel/agent.py — Find owner question handling in agent
- search_files: _transcript_path|transcript @ src/forgel/coding_agent.py — Find coding transcript format
- search_files: def _append_transcript|def _transcript|jsonl @ src/forgel/coding_agent.py — Read transcript recording helper
- read_file: src/forgel/coding_agent.py — Read coding agent action transcript recording
- read_file: src/forgel/coding_agent.py — Read transcript entry written for each action
- read_file: src/forgel/questions.py — Read question answer parsing for several questions
- read_file: src/forgel/questions.py — Check questions agent answer delivery format
- read_file: src/forgel/event_stream.py — Read event stream subscribe and snapshot behaviour
- read_file: src/forgel/event_stream.py — Read stream event attribution frame format
- search_files: def wait_event|def events @ tests/e2e/run_daemon_api_e2e.py — Check Subscription helper methods
- read_file: tests/e2e/run_daemon_api_e2e.py — Read Subscription class methods
- read_file: tests/e2e/run_release_session_e2e.py — Read child environment for real daemon fixture
- search_files: qa_runtime|sandbox|FORGEL_QA_RUNTIME|FORGEL_SANDBOX @ tests/e2e/run_release_session_e2e.py — Check e2e child engine env for local qa
- search_files: def _qa_checks|def run_task_qa|environment\.commands|sandbox @ src/forgel/task_qa.py — Check task QA checks and runtime selection
- read_file: src/forgel/task_qa.py — Read QA runtime selection for local/auto
- search_files: def qa_runtime|qa_runtime ==|runtime_choice|auto @ src/forgel — Find QA runtime auto resolution
- edit_file: environment/sqlite_version.py — Add the pinned older SQLite release to the single source of the pins
- edit_file: environment/sqlite_version.py — Expose the older release source archive naming and URL
- edit_file: environment/sqlite_version.py — Add the older library decision and CLI commands
- edit_file: environment/build_sqlite.sh — Allow the shared build script to build the compliant and the older SQLite library
- edit_file: environment/Dockerfile — Build the compliant library and the genuinely older library in the e2e stack
- edit_file: environment/Dockerfile — Install the older library in the e2e stack and verify it is genuinely loaded
- edit_file: tests/test_image_sqlite.py — Test the pinned older SQLite version and its decision
- edit_file: tests/test_image_sqlite.py — Test the older library CLI commands
- edit_file: tests/test_image_sqlite.py — Test the older SQLite library in the declared end-to-end stack
- run: ['python3', '-m', 'unittest', 'tests.test_image_sqlite'] — Verify the image and SQLite pin tests pass
- search_files: def finish_reviewed @ src/forgel/task_review.py — Locate finish_reviewed
- read_file: src/forgel/task_review.py — Read finish_reviewed behaviour
- read_file: src/forgel/task_review.py — Read finish_reviewed push handling
- read_file: src/forgel/coding_agent.py — Read coding loop checkpoint placement
- read_file: src/forgel/coding_agent.py — Read second checkpoint placement in coding loop
- search_files: dry_run @ src/forgel — Check dry-run plan behavior
- read_file: src/forgel/planner.py — Read dry-run plan result handling
- read_file: src/forgel/client_cli.py — Read plan operation result payload
- search_files: class .*Question|raise .*Question|paused|question.*error|operation_failed @ src/forgel/product.py — Find how product questions surface through plan
- search_files: class .*Question|raise Plan|PlanPaused|paused|question @ src/forgel/planner.py — Find plan question outcome
- read_file: src/forgel/daemon_api.py — Read daemon_api mapping of plan operation and results
- read_file: src/forgel/planner.py — Read plan flow after product agent returns question
- read_file: tests/e2e/run_daemon_api_e2e.py — Read rest of existing interrupt scenario for history checks
- read_file: tests/e2e/run_daemon_api_e2e.py — Read process introspection helper
- read_file: tests/e2e/run_daemon_api_e2e.py — Read process listing helper
- search_files: _processes_for\( @ tests/e2e/run_daemon_api_e2e.py — See how _processes_for is used in facts
- read_file: tests/e2e/run_daemon_api_e2e.py — Read remote target facts for process check pattern
- read_file: tests/e2e/run_daemon_api_e2e.py — Read no_process computation
- edit_file: tests/e2e/run_daemon_api_e2e.py — Add imports for the new fixtures, scenarios and older SQLite proof
- edit_file: tests/e2e/run_daemon_api_e2e.py — Declare the new named scenarios in the daemon gate order
- edit_file: tests/e2e/run_daemon_api_e2e.py — Declare the task-work model roles and the older SQLite library contract
- edit_file: tests/e2e/run_daemon_api_e2e.py — Recognise coding, review, verdict-gate and completion model roles in the deterministic provider
- edit_file: tests/e2e/run_daemon_api_e2e.py — Let a held streamed answer wait for the scenario without a short fixed timeout
- edit_file: tests/e2e/run_daemon_api_e2e.py — Add real adopted project and pending task fixtures to the scenario state
- search_files: def _wait|def wait_for @ tests/e2e/run_daemon_api_e2e.py — Check existing wait helper in daemon driver
- edit_file: tests/e2e/run_daemon_api_e2e.py — Add real project, task, model bridge and bounded operation helpers
- search_files: GOAL_A =|def _question_for|asked\["question"\]|data\["question"\] = None @ tests/e2e/run_daemon_api_e2e.py — Locate question constants and responder branches
- read_file: tests/e2e/run_daemon_api_e2e.py — Read question responder block to extend
- edit_file: tests/e2e/run_daemon_api_e2e.py — Define the several-questions form for the concurrent questions proof
- edit_file: tests/e2e/run_daemon_api_e2e.py — Answer the several-questions goal as one ordered list
- edit_file: tests/e2e/run_daemon_api_e2e.py — Support the ordered list of questions in the deterministic product answer
- search_files: def close\( @ src/forgel/ledger.py — Check Ledger.close idempotence
- read_file: src/forgel/ledger.py — Read Ledger close implementation
- read_file: src/forgel/ledger.py — Read Ledger.close body
- search_files: New message:|Owner message: @ src/forgel — Check chat agent prompt message section markers
- search_files: def _agent_prompt|def prompt|New message @ src/forgel/chat.py — Inspect chat agent prompt construction
- read_file: src/forgel/agent.py — Read owner message agent prompt
- read_file: src/forgel/agent.py — Read follow-up agent prompt
- search_files: def digest|Acceptance @ src/forgel/contract.py — Check acceptance rendering in task contract digest
- read_file: src/forgel/contract.py — Read contract digest format
- read_file: src/forgel/contract.py — Read digest block format
- read_file: src/forgel/task_review.py — See review prompt acceptance rendering
- search_files: product_agent @ src/forgel/config.py — Check product_agent default from environment
- read_file: src/forgel/config.py — Read env-derived settings defaults
- read_file: src/forgel/product.py — Read product question answer shape for several questions
- search_files: update\.get\("questions"\)|get\("questions"\)|_question_answer|needs_refresh|def refresh @ src/forgel/planner.py — Check planner handling of multiple product questions
- read_file: src/forgel/questions.py — Read question recording and listing order
- edit_file: tests/e2e/run_daemon_api_e2e.py — Add the parallel project, parallel invariant and SQLite refusal scenarios with their facts
- read_file: src/forgel/providers/github_auth.py — Check github auth status for writes in doctor
- search_files: def status|write|save|mkdir @ src/forgel/providers/github_auth.py — Find writes in github auth status
- read_file: src/forgel/providers/github_auth.py — Read github auth status for writes
- edit_file: tests/e2e/run_daemon_api_e2e.py — Allow bounded calls to carry protocol-version arguments
- edit_file: tests/e2e/run_daemon_api_e2e.py — Start the daemon paused before any task exists in the parallel project scenario
- edit_file: tests/e2e/run_daemon_api_e2e.py — Subscribe before resuming the paused daemon so every activity event is captured
- edit_file: tests/e2e/run_daemon_api_e2e.py — Remove the unnecessary status probe from the fresh home before the refusal snapshot
- edit_file: tests/e2e/run_daemon_api_e2e.py — Register the new scenario runners in the daemon gate
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_daemon_api_e2e.py'] — Check the driver compiles
- bash: python3 -m py_compile tests/e2e/run_daemon_api_e2e.py 2>&1; echo EXIT:$? — See the compile error in the driver
- run: ['python3', '-c', "import py_compile; py_compile.compile('tests/e2e/run_daemon_api_e2e.py', doraise=True); print('ok')"] — Report the compile error with a traceback
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest', 'tests.test_daemon_api_e2e.ScenarioSelectionTest', 'tests.test_daemon_api_e2e.ProgressCoverageTest'] — Check the driver loads and existing declaration tests fail only on the undeclared new names
- edit_file: environment.yaml — Document the new declared scenarios in the environment contract
- edit_file: environment.yaml — Declare the new named scenarios under the daemon gate
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=parallel_projects', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Exercise the parallel projects scenario locally to verify the real daemon path
- search_files: def event_frame @ src/forgel/daemon_api.py — Check event frame fields
- read_file: src/forgel/daemon_api.py — Read event_frame implementation
- search_files: class AllProjectsWatch|def emit|project= @ src/forgel/progress.py — Check global watch event attribution
- read_file: src/forgel/progress.py — Read progress watch event shapes
- read_file: src/forgel/progress.py — Read AllProjectsWatch idle event attribution
- edit_file: tests/e2e/run_daemon_api_e2e.py — Allow the documented project-less all-projects idle statement while checking every work event is attributed
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=parallel_projects', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Rerun the parallel projects scenario after the attribution fix
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=parallel_invariants', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Exercise the parallel invariants scenario locally
- run: ['python3', '-c', "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); o,r=m._parallel_questions_case(); print('RESET',r); print(json.dumps(o, indent=2, default=str))"] — Inspect the questions case observation to find the failing property
- run: ['python3', '-c', "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); orig=m._bounded_call\ndef logged(client, operation, params=None, timeout=20.0, **kw):\n    r=orig(client, operation, params, timeout, **kw)\n    if operation in ('plan','questions','answer'):\n        print('CALL', operation, params, '->', None if r is None else {'ok': r.ok, 'code': r.code, 'error': r.error, 'payload': r.payload})\n    return r\nm._bounded_call=logged\no,r=m._parallel_questions_case(); print(json.dumps(o, indent=2, default=str))"] — Log the plan and question calls in the questions case
- edit_file: tests/e2e/run_daemon_api_e2e.py — Track which goal's question was already asked in the responder
- edit_file: tests/e2e/run_daemon_api_e2e.py — Ask each unsolicited question once and never repeat it after its answer
- search_files: def parallel_questions_facts|def _parallel_questions_case|def parallel_interruption_facts @ tests/e2e/run_daemon_api_e2e.py — Locate the questions case block to rewrite
- read_file: tests/e2e/run_daemon_api_e2e.py — Read current questions facts and case start
- read_file: tests/e2e/run_daemon_api_e2e.py — Read current questions case rest
- edit_file: tests/e2e/run_daemon_api_e2e.py — Ask, answer and continue each question form in turn while the other project works
- edit_file: tests/e2e/run_daemon_api_e2e.py — Judge each question form's ordered listing in the concurrent questions scenario
- run: ['python3', '-c', "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); o,r=m._parallel_questions_case(); print('RESET',r); print(json.dumps(o, indent=2, default=str)); print(m.parallel_questions_facts(o))"] — Verify the questions case now passes after the sequential ask-answer fix
- run: ['python3', '-c', "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); orig=m.ScenarioState.start_bridge\ndef start(self, answer):\n    def logged(role, system, prompt, messages):\n        a=answer(role,system,prompt,messages)\n        if a is None: print('UNHANDLED', role, repr(system[:80]))\n        return a\n    return orig(self, logged)\nm.ScenarioState.start_bridge=start\no,r=m._parallel_questions_case(); print('provider_clean', o.get('provider_clean'))"] — Find which model role is unhandled in the questions case
- run: ['python3', '-c', "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); bridges=[]; orig=m.ScenarioState.start_bridge\ndef start(self, answer):\n    b=orig(self, answer); bridges.append(b); return b\nm.ScenarioState.start_bridge=start\norig_cls=m.TaskWorkBridge\nclass TB(orig_cls):\n    def __init__(self,*a,**k):\n        super().__init__(*a,**k); bridges.append(self)\nm.TaskWorkBridge=TB\no,r=m._parallel_questions_case(); b=bridges[0]; t=bridges[1]; print('unhandled', b.unhandled); print('failures', b.failures); print('calls', t.calls); print('unexpected', t.unexpected); print('order', t.order[:20])"] — Inspect the provider state for the questions case
- run: ['python3', '-c', "import importlib.util, json, sys; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); bridges=[]; orig=m.ScenarioState.start_bridge\ndef start(self, answer):\n    b=orig(self, answer); bridges.append(b); return b\nm.ScenarioState.start_bridge=start\norig_cls=m.TaskWorkBridge\nclass TB(orig_cls):\n    def __init__(self,*a,**k):\n        super().__init__(*a,**k); bridges.append(self)\nm.TaskWorkBridge=TB\no,r=m._parallel_questions_case(); b=bridges[1]; t=bridges[0]; print('unhandled', b.unhandled); print('failures', b.failures); print('calls', t.calls); print('unexpected', t.unexpected); print('order', t.order[:30])"] — Print provider state for questions case with correct object order
- edit_file: tests/e2e/run_daemon_api_e2e.py — Check the questions case provider after the other project's task completes
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=parallel_invariants', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the parallel invariants scenario after the questions fix
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=sqlite_version_refusal', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Check the SQLite refusal scenario names the missing older library capability locally
- edit_file: tests/e2e/run_daemon_api_e2e.py — Compare the diagnostic's tree state against its own immediate pre-state
- edit_file: tests/e2e/run_daemon_api_e2e.py — Use the isolated pre-doctor snapshot for the diagnostic's unchanged-data fact
- run: ['python3', '-c', "import tempfile, sys; sys.path.insert(0,'src'); from pathlib import Path; from forgel.ledger import Ledger; d=tempfile.mkdtemp(); l=Ledger(Path(d)/'l.db'); l.close(); l.close(); print('ok')"] — Confirm closing the fixture ledger twice is safe
- edit_file: tests/test_daemon_api_e2e.py — Add declaration and fact regression tests for the new parallel and SQLite scenarios
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e'] — Verify the daemon API e2e declaration and fact tests pass
- edit_file: tests/e2e/README.md — Document the new declared scenarios and the behaviour each proves
- search_files: e2e_scenarios|run_daemon_api_e2e|environment/Dockerfile|sqlite_version @ tests — Find repository tests affected by environment contract and image changes
- search_files: old-archive|OLD_VERSION|SHA|environment @ tests/test_install.py — Check installer tests for environment references
- search_files: SCENARIO_ORDER|run_daemon_api_e2e @ tests — Find any other test asserting daemon gate scenario list
- edit_file: tests/e2e/run_daemon_api_e2e.py — Tighten supplied-version and unmodified-engine detection for the refusal scenario
- edit_file: tests/e2e/run_daemon_api_e2e.py — Require the older library to be a real shared library, not a stand-in
- edit_file: tests/e2e/run_daemon_api_e2e.py — Verify the older library is a genuine shared library in the stack
- edit_file: tests/e2e/run_daemon_api_e2e.py — Record the real-library check in the observed stack
- edit_file: tests/e2e/run_daemon_api_e2e.py — Treat a version value on the engine start command line as supplied too
- edit_file: tests/e2e/run_daemon_api_e2e.py — Require the diagnostic's own sqlite line to name the loaded version, minimum and instruction
- edit_file: tests/e2e/run_daemon_api_e2e.py — Require the compliant diagnostic sqlite line to carry the actually loaded version
- edit_file: tests/e2e/run_daemon_api_e2e.py — Avoid flagging unrelated runtime version variables while detecting any supplied version
- edit_file: tests/test_daemon_api_e2e.py — Include the real-library flag in the synthetic passing observation
- edit_file: tests/test_daemon_api_e2e.py — Check unrelated runtime version variables are not treated as a supplied version
- edit_file: tests/test_daemon_api_e2e.py — Check a substituted library turns the stack fact red
- run: ['curl', '-sI', '--max-time', '15', 'https://www.sqlite.org/2024/sqlite-autoconf-3460100.tar.gz'] — Verify the pinned older SQLite source archive URL exists
- read_file: tests/test_test_progress.py — Check progress tests over declared e2e scenarios
- read_file: tests/test_converted_roles_native.py — Check converted roles test use of e2e_scenarios
- read_file: tests/test_project_test_environment.py — Check project test environment expectations on e2e declarations
- run: ['python3', '-m', 'unittest', 'tests.test_image_sqlite', 'tests.test_daemon_api_e2e', 'tests.test_e2e_policy', 'tests.test_sqlite_requirement', 'tests.test_e2e.DeclaredE2ETest'] — Run the unit tests around the changed stack contract and daemon gate declaration
- run: ['docker', '--version'] — Check whether the Docker stack image can be built locally for verifying the older SQLite library path
- edit_file: tests/test_daemon_api_e2e.py — Test the SQLite stack helpers used by the refusal scenario
- edit_file: tests/test_daemon_api_e2e.py — Import os for the SQLite helper test
- edit_file: tests/test_daemon_api_e2e.py — Use the exact library path environment string in the test
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e'] — Verify the updated tests pass
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=parallel_projects,parallel_invariants', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify the two new parallel scenarios give the same outcome in another order and keep the reset proportionate
- edit_file: environment/Dockerfile — Ensure the destination directory for the older library exists in the produced stack image
- search_files: class .*Session|def close_current|_sessions = @ src/forgel — Check Ledger session close idempotence
- read_file: src/forgel/ledger.py — Inspect Ledger session handling
- read_file: src/forgel/storage.py — Read StoreSessions close idempotence
- run: ['python3', '-c', "import importlib.util, json, sys, pathlib, shutil; sys.path.insert(0,'tests/e2e'); sys.path.insert(0,'src'); base=pathlib.Path('tmp/verify-old-lib'); shutil.rmtree(base, ignore_errors=True); base.mkdir(parents=True); (base/'libsqlite3.so.0').write_bytes(b'\\x7fELF'+b'\\0'*120000); spec=importlib.util.spec_from_file_location('d','tests/e2e/run_daemon_api_e2e.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); m.SQLITE_OLD_LIB_DIR=base; r=m.scenario_sqlite_version_refusal(); print(json.dumps([(c[0], c[1], c[2][:200]) for c in r['checks']], indent=2)); shutil.rmtree(base, ignore_errors=True)"] — Exercise the SQLite refusal scenario branch with the stack library present to catch runtime errors
- run: ['python3', '-m', 'unittest', 'tests.test_environment', 'tests.test_test_progress.RepoProgressTest', 'tests.test_converted_roles_native'] — Run environment and progress declaration tests affected by the contract update
- edit_file: tests/test_daemon_api_e2e.py — Keep the library path assertion portable across separators
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=questions_and_answers,live_delivery,interrupt_in_flight', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify existing daemon API scenarios still pass after the shared responder and provider changes
- read_file: .github/workflows/image.yml — Check image workflow for assumptions about the SQLite build
- search_files: sqlite_version|old-check|build_sqlite @ .github — Find workflow references to SQLite build
- read_file: environment/Dockerfile — Review the edited environment Dockerfile ordering
- edit_file: environment/sqlite_version.py — Describe both pinned releases in the single pin source
- read_file: Makefile — Check lint and test commands for the project
- read_file: pyproject.toml — Check lint config
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint compile step
- edit_file: tests/e2e/run_daemon_api_e2e.py — Name the held and blocked projects explicitly in a parallel project failure detail
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e', 'tests.test_image_sqlite'] — Run the tests added and changed for this task
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Verify the repository compiles cleanly
- read_file: src/forgel/__main__.py — Verify python -m forgel dispatches through entry.main for the refusal
- read_file: tests/e2e/run_daemon_api_e2e.py — Review the full sqlite refusal scenario branch for errors
- read_file: tests/e2e/run_daemon_api_e2e.py — Review the rest of the SQLite refusal scenario
- edit_file: tests/e2e/run_daemon_api_e2e.py — Check the endpoint absence right after the refused start before any cleanup
- search_files: ^class  @ tests/test_project_test_environment.py — Find the class asserting the repository e2e declarations
- search_files: ^class  @ tests/test_test_progress.py — Find the class asserting declared e2e scripts
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e', 'tests.test_image_sqlite', 'tests.test_project_test_environment.DeclaredProjectEnvironmentTest', 'tests.test_test_progress.ProjectEnvironmentSwitchTest'] — Run all tests covering the changed declaration, image contract and added scenario facts
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Verify the final tree compiles cleanly
