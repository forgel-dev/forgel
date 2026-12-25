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
