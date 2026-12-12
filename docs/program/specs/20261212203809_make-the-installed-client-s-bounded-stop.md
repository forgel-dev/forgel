# Task Spec: Make the installed client's bounded stop reliable

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the installed client's bounded stop reliable |
| Project | — |
| Task | `20261212203809_make-the-installed-client-s-bounded-stop` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-12T20:39:05+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

An installation of the Forgel Code client ends by proving that a newly started session can find the client it just installed, and that proof step is not reliably bounded. When the session it probes will not stop on an ordinary request, or when that session leaves no usable trace of what it started, the installation either runs past the limit it declares or ends in a failure that names the wrong cause. So an installation may never finish, or may report a missing trace as if the owner's system were at fault.

**Outcome:** An installation always ends inside the limit it declares, stops everything the proof step started even when that session refuses an ordinary stop, decides the outcome from its own measurement of how long the step took rather than from a trace the step may never have written, and reports what really happened — including a successful stop. The client repository's own check suite is green on two consecutive runs in the same environment.

## Product Intent

The owner installs Forgel Code with one command and expects the delivered installation to work as shipped, without hand repair. An installation that can hang, or that fails for a reason the owner cannot act on, breaks that promise and holds back every later step of the client rework release.

## User Experience

The owner runs the installation. Whether the newly started session answers at once, answers slowly, or will not stop at all, the run ends for the owner inside the declared limit, says what it changed, where the client was placed and what to do next, and leaves no stray process and no leftover working area behind. When the new session does find the installed client, the run says so and succeeds instead of failing over a trace that was never written.

## Roadmap

—

## Goals

- An installation always ends inside the limit it declares, whatever the probed session does.
- Everything the proof step started is stopped on every outcome, including when the session refuses an ordinary stop.
- A missing trace of the running session never prevents the stop and never fails the installation.
- The outcome of the step follows the installation's own measurement of its duration.
- A successful installation says it succeeded; a failed one names the real cause and the next step.
- The client repository's own check suite is green twice in a row.

## Non-Goals

- Changing what the installation installs, where it places it, or which published version it takes.
- Changing the engine part of the combined installation or the rules that decide which engine version is acceptable.
- Changing the client's terminal interface, its screen regions, its question surface, its project modes or its command entry.
- Changing how releases are prepared, audited, versioned or published.
- Adding any automated check that reads documentation text.
- Removing, skipping or weakening any existing check in order to pass.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The owner will not hand-edit configuration or otherwise repair a misbehaving installation by hand; the delivered installation must work as shipped. | D-024 — owner message 'Я НЕ БУДУ НИЧЕГО ДОПИСЫВАТЬ ЭТО НЕПРАВИЛЬНО СРАБОТАВШИЙ УСТАНОВЩИК — НУЖНО ЕГО ЧИНИТЬ' |
| — | The installation must work as shipped from a new terminal after installing, again without hand repair. | D-027 |
| — | Automated checks that read documentation text are forbidden; correctness of documentation is judged by reading it. | D-023 |
| — | The client is a thin interface over the engine's commands and depends on nothing inside the engine. | D-002, D-004 |

## Functional Requirements

- **FR-1**: The installation stops everything the proof step started, including a session that will not stop on an ordinary request and anything that session left running, on every outcome of the step.
- **FR-2**: The installation can always tell what it must stop from the way it began the step; a session that leaves no usable trace, an unusable trace or a trace naming a session already ended never prevents that stop and never fails the installation.
- **FR-3**: When the declared limit elapses, the step is ended in a way the session cannot refuse, and the run is reported as a failure that names the limit and what the new session failed to show.
- **FR-4**: When the step answers inside the declared limit, the installation keeps that answer's own outcome and still stops whatever the step left running.
- **FR-5**: The outcome of the step follows the installation's own measurement of how long the step took; a limit recorded inside the run but never confirmed by that measurement is never read as proof that the step stayed inside it.
- **FR-6**: A successful installation reports that a newly started login session finds the installed client, together with the engine version in place and how it was obtained.
- **FR-7**: A failed installation reports the change it made, where the client was placed and the next step the owner can take, for a session that found the wrong thing, for a session that answered unsuccessfully and for a session that reached the limit.
- **FR-8**: On every outcome — success, unsuccessful answer, elapsed limit and missing trace — the installation leaves no working area of the step and no process it started behind.
- **FR-9**: The client repository's own check suite completes with every check passing on two consecutive runs in the same environment.

## User Stories

- As the owner, I want the installation to end inside its declared limit even when the session it probes will not stop, so that installing never hangs on my machine.
- As the owner, I want everything the proof step started to be stopped, so that no stray process survives into my next session.
- As the owner, I want a successful installation to say it succeeded instead of failing over a trace that was never written, so that I do not chase a fault that is not mine.
- As the owner, I want a failed installation to name the real cause and the next step, so that I can act without reading code.
- As a maintainer, I want the repository's own check suite green twice in a row, so that I know the fix did not merely move the failure.

## Acceptance Criteria

- **AC-1**: An installation whose probed session never answers and will not stop on an ordinary request ends inside the declared limit, fails with a report naming that limit, and leaves neither the session nor anything it started running.
- **AC-2**: An installation whose probed session will not stop on an ordinary request but answers inside the limit ends inside the limit, keeps that answer's own outcome, and leaves nothing the step started running.
- **AC-3**: An installation whose probed session leaves no usable trace of what it started still stops everything it started and ends on that session's real outcome, never failing for want of the trace.
- **AC-4**: No process started by the step survives the run on the passing path or on any failing path, and no working area created for the step remains.
- **AC-5**: A step that runs past the declared limit but ends on its own before any internal limit is confirmed is reported as a failure naming the limit, and the same holds when the step ends exactly at the limit and well past it.
- **AC-6**: A step that finishes inside the declared limit keeps its own outcome, including an unsuccessful one, and is never reported as having reached the limit.
- **AC-7**: A successful installation reports that a newly started login session finds the installed client, together with the engine version in place.
- **AC-8**: A failed installation reports the change it made, where the client was placed and the next step, for a session that found the wrong thing, for a session that answered unsuccessfully and for a session that reached the limit.
- **AC-9**: The client repository's own check suite passes with every check green on one run and again on the immediately following run in the same environment.

