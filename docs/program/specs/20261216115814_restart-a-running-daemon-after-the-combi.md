# Task Spec: Restart a running daemon after the combined client install or update

## Document Information

| Field | Value |
|-------|-------|
| Feature | Restart a running daemon after the combined client install or update |
| Project | — |
| Task | `20261216115814_restart-a-running-daemon-after-the-combi` |
| Plan | `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-16T11:58:14+00:00 |
| Source | Plan `20261216102138_fix-immediate-forgel-code-and-release-au` |
| Author | Forgel requirements writer |

## Research

—

## Overview

When the engine and Forgel Code are installed or updated together while the engine's background worker is already running, that worker keeps executing the engine copy installed before the run, so the freshly installed pair does not take effect and the owner would have to stop or restart the worker by hand. The combined installation must leave a running worker replaced by one started from the engine copy the run settled.

**Outcome:** After a successful combined installation or update, a worker that was running before the run no longer runs and exactly one worker runs from the engine copy now installed, reporting the installed engine version. No worker is started when none was running, a client-only installation leaves a running worker untouched, repeated runs are safe and idempotent, the run's report states the worker outcome together with the installed engine version, and an impossible replacement ends the run as a clear failure instead of a false success.

## Product Intent

The owner's requirement is that installing or updating the engine or the client makes the new code take effect without manual actions: when a worker is already running, the installation itself restarts it on the newly installed version or otherwise replaces the running process with the currently installed copy, so the running process never continues on an older installed copy. In this task the behavior belongs to the combined installation that places the engine and Forgel Code together; the engine's own standalone installation is a separate part of the same split.

## User Experience

The owner runs the usual single installation or update action and stops, starts and reconfigures nothing by hand. The successful report says whether a running worker was replaced on the installed engine version or that no worker was running, together with that engine version. A worker that was running before is no longer serving the older installed engine copy. Running the same installation again is safe and leaves no duplicate worker. An installation that touches only the client does not disturb a running worker. If a running worker cannot be replaced, the run stops with a clear reason and next action instead of claiming the pair is installed.

## Roadmap

—

## Goals

- A combined installation or update takes effect on an already running worker without any manual action.
- No worker continues running an older installed engine copy after a successful run.
- A running worker is replaced from the engine copy the run settled, including a combined run that changes only the client.
- No worker is started when none was running, and a client-only installation leaves a running worker untouched.
- Repeated runs are safe and leave exactly one worker on the installed engine copy.
- The successful report makes the worker outcome and the installed engine version visible, and a failed replacement is reported as a failure with the next action.

## Non-Goals

- Changing the engine's standalone installation or the worker's locking, ownership or liveness behavior.
- Replacing a running worker from the interactive client or from ordinary command execution.
- Starting a worker when none was running before the installation.
- Replacing a running worker during an installation that touches only the client and installs no engine.
- Changing the engine version decision rules or the placement of the client itself.
- Adding a program end-to-end scenario or running the program end-to-end set in this task.
- Installation on Windows.
- Automated verification of any documentation text.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized commands; model access, the sandbox, independent QA, review and release approval stay in the engine. | D-002 |
| — | Documentation is text and is verified by review; automated checks that read documentation text are forbidden. | D-023 |
| — | The owner will not hand-edit configuration or otherwise repair a misbehaving installation by hand; the delivered installation must work as shipped. | D-024 |
| — | The delivered installation must work as shipped, including from a new terminal after installation, without the owner repairing it by hand. | D-027 |
| — | Unit verification belongs to each repository's own gate; the environment contract declares build, setup and end-to-end gates only, and the release audit runs each repository's unit suite once. | D-125 |
| — | When the engine or the client is installed or updated while a worker is already running, the installation itself must restart that worker on the newly installed version or otherwise replace the running process with the currently installed copy, so the new code takes effect without manual actions and the running process never keeps running an older installed copy. | Owner's release request, item 6; plan notes split the worker replacement by repository: the engine's own installation after a newer engine, the combined installation after placing the engine and client pair |

## Functional Requirements

- **FR-1**: When a combined installation run completes successfully and the engine's background worker was running before the run, the worker running after the run is a new process started from the engine copy the run placed, started after the engine and the client were placed, and the worker that was running before is no longer running.
- **FR-2**: The replacement applies whether the engine was newly installed, replaced with a strictly newer version, or kept at its existing version because the offered version was not strictly newer; a combined run that changes only the client still replaces a running worker with the installed engine copy.
- **FR-3**: When no worker is running before a combined installation run, the run starts none and no worker runs after it.
- **FR-4**: An installation run that installs only the client and settles no engine leaves any running worker untouched.
- **FR-5**: Repeated combined installation runs with unchanged inputs and versions are safe and idempotent: each run succeeds, never leaves two workers running, never fails because a worker was already replaced, and leaves exactly one worker on the installed engine version whenever one was running before.
- **FR-6**: A running worker that does not stop when asked is ended forcibly and replaced within a bounded time; the old process is gone and one worker on the installed engine copy remains.
- **FR-7**: When a running worker cannot be ended at all, the run fails, reports the cause and the owner's next action, makes no statement of success, and does not present the pair as installed.
- **FR-8**: When the engine is installed or replaced while a worker is running and the installed engine cannot be used to replace that worker, the run ends as a failure with a clear cause and next action instead of reporting success.
- **FR-9**: A successful combined run reports the worker outcome together with the installed engine version: that a running worker was replaced on the installed engine version, or that no worker was running.
- **FR-10**: The installation acts only on the worker the installed engine identifies as its own; it never terminates an unrelated process and never discards or edits the engine's stored state.
- **FR-11**: Existing installation outcomes remain in force — an absent engine is installed, a strictly newer engine replaces the present one, a not-newer engine is kept, and an engine below the supported minimum is refused — with their exit outcomes and reported engine statements unchanged and no existing verification weakened.

## User Stories

- As the owner updating Forgel and Forgel Code, I want a running worker replaced on the installed engine version by the installation itself, so the new code takes effect without manual steps.
- As the owner running the installation again, I want no duplicate workers and no failure, so repeated updates remain safe.
- As the owner with no worker running, I want the installation to leave it that way, so it does not start background work I did not ask for.
- As the owner installing only the client, I want a running worker left untouched, so changing the client does not disturb engine work.
- As the owner whose worker cannot be replaced, I want a clear failure and the next action instead of a false success, so I know the older installed copy is still in play.

## Acceptance Criteria

- **AC-1**: With a worker running from an older engine copy and the run placing a strictly newer engine, the run succeeds, the previously running worker is gone, exactly one worker runs, and it reports the newly installed engine version. Judged by the repository's test gate.
- **AC-2**: With no engine installed but a worker still running from an earlier engine copy, the run that installs the engine leaves a worker started from the installed engine copy and removes the earlier one. Judged by the repository's test gate.
- **AC-3**: With the engine kept at its existing version and a worker already running, the run that changes only the client leaves a new worker on the same installed engine copy and the previous worker is gone. Judged by the repository's test gate.
- **AC-4**: With a running worker that ignores a polite stop request, the run still ends successfully with the old process gone and one worker on the installed engine copy within the run's bounded time. Judged by the repository's test gate.
- **AC-5**: With a running worker that cannot be ended at all, the run exits as a failure, names the cause and the next action, and states no success. Judged by the repository's test gate.
- **AC-6**: When no worker was running before the run, the run succeeds and no worker runs after it. Judged by the repository's test gate.
- **AC-7**: An installation run that changes only the client, with a worker running, leaves that worker and the installed engine unchanged. Judged by the repository's test gate.
- **AC-8**: Two identical combined runs with a worker running both succeed, no duplicate worker remains after either, and exactly one worker on the installed engine version runs after both. Judged by the repository's test gate.
- **AC-9**: A successful combined run states the worker outcome for both cases — a running worker replaced on the installed engine version, and no worker running — together with the installed engine version. Judged by the repository's test gate.
- **AC-10**: When a worker was running and the engine placed by the run cannot replace it, the run fails with a clear cause and next action and states no success. Judged by the repository's test gate.
- **AC-11**: Existing installation scenarios — absent engine, strictly newer engine, kept engine, and refusal below the supported minimum — keep their exit outcomes and their reported engine statements, and no existing assertion is removed or weakened. Judged by the repository's test gate.
- **AC-12**: Review confirms the installation affects only the worker the installed engine identifies as its own, changes no unrelated process or engine data, and needs no manual step from the owner. Judged by review.

## Work Packages

### 1. A running worker is replaced by the installed engine copy
- When a combined installation run completes successfully and the engine's background worker was running before the run, the worker running after the run is a new process started from the engine copy the run placed, started after the engine and the client were placed, and the worker that was running before is no longer running.
- The replacement applies whether the engine was newly installed, replaced with a strictly newer version, or kept at its existing version because the offered version was not strictly newer; a combined run that changes only the client still replaces a running worker with the installed engine copy.
- When the engine is installed or replaced while a worker is running and the installed engine cannot be used to replace that worker, the run ends as a failure with a clear cause and next action instead of reporting success.
- With a worker running from an older engine copy and the run placing a strictly newer engine, the run succeeds, the previously running worker is gone, exactly one worker runs, and it reports the newly installed engine version. Judged by the repository's test gate.
- With no engine installed but a worker still running from an earlier engine copy, the run that installs the engine leaves a worker started from the installed engine copy and removes the earlier one. Judged by the repository's test gate.
- With the engine kept at its existing version and a worker already running, the run that changes only the client leaves a new worker on the same installed engine copy and the previous worker is gone. Judged by the repository's test gate.

### 2. Ending an unresponsive worker within a bound and reporting an impossible replacement
- A running worker that does not stop when asked is ended forcibly and replaced within a bounded time; the old process is gone and one worker on the installed engine copy remains.
- When a running worker cannot be ended at all, the run fails, reports the cause and the owner's next action, makes no statement of success, and does not present the pair as installed.
- With a running worker that ignores a polite stop request, the run still ends successfully with the old process gone and one worker on the installed engine copy within the run's bounded time. Judged by the repository's test gate.
- With a running worker that cannot be ended at all, the run exits as a failure, names the cause and the next action, and states no success. Judged by the repository's test gate.

### 3. No worker started, client-only untouched, repeated runs safe
- When no worker is running before a combined installation run, the run starts none and no worker runs after it.
- An installation run that installs only the client and settles no engine leaves any running worker untouched.
- Repeated combined installation runs with unchanged inputs and versions are safe and idempotent: each run succeeds, never leaves two workers running, never fails because a worker was already replaced, and leaves exactly one worker on the installed engine version whenever one was running before.
- When no worker was running before the run, the run succeeds and no worker runs after it. Judged by the repository's test gate.
- An installation run that changes only the client, with a worker running, leaves that worker and the installed engine unchanged. Judged by the repository's test gate.
- Two identical combined runs with a worker running both succeed, no duplicate worker remains after either, and exactly one worker on the installed engine version runs after both. Judged by the repository's test gate.

### 4. Visible worker outcome, strict working scope and unchanged installation outcomes
- A successful combined run reports the worker outcome together with the installed engine version: that a running worker was replaced on the installed engine version, or that no worker was running.
- The installation acts only on the worker the installed engine identifies as its own; it never terminates an unrelated process and never discards or edits the engine's stored state.
- Existing installation outcomes remain in force — an absent engine is installed, a strictly newer engine replaces the present one, a not-newer engine is kept, and an engine below the supported minimum is refused — with their exit outcomes and reported engine statements unchanged and no existing verification weakened.
- A successful combined run states the worker outcome for both cases — a running worker replaced on the installed engine version, and no worker running — together with the installed engine version. Judged by the repository's test gate.
- When a worker was running and the engine placed by the run cannot replace it, the run fails with a clear cause and next action and states no success. Judged by the repository's test gate.
- Existing installation scenarios — absent engine, strictly newer engine, kept engine, and refusal below the supported minimum — keep their exit outcomes and their reported engine statements, and no existing assertion is removed or weakened. Judged by the repository's test gate.
- Review confirms the installation affects only the worker the installed engine identifies as its own, changes no unrelated process or engine data, and needs no manual step from the owner. Judged by review.

## End-to-end Scope

—

## Scope Boundaries

- The combined installation that places the client and settles the engine, and the worker state it leaves behind.
- Replacing a worker that was already running with one started from the engine copy the run settled.
- Ending a running worker that resists a polite stop, within a bounded time.
- Leaving a running worker untouched when only the client is installed.
- Leaving no worker behind when none was running before.
- Safe and idempotent repeated runs with a single remaining worker.
- Reporting the worker outcome and the installed engine version in a successful run.
- Failing clearly when the required replacement cannot be completed.
- Changing the engine's standalone installation or the worker's locking, ownership or liveness behavior.
- Replacing a running worker from the interactive client or from ordinary command execution.
- Starting a worker when none was running before the installation.
- Replacing a running worker during an installation that touches only the client and installs no engine.
- Changing the engine version decision rules or the placement of the client itself.
- Adding a program end-to-end scenario or running the program end-to-end set in this task.
- Installation on Windows.
- Automated verification of any documentation text.

## Risks

- If the installed engine cannot report or replace its running worker, the replacement cannot be completed from this task's side, and the installation must still fail clearly.
- A worker whose liveness or identity state is stale or changes while the installation runs could be misjudged, leaving an old worker running or causing an unnecessary replacement.
- Replacing the worker on every combined run may interrupt work in progress, which may cause retries or lost work.
- If the owner intended a client-only installation to replace a running worker as well, excluding that mode here is a scope gap that needs an explicit owner decision.
- Forcibly ending a worker depends on correctly identifying the engine's own worker, and a wrong identification could terminate an unrelated process.
- If the engine's own installation and the combined installation both replace the worker, their ordering could leave two workers or a failed run unless the single-worker outcome is enforced.
- No program end-to-end scenario exercises this installation path, so release-level end-to-end verification does not independently prove the behavior.

## Open Questions

- None.

## Assumptions

- The installed engine can start a worker when none is running, end a running worker, and report whether a worker runs and which engine copy it runs.
- The worker is a per-user engine component, and the client is not itself a worker, so changing only the client leaves no worker code to take effect.
- A combined installation is the default run that places the client and settles the engine; a client-only installation places the client and settles no engine.
- The installed engine version is the version the engine in place reports, and the existing numeric ordering that ignores a leading marker and trailing zero components decides whether an offered engine is strictly newer.
- The engine's own installation may already attempt an equivalent replacement; the combined installation must still guarantee the required outcome and remain idempotent when both act.
- Restarting a running worker may interrupt work in progress; the owner's requirement is replacement of the old installed copy, so interruption is accepted.
- If the installed engine cannot report or replace its running worker, the combined installation cannot complete the replacement, and that gap belongs to engine-side work outside this task.

## Related Documents

- README.md

## Revision History

- 1.0.0 — Initial specification for replacing a running engine worker after a combined installation or update of the engine and client.
- 1.1.0 — Grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria and removed implementation detail from every behavioral field.
