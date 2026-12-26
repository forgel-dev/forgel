# Agent Run: Prove parallel projects, preserved invariants and the SQLite version check in a declared end-to-end run

- Task: `20261225151842_prove-parallel-projects-preserved-invari`
- Status: `done`
- Repository: `main`
- Steps: 254
- Finished: 2026-12-26T10:49:33+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- In this runtime the declared daemon API e2e command executes on the local host, not inside the built environment image, so the declared end-to-end stack build is performed by the gate before any scenario runs: it compiles the pinned older SQLite release from its official source with the same build script the image uses into a gitignored local stack directory once, and later runs reuse that built library without network or build. The image path `/opt/forgel-e2e/sqlite-old/lib` remains the first choice when present.
- The one-time local stack build fetches the pinned SQLite source archive from sqlite.org only when the stack does not already carry the built older library; the scenarios themselves touch no network, and no version value is supplied to the check.
- The time a local stack build takes to compile the older library runs before the first scenario report; the scenario timings and reset accounting remain unchanged because the stack directory is environment state, not scenario state.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 254
- Estimated input tokens (all calls): 60261378
- Provider input/output tokens: 80102534 / 297459
- Provider cache hit/miss tokens: 79510400 / 592134
- Estimated prompt at the end: 149979 tokens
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

Made the declared daemon API end-to-end gate green in the environment it actually runs in by having the declared stack build carry the genuinely older pinned SQLite library (3.46.1) for the local host as it already does for the environment image.

What changed and why:
- The gate previously looked only at the image path `/opt/forgel-e2e/sqlite-old/lib`, which does not exist when the declared command runs on a local host, so `sqlite_version_refusal` ended red naming the missing library. The driver now resolves the older library from the declared image stack or, when the image is not in use, from a local stack directory under the repository (`tmp/forgel-e2e/sqlite-old/lib`, gitignored).
- Before any scenario runs, `main()` prepares the declared stack when `sqlite_version_refusal` is selected: if the image or local stack already really loads the pinned older release it is reused without any network or build; otherwise the same `environment/build_sqlite.sh` the image uses compiles the pinned older SQLite from its official source once and records a build log. If preparation fails the library stays absent and the scenario remains red naming the missing capability — never skipped, passed or substituted.
- Library discovery now recognises both Linux (`libsqlite3.so*`) and macOS (`libsqlite3*.dylib`) names, and the refusing runtime receives the resolved directory so the unmodified engine start and the unmodified installation diagnostic actually load the older library and refuse with the version they read, the minimum and instructions.
- Fixed the diagnostic line lookup that matched an earlier `OK home writable ...` line because the scenario's temporary home path contains "sqlite": it now identifies the line by its check name (`sqlite`).
- `environment/build_sqlite.sh` accepts the gate's interpreter (`PYTHON`) and computes the job count portably so the same script builds the local stack on hosts without `nproc`.
- Updated the gate documentation in `tests/e2e/README.md` and the contract comment in `environment.yaml` to describe the stack build on the image and on a local host.
- Added unit coverage for the local stack location, library name patterns, stack directory resolution, one-time preparation via the shared build script, reuse of a ready stack, preparation before scenarios, and the diagnostic line lookup.

