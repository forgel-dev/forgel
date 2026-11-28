<!-- forgel:cancelled -->

> **Cancelled.** This task was cancelled. The runtime does not accept this requirements document for work.

# Task Spec: Release audit: The combined installer invokes `"$ENGINE_INSTALLER" --source ... --available-ver

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The combined installer invokes `"$ENGINE_INSTALLER" --source ... --available-ver |
| Project | — |
| Task | `20261128085012_release-audit-the-combined-installer-inv` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-28T09:51:12+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Overview

The combined Forgel Code installation settles the engine phase by driving an engine installation route the engine does not provide: a separately distributed engine installation command, called with options this project invented, and expected to be found on the user's machine before the run starts. The engine instead publishes its own installer together with its source, which can report which version a configured engine source would provide without installing anything and can then install exactly that version. A clean default run therefore fails in the engine phase and cannot leave the promised working client-and-engine pair, and the user documentation repeats the same unavailable route.

**Outcome:** The combined installation obtains and installs the engine through the engine's own published installer and its own published configuration. A clean default run with no options and nothing pre-installed for the engine completes and leaves a working client with an engine at or above the client's declared minimum. The decision rules stay as documented: an absent engine is installed when the provided version is supported, a present engine at or above the minimum is kept unless the provided version is strictly newer, and a strictly newer version replaces it; a version equal to or older than the one in place is never installed. Every successful run states the engine version left in place and how it was obtained; every failure names the declared minimum, the version found or offered and the next user action, including the route that installs the client alone. That client-alone route keeps touching no engine, and user documentation describes the engine installation route as the engine actually publishes it.

## Product Intent

Forgel and Forgel Code install and run as one working pair: one documented installation action leaves a working client with an engine it supports, with no second program to find, install or version-match, and with an actionable message instead of a bare not-found error when a supported engine cannot be obtained.

## User Experience

A user performs the one documented installation action and, with its default configuration only, ends up with a working client and a supported engine, plus a line naming the engine version and whether it was installed, kept or replaced. Performing the same action again replaces the client and leaves an equal or newer engine untouched, so an existing newer engine is never taken backwards. A user whose engine source cannot supply a supported engine sees a failure that names the required minimum, the version found or offered and what to do next, including the route that installs the client alone, instead of a message about a missing executable.

## Roadmap

—

## Goals

- A clean default combined installation leaves a working client and an engine at or above the client's declared minimum, using only the engine's own published installer.
- No part of the combined installation depends on an engine installation command or engine installation options the engine does not provide.
- The engine version decision rules and their reporting stay as documented: installed, kept, replaced, or a named failure with the minimum, the versions and the next user action.
- User documentation and the delivered behavior agree on how the engine is obtained.

## Non-Goals

- Changing anything in the engine's own project, its installer, its published modes or its configuration inputs
- Publishing a separately distributed engine installation command from this project
- Changing the client installation itself: install location, launcher, shell-profile block, fresh-shell verification, update and removal behavior
- Changing the client's startup behaviour or the value of its declared minimum supported engine version
- Assigning, promising or rewriting any release version or tag
- Adding new user-facing options, flags or configuration beyond what already exists
- Making the client call the model, read project files or run checks

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-002: The client is a thin UI over the engine's parameterized commands; model access, the sandbox, independent QA, review and release approval stay in the engine. | User decision log, 2026-11-16 18:31 |
| — | D-004: The client's working name is Forgel Code, installed as a Python distribution under the Pareto 20/80 scope, importing nothing from the engine. | User decision log, 2026-11-16 18:34 |
| — | D-006: The work happens in order — machine-readable engine commands first, then the client repository, then removal of the replaced chat mode from the engine. | User decision log, 2026-11-16 18:34 |
| — | D-007: The single free-text engine entry point is the engine's say command; every client-facing operation is a parameterized command with an optional single JSON object on standard output, and the active project is an engine-side session. | User decision log, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: A default combined installation, run with no options and with nothing pre-installed for the engine, completes successfully and leaves a working client together with an engine at or above the client's declared minimum, without the user locating, installing or naming any engine installer.
- **FR-2**: The engine phase obtains the engine from the engine's own installer: it first asks that installer, installing nothing, which version the configured engine source would provide, then asks the same installer to provide exactly that version, using the engine installer's own published configuration rather than options this project invents.
- **FR-3**: The engine installer is obtained from the same configured engine source the engine comes from — from a local copy of the engine source when one is configured, and from the configured remote source at the release to be installed otherwise — so no engine installer has to be present beforehand.
- **FR-4**: When no engine installer can be obtained from the configured engine source, the run ends unsuccessfully with a message naming the cause and the next user action, and never reports the engine as a missing executable.
- **FR-5**: The version of an engine already in place is read from that engine itself; an engine that cannot be run, or a version that cannot be read or ordered, never counts as satisfying the declared minimum.
- **FR-6**: The engine left in place after a successful run always satisfies the declared minimum supported engine version: an absent engine is installed when the version the source provides is supported, a present engine at or above the minimum is kept unchanged when the provided version is not strictly newer, and a strictly newer provided version replaces it; a version equal to or older than the one in place is never installed.
- **FR-7**: Running the same documented default installation again leaves exactly one client installation and the same engine in place, and requests no engine installation for the version already present.
- **FR-8**: A successful run states the engine version left in place and how it was obtained: installed, kept, or replaced together with the version it replaced.
- **FR-9**: A failed engine phase makes the whole run unsuccessful, names the declared minimum supported engine version, the engine version found or offered and the next user action — including the route that installs the client alone — and gives no indication that an engine was installed, kept or replaced.
- **FR-10**: The route that installs the client alone queries no engine source, requests no engine installation, changes no engine, leaves any engine present exactly as it was, and says so in its output.
- **FR-11**: User documentation describes the engine installation route exactly as the engine publishes it and describes how the combined installation delegates to it; no user-facing document names an engine installation route the engine does not provide.

## User Stories

- As a new user, I want the one documented installation action to leave me a working client and a supported engine, so that I can use the product without hunting for a second installer.
- As a user with no engine installed, I want the combined installation to obtain a supported engine through the engine's own installer, so that the pair always matches.
- As a user whose engine source cannot supply a supported engine, I want a failure that names the required minimum, the version found or offered and what I can do next, so that I am not left with a bare executable-not-found error.
- As a user returning to update, I want the same action to replace the client and to leave an equal or newer engine untouched, so that updating never takes my engine backwards.
- As a user who already supplies the engine myself, I want a route that installs the client alone and touches no engine, so that my engine setup is never disturbed.
- As a reader of the documentation, I want the engine installation route described as the engine actually publishes it, so that I do not follow instructions that cannot work.

## Acceptance Criteria

- **AC-1**: A default combined installation performed with no options and with nothing pre-installed for the engine completes successfully, and the client it leaves carries out an engine-backed operation successfully against the engine it left in place.
- **AC-2**: The engine version a run installs equals the version reported for the configured engine source before anything was installed; the reporting step by itself installs nothing, and a run that installs makes exactly one installation request.
- **AC-3**: Configuring a local copy of the engine source as the engine source installs both the client and an engine from it, and the installed engine version matches the version reported for that source.
- **AC-4**: A run whose configured engine source supplies no engine installer ends unsuccessfully with a message naming the cause and the next user action, and that message does not describe the engine executable as missing.
- **AC-5**: With no engine in place and a supported version provided by the configured engine source, that version ends up installed and the client accepts the engine.
- **AC-6**: With an engine in place at or above the declared minimum and not older than the provided version, the engine is left unchanged and no engine installation is requested.
- **AC-7**: With a provided version strictly newer than the engine in place, that version replaces the present engine; a provided version equal to or older than the one in place never replaces it; and an engine already in place that cannot report an orderable version is replaced by a supported version the source provides.
- **AC-8**: A second identical default run requests no engine installation, leaves the same engine version in place, and leaves exactly one client installation.
- **AC-9**: Success output names the engine version in place and whether it was installed, kept or replaced, naming the replaced version when one was replaced.
- **AC-10**: Each of these ends the run unsuccessfully, reports the declared minimum, the version found or offered and the next user action including the route that installs the client alone, and gives no indication that an engine was installed, kept or replaced: a provided version below the minimum with no suitable engine present; an engine in place below the minimum; a version that cannot be ordered with no supported engine; an unreadable engine source; and a failing engine installation.
- **AC-11**: A run that installs the client alone requests no engine query and no engine installation, leaves an engine present beforehand exactly as it was, and states in its output that the engine was left alone.
- **AC-12**: Review of the user documentation confirms that the engine installation route is described as the engine publishes it and that no documented engine installation route is one the engine does not provide.

## Work Packages

### 1. Default combined installation reaches the engine through the engine's own installer
- A default combined installation, run with no options and with nothing pre-installed for the engine, completes successfully and leaves a working client together with an engine at or above the client's declared minimum, without the user locating, installing or naming any engine installer.
- The engine phase obtains the engine from the engine's own installer: it first asks that installer, installing nothing, which version the configured engine source would provide, then asks the same installer to provide exactly that version, using the engine installer's own published configuration rather than options this project invents.
- The engine installer is obtained from the same configured engine source the engine comes from — from a local copy of the engine source when one is configured, and from the configured remote source at the release to be installed otherwise — so no engine installer has to be present beforehand.
- When no engine installer can be obtained from the configured engine source, the run ends unsuccessfully with a message naming the cause and the next user action, and never reports the engine as a missing executable.
- A default combined installation performed with no options and with nothing pre-installed for the engine completes successfully, and the client it leaves carries out an engine-backed operation successfully against the engine it left in place.
- The engine version a run installs equals the version reported for the configured engine source before anything was installed; the reporting step by itself installs nothing, and a run that installs makes exactly one installation request.
- Configuring a local copy of the engine source as the engine source installs both the client and an engine from it, and the installed engine version matches the version reported for that source.
- A run whose configured engine source supplies no engine installer ends unsuccessfully with a message naming the cause and the next user action, and that message does not describe the engine executable as missing.

### 2. Version decision rules keep the engine at or above the declared minimum
- The version of an engine already in place is read from that engine itself; an engine that cannot be run, or a version that cannot be read or ordered, never counts as satisfying the declared minimum.
- The engine left in place after a successful run always satisfies the declared minimum supported engine version: an absent engine is installed when the version the source provides is supported, a present engine at or above the minimum is kept unchanged when the provided version is not strictly newer, and a strictly newer provided version replaces it; a version equal to or older than the one in place is never installed.
- With no engine in place and a supported version provided by the configured engine source, that version ends up installed and the client accepts the engine.
- With an engine in place at or above the declared minimum and not older than the provided version, the engine is left unchanged and no engine installation is requested.
- With a provided version strictly newer than the engine in place, that version replaces the present engine; a provided version equal to or older than the one in place never replaces it; and an engine already in place that cannot report an orderable version is replaced by a supported version the source provides.
- A second identical default run requests no engine installation, leaves the same engine version in place, and leaves exactly one client installation.

### 3. Repeat runs, outcome reporting and the client-alone route
- Running the same documented default installation again leaves exactly one client installation and the same engine in place, and requests no engine installation for the version already present.
- A successful run states the engine version left in place and how it was obtained: installed, kept, or replaced together with the version it replaced.
- A failed engine phase makes the whole run unsuccessful, names the declared minimum supported engine version, the engine version found or offered and the next user action — including the route that installs the client alone — and gives no indication that an engine was installed, kept or replaced.
- The route that installs the client alone queries no engine source, requests no engine installation, changes no engine, leaves any engine present exactly as it was, and says so in its output.
- Success output names the engine version in place and whether it was installed, kept or replaced, naming the replaced version when one was replaced.
- Each of these ends the run unsuccessfully, reports the declared minimum, the version found or offered and the next user action including the route that installs the client alone, and gives no indication that an engine was installed, kept or replaced: a provided version below the minimum with no suitable engine present; an engine in place below the minimum; a version that cannot be ordered with no supported engine; an unreadable engine source; and a failing engine installation.
- A run that installs the client alone requests no engine query and no engine installation, leaves an engine present beforehand exactly as it was, and states in its output that the engine was left alone.

### 4. User documentation matches the engine's published installation route
- User documentation describes the engine installation route exactly as the engine publishes it and describes how the combined installation delegates to it; no user-facing document names an engine installation route the engine does not provide.
- Review of the user documentation confirms that the engine installation route is described as the engine publishes it and that no documented engine installation route is one the engine does not provide.

## Scope Boundaries

- The engine phase of the combined installation: obtaining and driving the engine's own published installer rather than a separately distributed engine installation command
- Passing the engine source and the target release through the engine installer's own published configuration instead of invented options
- Obtaining the engine installer from the same configured engine source the engine comes from, including a local copy of the engine source
- Reading the version of an engine already in place from that engine itself
- The engine version decision rules: install when absent, keep when not strictly newer, replace when strictly newer, never order an unorderable version as supported
- Success and failure reporting for the engine phase, including the declared minimum, the versions involved and the next user action
- Idempotency of repeated default installations with respect to the engine
- The client-alone installation route continuing to query and change no engine
- User documentation describing the engine installation route and the combined installation's delegation as the engine publishes them
- Changing anything in the engine's own project, its installer, its published modes or its configuration inputs
- Publishing a separately distributed engine installation command from this project
- Changing the client installation itself: install location, launcher, shell-profile block, fresh-shell verification, update and removal behavior
- Changing the client's startup behaviour or the value of its declared minimum supported engine version
- Assigning, promising or rewriting any release version or tag
- Adding new user-facing options, flags or configuration beyond what already exists
- Making the client call the model, read project files or run checks

## Risks

- The engine installer lives outside this project, so its contract is proven here only when a local copy of the engine source is available to the work; otherwise the contract rests on the engine's published documentation and on review.
- Obtaining the engine installer from a remote source adds a step that can fail or be blocked; if that failure is not reported as a named cause with a next action, the run regresses to the opaque failure this task removes.
- Existing verification encodes the rejected route — a separately distributed engine installation command with invented options — so leaving any of it in place keeps the wrong route enforced and lets the defect return.
- Replacing the engine phase without updating the user documentation leaves users instructed to follow an engine installation route the engine does not provide.
- Obtaining a newer engine installer from the source mid-installation can make the version that was reported and the version actually installed diverge, so the reported pair may not be the installed pair.
- A default run that must reach a remote source for both the client and the engine can appear slow or hang; an unbounded or unexplained wait looks like the failure this task is meant to remove.

## Open Questions

- None.

## Assumptions

- The engine publishes its installer together with its source, and that installer accepts both a local copy of the engine source and a remote channel, so the combined installation can reach it from either kind of configured engine source.
- The engine installer's reporting and installation behaviors read the same source and release configuration, so reporting a target and then installing that same target is the engine's supported sequence.
- For a remote engine source the installer is obtainable at the release that is to be installed, and when no release is configured the source's latest stable release governs both the installer and the engine version.
- The declared minimum supported engine version and the client's startup compatibility check keep the values they already have; this task changes only how the engine is obtained and reported during installation.
- The client-alone route stays available as the documented escape for a user whose engine is supplied by other means.

## Related Documents

- README.md
- CHANGELOG.md
- releases/0.2.0/release.md
- releases/0.2.0/plan.md

## Revision History

- 1: Initial specification for the release audit finding that the combined installation settles the engine phase through an engine installation command and options the engine does not provide.
- 2: Requirements and acceptance split into cohesive work packages with integer indices; every command, path, tool name and configuration name removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; acceptance restated as observable outcomes with no test command and no automated check, the documentation package verified by review only.
- 3: Each work package carries a title and names its requirement and acceptance indices as integers; the client-only option name replaced by a behavior description everywhere.
- 4: Constraints no longer describe version-control or task-completion steps; only functional constraints remain.
