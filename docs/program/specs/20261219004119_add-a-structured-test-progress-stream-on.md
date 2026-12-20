# Task Spec: Add a structured test-progress stream, one test wrapper and the adapter-first process rule

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add a structured test-progress stream, one test wrapper and the adapter-first process rule |
| Project | — |
| Task | `20261219004119_add-a-structured-test-progress-stream-on` |
| Plan | `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-19T00:41:19+00:00 |
| Source | Plan `20261218232316_daemon-api-contract-in-the-engine-and-re` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Tests are started differently on every stage of the work — inside a task, by quality assurance, by the release audit, by end-to-end verification — and their progress is invisible while they run. There is no uniform, machine-readable account of which test started, which finished, with what status and how long it took, so long runs look idle, an accumulated buffer hides progress until the end, and the runtime's liveness judgement has nothing live to act on. There is also no single launch path and no process rule that tells a role how a new test environment must be brought onto one, so every environment needs ad-hoc glue.

**Outcome:** Any test run on any stage — inside a task, in quality assurance, in the release audit and in end-to-end verification — is started through one wrapper and reports progress as a real-time stream of structured events: which test started, which finished, its status and its duration, closed by a summary. The live progress reaches the runtime's liveness judgement while the run is still going. The binding process rule — a test environment is set up by first creating an adapter to that wrapper, progress is exposed as it happens without accumulated buffering, and no ready-made presets are offered — is part of the shared process rules every role receives and is stated in the project's written process documentation. Forgel's own test environment has its adapter and is switched to the wrapper without changing what its tests verify.

## Product Intent

The owner refactored how clients and the runtime observe work: the release that builds the documented daemon API contract gained, by the owner's replan, the requirement that test progress is tracked as structured events in real time and that the test environment is set up through one wrapper with an adapter-first rule, so the runtime and its liveness judgement always see live progress instead of a silent test run.

## User Experience

The owner watches a long verification run and sees it move: each test announces itself as it starts and finishes, with its status, instead of a frozen screen until the end. When a run genuinely stalls, the liveness judgement acts on the last real progress it received rather than on silence. Anyone bringing a new test environment into the project follows one clear rule — build the adapter first, stream progress as it happens, no ready-made presets — and the project's own suite already runs that way.

## Roadmap

—

## Goals

- Every test run on every stage reports progress as a real-time stream of structured events.
- One wrapper is the only way tests are started, and live progress reaches the runtime's liveness judgement while the run proceeds.
- The adapter-first, unbuffered-progress, no-presets rule is part of the shared process rules every role receives and is stated in the project's written process documentation.
- Forgel's own test environment has its adapter and runs through the wrapper without changing what its tests verify.

## Non-Goals

- A catalogue of ready-made per-environment adapters or presets for other test frameworks.
- Changes to what the project's tests verify, or removal or weakening of any existing test.
- Changes to how the liveness judgement itself decides; only its input gains the live progress.
- The documented daemon API contract, the software development kit, the interactive client and the legacy bot removal that share this release.
- Any new external service, message broker or network call for reporting test progress.
- Changes to the declared end-to-end scenarios or to their outcomes.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Automated tests that read documentation files are forbidden; correctness of documentation is established by review of the text. | docs/program/decisions.md, D-123 |
| — | e2e rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and release audit: every scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or related groups with a reset cost proportionate to the goal. | docs/program/decisions.md, D-122 |
| — | No hard limit or retry counter that interrupts the development loop may be introduced. | docs/program/decisions.md, D-085 |
| — | Any test on any stage — inside a task, in quality assurance, in the audit and in end-to-end verification — runs only through one internal test-progress tracking format emitting structured real-time events (which test started or finished, status, duration) suitable for handing to liveness monitoring; the test environment is set up adapter-first, streaming progress as it happens without accumulated buffering, with no presets, and Forgel's own test environment is adapted and reconfigured accordingly. | Owner's replan message for the release 'Daemon API contract in the engine and removal of the legacy Telegram bot', items 1–4 |

## Functional Requirements

- **FR-1**: Every test run started through the single test wrapper yields a real-time stream of structured progress events: one when each test starts and one when it finishes, each carrying the identity of the test, its outcome status and its duration, closed by a summary with the counts of passed, failed and skipped tests and the overall outcome.
- **FR-2**: Events are available while the run is still in progress: entries for tests that have already finished appear before the run ends, including for long runs.
- **FR-3**: The same event shape is produced whichever test environment was wrapped, so a consumer needs no knowledge of the source environment; a run whose environment reports each test and a run whose environment reports only an overall result both produce a complete, well-formed sequence.
- **FR-4**: Abnormal runs are reported as they are: an interrupted, timed-out or failing run carries its real non-success status in the stream, and a run that collected no tests is reported as not successful.
- **FR-5**: One test wrapper exists and is the only way tests are started on every stage — inside a task, in quality assurance, in the release audit and in end-to-end verification — and no stage starts tests another way.
- **FR-6**: While a wrapped run is in progress its live progress reaches the runtime's liveness judgement, so liveness is decided from progress as it happens rather than from a summary at the end.
- **FR-7**: The wrapper's own outcome reflects the wrapped run faithfully: success only when every test passed; non-success when any test failed, when no test was collected or when the run was aborted; a timed-out or cancelled run ends as terminated, with everything it started ended and nothing left running.
- **FR-8**: A wrapped run leaves no temporary residue, and repeated runs in one session do not affect each other's outcome.
- **FR-9**: The shared process rules delivered to every role state that a test environment is brought onto the single wrapper by first creating an adapter from that environment's own reporting to the structured progress events, that tests are run so progress is exposed as it happens without accumulated buffering, and that no ready-made per-environment presets are offered — when no ready test environment exists, a task is created to build one in the required form.
- **FR-10**: That rule reaches every role that plans, writes requirements, implements, verifies, reviews or audits work — planner, requirements writer, coder, quality check, reviewer, release audit and controlling agent — through the same shared process rules that carry the other binding rules.
- **FR-11**: The rule is stated as general process state: it names no test environment, tool, example or incident.
- **FR-12**: The project's written instructions for agents and for prompts state the same rule as the shared process rules carry.
- **FR-13**: The project's own test environment has an adapter to the single wrapper and is switched to it, so the project's unit suite and its end-to-end runs emit progress for each test — which test started, its status, its duration — as it happens through the wrapper.
- **FR-14**: Switching leaves what the project's tests verify unchanged: the same tests run, none is removed, skipped or weakened, and the outcome of the project's verification is the same apart from the new progress reporting.
- **FR-15**: The project's gates that run tests keep their behaviour through the wrapper, and an end-to-end run still resets state between scenarios and keeps a deterministic outcome.
- **FR-16**: For the project's own test environment the adapter comes first in its setup and is the single place where that environment's output is translated into the structured progress events.

## User Stories

- As the owner, I want a long verification run to show its progress as each test starts and finishes, so that I can tell a slow run from a stuck one.
- As the runtime's liveness judgement, I want live test progress while the run proceeds, so that liveness is decided from real progress instead of silence.
- As a role that sets up a test environment, I want one clear rule — build the adapter first, stream progress as it happens, offer no presets — so that every new environment reaches the same wrapper the same way.
- As a reviewer, I want the written rule judged by reading it, so that documentation stays text rather than a subject of automated checks.

## Acceptance Criteria

- **AC-1**: Observable by the repository's test gate: a run containing several tests yields a start entry and a finish entry for each test carrying its identity, outcome status and duration, plus a closing summary with passed, failed and skipped counts and the overall outcome.
- **AC-2**: Observable by the repository's test gate: for a run whose tests complete at different moments, entries for tests already finished are available before the run ends.
- **AC-3**: Observable by the repository's test gate: runs from two different wrapped environments yield streams of the same shape, and an environment reporting only its overall result still yields a start entry, a finish entry and its real status.
- **AC-4**: Observable by the repository's test gate: an interrupted run, a run that collected no tests and a failing run each report their real non-success status in the stream.
- **AC-5**: Judged by review of the change together with the repository's test gate: every stage that runs tests — task work, quality assurance, release audit and end-to-end verification — reaches tests through the single wrapper, and none starts tests directly.
- **AC-6**: Observable by the repository's test gate: while wrapped tests run, progress reaches the runtime's liveness judgement before the run ends.
- **AC-7**: Observable by the repository's test gate: a failing wrapped run, a run that collected no tests, a timeout and a cancellation each yield a non-success outcome, and a timeout or cancellation leaves nothing it started running and no temporary residue.
- **AC-8**: Observable by the repository's test gate: repeated wrapped runs in one session give independent outcomes and leave no temporary residue.
- **AC-9**: Observable by the repository's test gate: the shared process rules delivered to each listed role carry the adapter-first rule, the real-time unbuffered-progress rule and the no-presets rule.
- **AC-10**: Judged by review of the text only: the project's written instructions for agents and for prompts state that same rule.
- **AC-11**: Judged by review of the text only: the delivered rule names no test environment, tool, example or incident.
- **AC-12**: Observable by the repository's test gate and by review of an observed run: the project's own suite — unit and end-to-end — reports start, finish, status and duration for each test while it runs through the wrapper.
- **AC-13**: Judged by review of the change together with the repository's test gate: the project's tests are the same set as before and their outcome is unchanged, with nothing removed, skipped or weakened.
- **AC-14**: Judged by the declared end-to-end run: an end-to-end scenario started through the wrapper still resets its state between scenarios and keeps a deterministic outcome.
- **AC-15**: Judged by review: the adapter for the project's own test environment is the first step of that environment's setup and the single place translating that environment's output into the structured progress events.

## Work Packages

### 1. Structured, real-time test progress events
- Every test run started through the single test wrapper yields a real-time stream of structured progress events: one when each test starts and one when it finishes, each carrying the identity of the test, its outcome status and its duration, closed by a summary with the counts of passed, failed and skipped tests and the overall outcome.
- Events are available while the run is still in progress: entries for tests that have already finished appear before the run ends, including for long runs.
- The same event shape is produced whichever test environment was wrapped, so a consumer needs no knowledge of the source environment; a run whose environment reports each test and a run whose environment reports only an overall result both produce a complete, well-formed sequence.
- Abnormal runs are reported as they are: an interrupted, timed-out or failing run carries its real non-success status in the stream, and a run that collected no tests is reported as not successful.
- Observable by the repository's test gate: a run containing several tests yields a start entry and a finish entry for each test carrying its identity, outcome status and duration, plus a closing summary with passed, failed and skipped counts and the overall outcome.
- Observable by the repository's test gate: for a run whose tests complete at different moments, entries for tests already finished are available before the run ends.
- Observable by the repository's test gate: runs from two different wrapped environments yield streams of the same shape, and an environment reporting only its overall result still yields a start entry, a finish entry and its real status.
- Observable by the repository's test gate: an interrupted run, a run that collected no tests and a failing run each report their real non-success status in the stream.

### 2. One launch path and live progress hand-off
- One test wrapper exists and is the only way tests are started on every stage — inside a task, in quality assurance, in the release audit and in end-to-end verification — and no stage starts tests another way.
- While a wrapped run is in progress its live progress reaches the runtime's liveness judgement, so liveness is decided from progress as it happens rather than from a summary at the end.
- The wrapper's own outcome reflects the wrapped run faithfully: success only when every test passed; non-success when any test failed, when no test was collected or when the run was aborted; a timed-out or cancelled run ends as terminated, with everything it started ended and nothing left running.
- A wrapped run leaves no temporary residue, and repeated runs in one session do not affect each other's outcome.
- Judged by review of the change together with the repository's test gate: every stage that runs tests — task work, quality assurance, release audit and end-to-end verification — reaches tests through the single wrapper, and none starts tests directly.
- Observable by the repository's test gate: while wrapped tests run, progress reaches the runtime's liveness judgement before the run ends.
- Observable by the repository's test gate: a failing wrapped run, a run that collected no tests, a timeout and a cancellation each yield a non-success outcome, and a timeout or cancellation leaves nothing it started running and no temporary residue.
- Observable by the repository's test gate: repeated wrapped runs in one session give independent outcomes and leave no temporary residue.

### 3. Adapter-first process rules delivered to every role
- The shared process rules delivered to every role state that a test environment is brought onto the single wrapper by first creating an adapter from that environment's own reporting to the structured progress events, that tests are run so progress is exposed as it happens without accumulated buffering, and that no ready-made per-environment presets are offered — when no ready test environment exists, a task is created to build one in the required form.
- That rule reaches every role that plans, writes requirements, implements, verifies, reviews or audits work — planner, requirements writer, coder, quality check, reviewer, release audit and controlling agent — through the same shared process rules that carry the other binding rules.
- The rule is stated as general process state: it names no test environment, tool, example or incident.
- The project's written instructions for agents and for prompts state the same rule as the shared process rules carry.
- Observable by the repository's test gate: the shared process rules delivered to each listed role carry the adapter-first rule, the real-time unbuffered-progress rule and the no-presets rule.
- Judged by review of the text only: the project's written instructions for agents and for prompts state that same rule.
- Judged by review of the text only: the delivered rule names no test environment, tool, example or incident.

### 4. Forgel's own test environment on the wrapper
- The project's own test environment has an adapter to the single wrapper and is switched to it, so the project's unit suite and its end-to-end runs emit progress for each test — which test started, its status, its duration — as it happens through the wrapper.
- Switching leaves what the project's tests verify unchanged: the same tests run, none is removed, skipped or weakened, and the outcome of the project's verification is the same apart from the new progress reporting.
- The project's gates that run tests keep their behaviour through the wrapper, and an end-to-end run still resets state between scenarios and keeps a deterministic outcome.
- For the project's own test environment the adapter comes first in its setup and is the single place where that environment's output is translated into the structured progress events.
- Observable by the repository's test gate and by review of an observed run: the project's own suite — unit and end-to-end — reports start, finish, status and duration for each test while it runs through the wrapper.
- Judged by review of the change together with the repository's test gate: the project's tests are the same set as before and their outcome is unchanged, with nothing removed, skipped or weakened.
- Judged by the declared end-to-end run: an end-to-end scenario started through the wrapper still resets its state between scenarios and keeps a deterministic outcome.
- Judged by review: the adapter for the project's own test environment is the first step of that environment's setup and the single place translating that environment's output into the structured progress events.

## End-to-end Scope

—

## Scope Boundaries

- A structured, real-time test-progress event stream produced for every wrapped test run.
- One test wrapper as the only way tests are started on every stage: task implementation, quality assurance, release audit and end-to-end verification.
- Live progress reaching the runtime's liveness judgement while the wrapped run is still in progress.
- The adapter-first, unbuffered-progress, no-presets rule placed in the shared process rules delivered to every role and stated in the project's written process documentation.
- An adapter for Forgel's own test environment and switching that environment to the wrapper.
- Automated tests covering the event format, the wrapper, the live hand-off and the shared process rules.
- A catalogue of ready-made per-environment adapters or presets for other test frameworks.
- Changes to what the project's tests verify, or removal or weakening of any existing test.
- Changes to how the liveness judgement itself decides; only its input gains the live progress.
- The documented daemon API contract, the software development kit, the interactive client and the legacy bot removal that share this release.
- Any new external service, message broker or network call for reporting test progress.
- Changes to the declared end-to-end scenarios or to their outcomes.

## Risks

- Wrong propagation of the wrapped run's status, or buffering of its progress, would turn a green run red or a red run falsely green.
- The hand-off could accumulate events and release them only when the run ends, defeating its purpose while still passing a naive check.
- A timeout on legitimately long end-to-end runs could end them and be read as a product failure.
- The delivered rule could be written with a named environment or an example, which the project's prompt rules reject.
- Stages may still start tests outside the wrapper, since enforcement rests on the gates and review rather than on a hard block.
- The change overlaps with other in-flight changes to how the product reports work, so conflicting progress reporting could require reconciliation.

## Open Questions

- None.

## Assumptions

- Progress is consumed within the product by the runtime's liveness monitoring; the wrapper is part of what is installed and no new service or process is added.
- Where progress is surfaced for a given environment — its own progress output or a growing progress record — is left to the developer, as long as it is available while the run proceeds and is not an accumulated buffer released at the end.
- Live progress reaching the liveness judgement means the events are available to that judgement during the run; how the judgement itself decides is unchanged.
- The adapter for the project's own environment wraps the existing test runners' own reporting rather than replacing the test framework, so the set of tests stays the same.
- No presets means no catalogue of per-framework adapters ships: the deliverable is the process rule plus one real adapter for the project's own environment.
- Roles already receive every binding rule through the shared process rules; placing the rule there is what delivers it to the listed roles.
- The declared end-to-end scenarios are unchanged; this change alters how tests are started rather than a user-visible scenario, so it is proven by the project's own tests and by the release audit's full declared end-to-end set.

## Related Documents

- FORGEL.md
- AGENTS.md
- docs/liveness.md
- docs/prompts.md
- docs/agent-context.md
- PLAN.md

## Revision History

- 1.0.0 — 2026-12-18 — Initial specification.
- 1.1.0 — 2026-12-18 — Grouped requirements and acceptance into four work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions; documentation correctness stated as review-only.
- 1.2.0 — 2026-12-18 — Work packages carry titles as required by the validators.
- 1.3.0 — 2026-12-18 — Removed remaining implementation detail from constraints and the other descriptive fields.