## Work Packages

### 1. A stop that cannot be refused and never depends on a trace
- The installation stops everything the proof step started, including a session that will not stop on an ordinary request and anything that session left running, on every outcome of the step.
- The installation can always tell what it must stop from the way it began the step; a session that leaves no usable trace, an unusable trace or a trace naming a session already ended never prevents that stop and never fails the installation.
- When the declared limit elapses, the step is ended in a way the session cannot refuse, and the run is reported as a failure that names the limit and what the new session failed to show.
- On every outcome — success, unsuccessful answer, elapsed limit and missing trace — the installation leaves no working area of the step and no process it started behind.
- An installation whose probed session never answers and will not stop on an ordinary request ends inside the declared limit, fails with a report naming that limit, and leaves neither the session nor anything it started running.
- An installation whose probed session will not stop on an ordinary request but answers inside the limit ends inside the limit, keeps that answer's own outcome, and leaves nothing the step started running.
- An installation whose probed session leaves no usable trace of what it started still stops everything it started and ends on that session's real outcome, never failing for want of the trace.
- No process started by the step survives the run on the passing path or on any failing path, and no working area created for the step remains.

### 2. An outcome drawn from the installation's own measurement
- When the step answers inside the declared limit, the installation keeps that answer's own outcome and still stops whatever the step left running.
- The outcome of the step follows the installation's own measurement of how long the step took; a limit recorded inside the run but never confirmed by that measurement is never read as proof that the step stayed inside it.
- A step that runs past the declared limit but ends on its own before any internal limit is confirmed is reported as a failure naming the limit, and the same holds when the step ends exactly at the limit and well past it.
- A step that finishes inside the declared limit keeps its own outcome, including an unsuccessful one, and is never reported as having reached the limit.

### 3. Honest reporting of success and of failure
- A successful installation reports that a newly started login session finds the installed client, together with the engine version in place and how it was obtained.
- A failed installation reports the change it made, where the client was placed and the next step the owner can take, for a session that found the wrong thing, for a session that answered unsuccessfully and for a session that reached the limit.
- A successful installation reports that a newly started login session finds the installed client, together with the engine version in place.
- A failed installation reports the change it made, where the client was placed and the next step, for a session that found the wrong thing, for a session that answered unsuccessfully and for a session that reached the limit.

### 4. The client's own check suite green twice in a row
- The client repository's own check suite completes with every check passing on two consecutive runs in the same environment.
- The client repository's own check suite passes with every check green on one run and again on the immediately following run in the same environment.

## End-to-end Scope

—

## Scope Boundaries

- The bounded proof step the installation runs after placing the client and updating the start-up configuration.
- Stopping everything that step started, including a session that refuses an ordinary stop and anything it left running.
- Deciding the outcome from the installation's own measurement of how long the step took.
- Reporting, on the passing and failing paths, what the new session found, what the run changed, where the client was placed and the next step.
- Leaving no working area and no running process behind on any outcome.
- The client repository's own check suite passing twice in a row in one environment.
- Changing what the installation installs, where it places it, or which published version it takes.
- Changing the engine part of the combined installation or the rules that decide which engine version is acceptable.
- Changing the client's terminal interface, its screen regions, its question surface, its project modes or its command entry.
- Changing how releases are prepared, audited, versioned or published.
- Adding any automated check that reads documentation text.
- Removing, skipping or weakening any existing check in order to pass.

## Risks

- Ending a session that refuses an ordinary stop may not be possible in the same way on every system, so the guarantee could hold only where that forced ending is available.
- Something the session detached from itself may still escape the stop, leaving the 'nothing outlives the step' expectation unmet on the failing path.
- The outcome decision could quietly drift back to trusting a limit recorded inside the run instead of the installation's own measurement.
- The two-consecutive-runs expectation can flake if the environment is not reproducible, which would look like a product failure.
- A stricter stop lengthens every installation run and may conflict with earlier installation behaviour that assumed the present ordering.
- Failure reporting could grow into a broader diagnostic message and change the installation's user-visible behaviour beyond this defect.
- This guarantee covers only the session probe; the other installation steps keep their present boundedness and could still run long.

## Open Questions

- None.

## Assumptions

- The declared limit is the one the installation already declares for this step, with its shipped default when the owner configures none.
- The running session the defect refers to is the one the installation starts to prove a new login session finds the installed client, not a separately launched interactive client.
- Stopping a session that refuses an ordinary request covers both the session and anything it started, not the session alone.
- Anything the session started remains the session's responsibility even if it detached from the session's own grouping.
- The two consecutive runs happen in one environment inside this verification, not on a freshly provisioned machine.
- Earlier installation behaviour — where the client is placed, which published version is taken, which start-up configuration is edited, the repeated run and the removal — stays as delivered except where this bounded stop requires otherwise.
- The proof step runs the real installation the owner runs, so the repository's own checks exercise the real program rather than a stand-in.

## Related Documents

- FORGEL.md
- AGENTS.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for the bounded-stop reliability task in the client repository.
- 1.1.0 — rewritten without implementation detail and grouped into cohesive work packages.
- 1.2.0 — work packages given titles; remaining implementation wording removed.