Verification:
- Full declared daemon API end-to-end gate run through `forgel.test_wrapper`: exit 0, all 30 scenario runs passed (15 scenarios forward and reverse order, including `sqlite_version_refusal` with the same deterministic facts both times, and the whole set passed from a freshly cleared local stack after the build ran once).
- `python3 -m unittest tests.test_daemon_api_e2e tests.test_image_sqlite`: 64 tests passed.
- `python3 -m compileall -q -x templates src tests`: passed.
- Related contract checks (`tests.test_e2e.DeclaredE2ETest`, `tests.test_e2e_policy`, `tests.test_sqlite_requirement`): 26 tests passed.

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
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_image_sqlite"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["git", "show", "--stat", "HEAD"]` → exit 0
- `["git", "show", "--stat", "d4223396"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "show", "--name-only", "--format=", "HEAD"]` → exit 0
- `["git", "diff", "--", "docs/program/tasks/20261225151842_prove-parallel-projects-preserved-invari.json"]` → exit 0
- `["git", "show", "d4223396", "--", "tests/e2e/README.md", "environment.yaml"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_image_sqlite"]` → exit 0
- `["git", "log", "--oneline", "-6"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["uname", "-a"]` → exit 0
- `["ls", "-la", "docs/program/command-output"]` → exit 0
- `["git", "show", "--name-only", "--format=", "HEAD"]` → exit 0
- `["git", "log", "--oneline", "-15"]` → exit 0
- `["ls", "-la", "docs/program/agent"]` → exit 0
- `["git", "show", "--stat", "1bd32961"]` → exit 0
- `["git", "show", "--stat", "9e7f2ac6"]` → exit 0
- `["ls", "docs/program/agent/20261225151842_prove-parallel-projects-preserved-invari.qa.md", "docs/program/agent/20261225151842_prove-parallel-projects-preserved-invari.review.md"]` → exit 0
- `["head", "-50", "docs/program/agent/20261225151842_prove-parallel-projects-preserved-invari.review.md"]` → exit 0
- `["git", "show", "--stat", "5cdc2bb2"]` → exit 0
- `["python3", "-c", "import sqlite3, sys; print(sys.executable); print(sys.version); print(sqlite3.sqlite_version)"]` → exit 0
- `["python3", "-c", "import sqlite3; print(sqlite3.__file__)"]` → exit 0
- `["ls", "-la", "/usr/lib/libsqlite3.dylib"]` → exit 1
- `["python3", "-c", "import ctypes, subprocess; print(subprocess.run(['otool','-L','/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/lib-dynload/_sqlite3.cpython-314-darwin.so'],capture_output=True,text=True).stdout)"]` → exit 0
- `["/usr/bin/python3", "-c", "import sqlite3, sys; print(sys.version); print(sqlite3.sqlite_version)"]` → exit 0
- `["ls", "-la", "/usr/local/opt/sqlite/lib"]` → exit 0
- `["git", "show", "20261225151842_prove-parallel-projects-preserved-invari", "--stat"]` → exit 128
- `["cat", ".gitignore"]` → exit 0
- `["cat", ".dockerignore"]` → exit 0
- `["tail", "-40", ".gitignore"]` → exit 0
- `["find", "/usr/local", "/opt", "/Users/okalistratov/.local", "-name", "libsqlite3*.dylib", "-maxdepth", "8"]` → exit 0
- `["ls", "-la", "/usr/local/Cellar/sqlite"]` → exit 0
- `["python3", "-c", "import subprocess, sys; print(subprocess.run(['readlink', sys.executable], capture_output=True, text=True).stdout)"]` → exit 0
- `["which", "nproc"]` → exit 0
- `["sh", "environment/build_sqlite.sh", "old", "/Users/okalistratov/Documents/sites/metaharness/tmp/forgel-e2e/sqlite-old"]` → exit 0
- `["env", "DYLD_LIBRARY_PATH=/Users/okalistratov/Documents/sites/metaharness/tmp/forgel-e2e/sqlite-old/lib", "python3", "-c", "import sqlite3; print(sqlite3.sqlite_version)"]` → exit 0
- `["env", "LD_LIBRARY_PATH=/Users/okalistratov/Documents/sites/metaharness/tmp/forgel-e2e/sqlite-old/lib", "python3", "-c", "import sqlite3; print(sqlite3.sqlite_version)"]` → exit 0
- `["ls", "-la", "tmp/forgel-e2e/sqlite-old/lib"]` → exit 0
- `["git", "show", "--stat", "4b0ded5f"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=sqlite_version_refusal", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 1
- `["env", "PYTHONPATH=src", "DYLD_LIBRARY_PATH=/Users/okalistratov/Documents/sites/metaharness/tmp/forgel-e2e/sqlite-old/lib", "python3", "-m", "forgel", "doctor", "--home", "/tmp/forgel-doctor-probe"]` → exit 1
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=sqlite_version_refusal", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["rm", "-rf", "tmp/forgel-e2e"]` → exit 0
- `["env", "FORGEL_E2E_SCENARIOS=sqlite_version_refusal", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python", "tests/e2e/run_daemon_api_e2e.py"]` → exit 127
- `["env", "FORGEL_E2E_SCENARIOS=sqlite_version_refusal", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["ls", "-la", "tmp/forgel-e2e/sqlite-old"]` → exit 0
- `["ls", "-la", "tmp/forgel-e2e/sqlite-old/lib"]` → exit 0
- `["head", "-5", "tmp/forgel-e2e/sqlite-old/build.log"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_image_sqlite"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest", "tests.test_image_sqlite"]` → exit 0
- `["env", "PYTHONPATH=src", "python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "PYTHONPATH=src", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_image_sqlite"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_e2e.DeclaredE2ETest", "tests.test_e2e_policy", "tests.test_sqlite_requirement"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "tests.test_image_sqlite"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00075, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084191, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.003s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
FORGEL_TEST_EVENT {"duration": 0.002743, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.001s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
FORGEL_TEST_EVENT {"duration": 0.001488, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.004s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.00372, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002208, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002204, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002367, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002213, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002087, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.002188, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002279, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002312, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate
FORGEL_TEST_EVENT {"duration": 0.002461, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate (0.004s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003657, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression (0.002s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.002153, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008835, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001926, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002057, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002012, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions (0.002s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building
FORGEL_TEST_EVENT {"duration": 0.0019, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002288, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_finish"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run (0.002s)
=== DAEMON API E2E ===
PASS ok
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"duration": 0.002286, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered (0.003s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract
FORGEL_TEST_EVENT {"duration": 0.002969, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract (0.052s)
FORGEL_TEST_EVENT {"duration": 0.051722, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack (0.004s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names
FORGEL_TEST_EVENT {"duration": 0.004319, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names (0.004s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release
FORGEL_TEST_EVENT {"duration": 0.003528, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004822, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.003s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.003204, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.007s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
FORGEL_TEST_EVENT {"duration": 0.007465, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.002s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.002269, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002219, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.002s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
FORGEL_TEST_EVENT {"duration": 0.002298, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.002s)
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
FORGEL_TEST_EVENT {"duration": 0.002198, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002032, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002181, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002492, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002117, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001975, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source", "type": "test_start"}
running tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source
passed tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source (0.024s)
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release
FORGEL_TEST_EVENT {"duration": 0.024434, "status": "passed", "test": "tests.test_image_sqlite.DeployContextTest.test_the_deploy_build_context_carries_every_image_copy_source", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release (0.001s)
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image
FORGEL_TEST_EVENT {"duration": 0.000663, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_compiles_the_pinned_source_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image (0.001s)
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version
FORGEL_TEST_EVENT {"duration": 0.000729, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_installs_the_compiled_library_in_the_produced_image", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version (0.000s)
running tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads
FORGEL_TEST_EVENT {"duration": 0.000372, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_pins_the_shared_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads (0.000s)
running tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime
FORGEL_TEST_EVENT {"duration": 0.000324, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_each_image_verifies_the_version_its_runtime_loads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000324, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_no_image_keeps_the_toolchain_or_the_source_tree_at_runtime", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00062, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_can_build_the_older_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000393, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_build_script_fetches_the_pinned_archive", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library", "type": "test_start"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000727, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_end_to_end_stack_carries_the_older_library", "type": "test_finish"}
running tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library", "type": "test_start"}
passed tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000364, "status": "passed", "test": "tests.test_image_sqlite.ImageDefinitionTest.test_the_engine_image_does_not_carry_the_older_library", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version (0.043s)
FORGEL_TEST_EVENT {"duration": 0.043063, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_accepts_the_pinned_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three (0.130s)
FORGEL_TEST_EVENT {"duration": 0.129838, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_rejects_a_wrong_version_and_names_the_three", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version (0.216s)
FORGEL_TEST_EVENT {"duration": 0.215636, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_old_pin_and_checks_the_old_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile
passed tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile (0.086s)
FORGEL_TEST_EVENT {"duration": 0.085782, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionCheckCommandTest.test_the_command_reports_the_pin_the_images_compile", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected
FORGEL_TEST_EVENT {"duration": 0.000401, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_pin_below_the_minimum_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0002, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_minimum_but_not_the_pin_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected
FORGEL_TEST_EVENT {"duration": 0.000183, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_above_the_pinned_one_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000383, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_below_the_minimum_is_rejected", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted
FORGEL_TEST_EVENT {"duration": 0.000275, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_a_version_that_is_not_a_release_is_rejected", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000278, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_exact_pinned_version_is_accepted", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering", "type": "test_start"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering (0.000s)
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version
FORGEL_TEST_EVENT {"duration": 0.000409, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_archive_follows_sqlite_numbering", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000418, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_decision_accepts_only_the_pinned_older_version", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000378, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_old_pin_is_below_the_minimum_and_distinct", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000251, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_pinned_version_is_at_or_above_the_minimum", "type": "test_finish"}
running tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering", "type": "test_start"}
passed tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00028, "status": "passed", "test": "tests.test_image_sqlite.SqliteVersionDecisionTest.test_the_source_archive_follows_sqlite_numbering", "type": "test_finish"}

----------------------------------------------------------------------
Ran 64 tests in 0.749s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 64, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['git', 'log', '--oneline', '-6'] — Check recent commit history to see what has landed.
- read_file: environment.yaml — Check declared e2e gate command and scenarios.
- read_file: environment/Dockerfile — See how the e2e stack builds and installs SQLite libraries.
- read_file: environment/build_sqlite.sh — See the SQLite build script for old/compliant libraries.
- read_file: environment/sqlite_version.py — See the version check helper used at image build time.
- read_file: environment.yaml — Read the declared e2e commands and scenarios in full.
- search_files: def scenario_sqlite_version_refusal|SQLITE_OLD_LIB|OLD_SQLITE|missing from the stack|older SQLite @ tests/e2e/run_daemon_api_e2e.py — Locate the sqlite refusal scenario implementation.
- run: ['git', 'status', '--porcelain'] — Check the current working tree state.
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the sqlite refusal scenario implementation.
- run: ['uname', '-a'] — Check the sandbox platform.
- bash: ls -la /opt/ 2>&1; echo ---; ls -la /opt/forgel-e2e/sqlite-old/lib 2>&1; echo ---; python3 -c "import sqlite3; print(sqlite3.sqlite_version)" 2>&1; echo ---; python3 --version — Inspect whether the older library and stack paths exist in this environment.
- run: ['ls', '-la', 'docs/program/command-output'] — List recorded command outputs from the QA run.
- run: ['git', 'show', '--name-only', '--format=', 'HEAD'] — See files changed by the last commit.
- run: ['git', 'log', '--oneline', '-15'] — See recent history to locate committed task work.
- run: ['ls', '-la', 'docs/program/agent'] — Find the QA report and transcript for this task.
- run: ['git', 'show', '--stat', '1bd32961'] — Inspect the previous attempt's committed files.
- run: ['git', 'show', '--stat', '9e7f2ac6'] — Check whether a later task touched the same e2e/Docker files.
- run: ['ls', 'docs/program/agent/20261225151842_prove-parallel-projects-preserved-invari.qa.md', 'docs/program/agent/20261225151842_prove-parallel-projects-preserved-invari.review.md'] — Confirm QA and review reports exist.
- search_files: sqlite_version_refusal|failed of 30|missing capability|e2e:7 @ docs/program/agent/20261225151842_prove-parallel-projects-preserved-invari.qa.md — Read QA's recorded failure details.
- search_files: sqlite_version_refusal|missing capability|e2e:7 @ docs/program/agent/20261225151842_prove-parallel-projects-preserved-invari.review.md — Read reviewer feedback details.
- search_files: 2 failed of 30|missing capability: no genuinely older|sqlite_version_refusal @ docs/program/agent — Find the latest QA/review text reporting the red e2e run.
- run: ['head', '-50', 'docs/program/agent/20261225151842_prove-parallel-projects-preserved-invari.review.md'] — Read the reviewer report from the previous attempt.
- search_files: sqlite_version_refusal|missing capability: no genuinely older SQLite library @ docs/program/command-output — Find the recorded e2e output showing the failure.
- search_files: sqlite_version_refusal|older SQLite library @ docs/program/tasks — Find QA/e2e failure info in task records.
- search_files: no genuinely older SQLite library is present @ docs/program — Locate the exact failure message recorded by QA.
- search_files: failed of 30 @ docs/program — Locate the recorded 30-scenario run summary.
- search_files: e2e|sqlite|docker|30 @ docs/program/agent/20261225151842_serve-all-projects-from-one-supervisor-w.qa.md — See how QA ran the e2e gate for the latest task.
- run: ['git', 'show', '--stat', '5cdc2bb2'] — Inspect the previous task result commits.
- read_file: docs/program/agent/20261225151842_serve-all-projects-from-one-supervisor-w.qa.md — Check QA commands and environment used by QA.
- run: ['python3', '-c', 'import sqlite3, sys; print(sys.executable); print(sys.version); print(sqlite3.sqlite_version)'] — Check the host Python's actually loaded SQLite version.
- run: ['python3', '-c', 'import sqlite3; print(sqlite3.__file__)'] — Locate the sqlite3 extension module to see its linked library.
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the rest of the sqlite refusal scenario including helper functions and result checks.
- search_files: def _library_environment|def _sqlite_probe|def _engine_environment|def _engine_from_repository|def _version_supplied|def _instruction_present|def _below_minimum|def _sqlite_checker @ tests/e2e/run_daemon_api_e2e.py — Locate the helper functions used by the sqlite scenario.
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the sqlite helper functions and platform library loading path.
- read_file: docs/program/agent/20261225151842_prove-parallel-projects-preserved-invari.qa.md — See how QA ran the e2e for this task in the previous attempt.
- run: ['ls', '-la', '/usr/lib/libsqlite3.dylib'] — Check the macOS system SQLite library presence.
- run: ['python3', '-c', "import ctypes, subprocess; print(subprocess.run(['otool','-L','/usr/local/Cellar/python@3.14/3.14.4/Frameworks/Python.framework/Versions/3.14/lib/python3.14/lib-dynload/_sqlite3.cpython-314-darwin.so'],capture_output=True,text=True).stdout)"] — See which SQLite library the host Python's _sqlite3 links against.
- run: ['docker', '--version'] — Check whether Docker is available for the environment stack.
- run: ['/usr/bin/python3', '-c', 'import sqlite3, sys; print(sys.version); print(sqlite3.sqlite_version)'] — Check whether system Python loads an older real SQLite library.
- run: ['mdfind', '-name', 'libsqlite3'] — Locate SQLite dynamic libraries present on the host.
- run: ['ls', '-la', '/usr/local/opt/sqlite/lib'] — List the Homebrew SQLite library files.
- recall: from 160 — Check the result of the earlier network probe for the SQLite source archive.
- read_file: tests/e2e/README.md — Read the gate documentation and how scenarios are described.
- read_file: Makefile — Check existing build/setup targets.
- search_files: environment\.build|build_environment|def _run_local|def _qa_checks|docker @ src/forgel/task_qa.py — Understand how QA runs environment e2e locally and whether it builds the environment.
- search_files: environment/sqlite|sqlite_version|OLD_VERSION|sqlite-old|build_sqlite @ tests — Find existing tests for the SQLite stack contract.
- run: ['git', 'show', '20261225151842_prove-parallel-projects-preserved-invari', '--stat'] — Check whether the task branch/ref exists.
- read_file: src/forgel/task_qa.py — Read QA check construction to see how declared e2e commands run.
- read_file: src/forgel/task_qa.py — Read the local check runner and environment handling.
- search_files: e2e:7 @ docs/program — Locate the record of the red declared e2e command.
- read_file: tests/e2e/README.md — Read the sqlite_version_refusal gate documentation section.
- read_file: tests/test_daemon_api_e2e.py — Read the unit tests for the sqlite scenario contract.
- search_files: environment/Dockerfile|build_command|environment\.build|BuildEnvironment|def build @ src/forgel — Find where the environment build is invoked in the runtime.
- read_file: tests/test_image_sqlite.py — Review the SQLite stack contract tests.
- search_files: def wrap_local|def command_argv @ src/forgel — Check how declared e2e command strings are parsed and wrapped.
- run: ['cat', '.gitignore'] — See ignored paths for local stack artifacts.
- run: ['cat', '.dockerignore'] — See what the Docker build context excludes.
- read_file: src/forgel/environment.py — Read command_argv parsing rules for declared e2e commands.
- read_file: src/forgel/test_wrapper.py — Read wrap_local behaviour for declared commands.
- run: ['tail', '-40', '.gitignore'] — See the end of gitignore for local stack rules.
- run: ['find', '/usr/local', '/opt', '/Users/okalistratov/.local', '-name', 'libsqlite3*.dylib', '-maxdepth', '8'] — Search the host for any real SQLite dylib already present.
- run: ['sqlite3', '--version'] — Check the host CLI's SQLite version.
- run: ['ls', '-la', '/usr/local/Cellar/sqlite'] — Check whether Homebrew keeps older SQLite versions.
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the driver main and scenario replay logic.
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the driver constants near the scenario list.
- read_file: tests/test_e2e.py — Check whether unit tests execute declared e2e commands.
- run: ['python3', '-c', "import os, pathlib, shutil, subprocess, sys; d=pathlib.Path('tmp/probe-oldlib'); shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True); src='/usr/local/Cellar/tcl-tk/9.0.1/lib/sqlite3.47.2/libsqlite3.47.2.dylib'; [(d/n).symlink_to(src) for n in ('libsqlite3.dylib','libsqlite3.0.dylib')]; e=dict(os.environ); e['DYLD_LIBRARY_PATH']=str(d.resolve()); r=subprocess.run([sys.executable,'-c','import sqlite3; print(sqlite3.sqlite_version)'],env=e,capture_output=True,text=True); print('rc',r.returncode); print('out',r.stdout.strip()); print('err',r.stderr.strip()); shutil.rmtree(d, ignore_errors=True)"] — Test whether DYLD_LIBRARY_PATH redirects the host Python to an older real SQLite dylib.
- run: ['python3', '-c', "import subprocess, sys; print(subprocess.run(['readlink', sys.executable], capture_output=True, text=True).stdout)"] — Check the interpreter symlink target for dyld environment inheritance.
- run: ['which', 'nproc'] — Check whether nproc exists on this host for the build script.
- run: ['sh', 'environment/build_sqlite.sh', 'old', '/Users/okalistratov/Documents/sites/metaharness/tmp/forgel-e2e/sqlite-old'] — Build the pinned older SQLite from real source on the host to verify the local stack build path.
- run: ['env', 'DYLD_LIBRARY_PATH=/Users/okalistratov/Documents/sites/metaharness/tmp/forgel-e2e/sqlite-old/lib', 'python3', '-c', 'import sqlite3; print(sqlite3.sqlite_version)'] — Verify the built older dylib is actually loaded by the host Python through the library search path.
- run: ['env', 'LD_LIBRARY_PATH=/Users/okalistratov/Documents/sites/metaharness/tmp/forgel-e2e/sqlite-old/lib', 'python3', '-c', 'import sqlite3; print(sqlite3.sqlite_version)'] — Check whether the Linux-style variable is also sufficient on this host.
- run: ['ls', '-la', 'tmp/forgel-e2e/sqlite-old/lib'] — Confirm the installed older library files.
- search_files: SQLITE_OLD_LIB_DIR|sqlite_version_refusal|_sqlite_|SQLITE_MINIMUM_VERSION @ tests/test_daemon_api_e2e.py — Find every unit test touching the SQLite stack location and scenario.
- search_files: def main|_run_scenarios|scenario_sqlite_version_refusal @ tests/test_daemon_api_e2e.py — Check whether unit tests call the driver main or scenarios directly.
- read_file: tests/test_image_sqlite.py — Read the build-script and Dockerfile contract tests before editing.
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the driver imports and ROOT definition.
- search_files: ^class |^import |^from  @ tests/test_daemon_api_e2e.py — See the unit test module structure and helpers before adding tests.
- read_file: src/forgel/sqlite_requirement.py — Check the engine's SQLite requirement message format the scenario asserts.
- search_files: sqlite_requirement|sqlite_version|doctor @ src/forgel/entry.py — Check where the engine enforces the SQLite minimum at start and in doctor.
- read_file: tests/e2e/run_daemon_api_e2e.py — Check the engine environment helper used by the scenario.
- run: ['git', 'show', '--stat', '4b0ded5f'] — Confirm the task's previous commits and files are in history.
- edit_file: environment/build_sqlite.sh — Let the builder use the interpreter that runs the gate when building the local stack.
- edit_file: environment/build_sqlite.sh — Use the chosen Python interpreter for reading the pins.
- edit_file: environment/build_sqlite.sh — Make the local stack build portable across hosts without nproc.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Declare the local end-to-end stack location beside the image stack path.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Add the declared stack build and library resolution used before scenarios run.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Resolve the declared stack library for the local or image stack and keep the missing-capability failure.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Point the refusing runtime at the resolved stack library directory.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Run the declared stack build before the scenarios that need the older library.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=sqlite_version_refusal', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the SQLite refusal scenario on the real host stack now that the older library is present.
- search_files: _doctor_sqlite_line|sqlite_requirement|def _doctor|def doctor @ src/forgel/cli.py — Inspect how the installation diagnostic renders its SQLite line.
- search_files: def _doctor_sqlite_line @ tests/e2e/run_daemon_api_e2e.py — Re-read the current diagnostic line extraction helper.
- run: ['env', 'PYTHONPATH=src', 'DYLD_LIBRARY_PATH=/Users/okalistratov/Documents/sites/metaharness/tmp/forgel-e2e/sqlite-old/lib', 'python3', '-m', 'forgel', 'doctor', '--home', '/tmp/forgel-doctor-probe'] — Inspect the raw diagnostic output under the older library.
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the helper and the fact checks referencing the diagnostic line.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Identify the SQLite diagnostic line by its check name so paths containing sqlite do not shadow it.
- read_file: tests/e2e/run_daemon_api_e2e.py — Review all SQLite refusal facts after the diagnostic fix.
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=sqlite_version_refusal', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Re-run the SQLite refusal scenario after the diagnostic line fix.
- run: ['rm', '-rf', 'tmp/forgel-e2e'] — Clear the local stack cache to exercise the build path from scratch.
- run: ['env', 'FORGEL_E2E_SCENARIOS=sqlite_version_refusal', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python', 'tests/e2e/run_daemon_api_e2e.py'] — Verify the declared command builds the local stack and the refusal scenario passes from a clean stack.
- run: ['env', 'FORGEL_E2E_SCENARIOS=sqlite_version_refusal', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Verify the declared command builds the local stack and the refusal scenario passes from a clean stack.
- run: ['ls', '-la', 'tmp/forgel-e2e/sqlite-old'] — Confirm the local stack was built by the declared command.
- run: ['ls', '-la', 'tmp/forgel-e2e/sqlite-old/lib'] — Confirm the older library and build log are present.
- run: ['head', '-5', 'tmp/forgel-e2e/sqlite-old/build.log'] — Check the recorded build log of the local stack build.
- edit_file: tests/test_daemon_api_e2e.py — Assert the declared local stack location in the stack contract test.
- edit_file: tests/test_daemon_api_e2e.py — Cover the diagnostic line lookup when an earlier path contains sqlite.
- edit_file: tests/test_daemon_api_e2e.py — Add unit coverage for stack lookup, one-time build preparation and ordering before scenarios.
- edit_file: tests/test_image_sqlite.py — Cover the interpreter override the local stack build passes to the shared script.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e', 'tests.test_image_sqlite'] — Run the task unit tests after adding the new stack preparation coverage.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Derive the build log from the local stack root so a patched stack root stays isolated.
- edit_file: tests/e2e/run_daemon_api_e2e.py — Write the build log under the local stack root the build targets.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest', 'tests.test_image_sqlite'] — Verify the corrected stack preparation test and the image SQLite tests.
- edit_file: tests/e2e/README.md — Describe how the declared stack provides the older library on the image and the local host.
- edit_file: environment.yaml — Declare that the stack build prepares the older library for both image and local host.
- edit_file: environment.yaml — Keep the contract comment accurate now that the local stack build fetches the pinned source once.
- run: ['env', 'PYTHONPATH=src', 'python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Confirm the whole declared daemon API end-to-end gate exits 0 in this environment.
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e', 'tests.test_image_sqlite'] — Run the full task unit tests after all changes.
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Verify the repository lint command still passes.
- run: ['python3', '-m', 'unittest', 'tests.test_e2e.DeclaredE2ETest', 'tests.test_e2e_policy', 'tests.test_sqlite_requirement'] — Check the declared contract and SQLite requirement tests still pass after the comment and scenario changes.
