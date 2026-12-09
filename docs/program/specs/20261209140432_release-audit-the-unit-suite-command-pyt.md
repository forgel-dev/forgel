# Task Spec: Release audit: the unit suite command 'python3 -m unittest discover -s tests' exited 1: l-code\

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: the unit suite command 'python3 -m unittest discover -s tests' exited 1: l-code\ |
| Project | — |
| Task | `20261209140432_release-audit-the-unit-suite-command-pyt` |
| Plan | `` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-09T14:24:00+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The project's own automated checks are red: checks that judge whether a freshly installed command can be reached by its name from a newly started terminal session fail, and their failure output shows a session that never read the start-up settings the installation wrote — it saw no search path and resolved nothing. Because the judged session does not read what the installation changed, the verdict cannot distinguish a correct installation from a broken one, and the checks stay red whatever the installation actually does. Until that judging is faithful, the delivered installation cannot be proven and its release cannot be judged.

**Outcome:** The project's own automated checks complete with no failures and no errors. Whether a freshly installed command is reachable by its name in a newly started terminal session is judged by a session that starts the way the user's own new session starts and reads the settings such a session reads; the check passes when the installation puts the command on the search path of new sessions, and fails with concrete evidence — which start-up setting was changed, which block was added, what the new session resolved — when it does not. No pre-existing check is removed, skipped or weakened, and the real-terminal verification of the installed client keeps every behaviour it covers today.

## Product Intent

The owner installs with one action and never repairs configuration by hand: the delivered installation must work as shipped, including from a newly started terminal session. A check that cannot tell a working installation from a broken one proves nothing and is itself a defect, because it hides which of the two the product actually is.

## User Experience

The owner installs once, opens a new terminal and runs the installed command by its name without editing any start-up settings. When something is wrong, the installation says plainly which start-up setting it changed, which block it added and what a new session resolved, instead of claiming success or failing with an unexplained message. The project's own checks reflect that reality: a correct installation is reported as passing and a genuinely unreachable one as failing.

## Roadmap

—

## Goals

- Restore the project's own automated checks to a clean result with no failures and no errors
- Judge reachability of a freshly installed command from a newly started terminal session faithfully, by the settings such a session really reads
- Keep the installation's diagnostics — setting changed, block added, what the new session resolved — as the evidence behind every verdict
- Preserve all existing coverage and the real-terminal verification of the installed client

## Non-Goals

- Changing how the engine installs itself
- Changing how the client side installs itself
- Changing, narrowing or replacing the real-terminal verification of the installed client
- Making the owner repair start-up settings by hand
- Adding any automated check that reads a documentation file

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The owner will not hand-edit configuration or otherwise repair a misbehaving installer by hand; the delivered installation must work as shipped. | User decision log, D-024 |
| — | The delivered installation must work as shipped, including from a new terminal after install, and a stable installed copy is required rather than running from a development checkout. | User decision log, D-027 |
| — | Verification on stubs or simulated input does not count for the real terminal behaviour; the real client's terminal handling must be exercised. | User decision log, D-020 |
| — | Checks that read documentation text are forbidden by the project's process; correctness of documentation is judged by reading it. | User decision log, D-023 |

## Functional Requirements

- **FR-1**: When a check judges whether a freshly installed command can be reached by its name from a newly started terminal session, the session it uses starts the way the user's own new session starts and reads the same start-up settings such a session reads.
- **FR-2**: A session that does not read the start-up settings the installation wrote never decides a reachability verdict, for or against an installation.
- **FR-3**: When the installation makes the installed command reachable by its name in a newly started session, the check passes and the installed version is reported.
- **FR-4**: When the installation leaves the installed command unreachable by its name in a newly started session, the installation ends unsuccessfully, reports no version, and names the start-up setting it changed, the block it added there and what the new session resolved.
- **FR-5**: The project's own automated checks complete with no failures and no errors, including every check that judges the reachability of a freshly installed command.
- **FR-6**: No check that existed before this change is removed, skipped, weakened or made unconditional.
- **FR-7**: The real-terminal verification of the installed client keeps covering every behaviour it covers today, with none removed, weakened or replaced by a stand-in session.

## User Stories

- As the owner, I want the installation to make the installed command findable in a new terminal so that I never edit start-up settings myself.
- As the owner, I want the project's own checks to tell a working installation from a broken one so that a red result means a real defect and a green one means the product works.
- As the owner, I want a failed installation to name the setting it changed, the block it added and what a new session resolved so that the failure is diagnosable without guesswork.

## Acceptance Criteria

- **AC-1**: A freshly installed command is found by its name in a newly started session of the kind the user actually starts, and the verdict comes from a session that reads the settings such a session reads.
- **AC-2**: No reachability verdict — passing or failing — is produced by a session that ignores the start-up settings the installation wrote.
- **AC-3**: For an installation that makes the command reachable by its name, the check passes and the installed version is reported.
- **AC-4**: For an installation that leaves the command unreachable by its name, the check fails and its evidence names the start-up setting changed, the block added and what the new session resolved.
- **AC-5**: The project's own automated checks complete with no failures and no errors.
- **AC-6**: The change set removes, skips or weakens no pre-existing check.
- **AC-7**: The real-terminal verification of the installed client still declares and exercises its full set of named behaviours.

## Work Packages

### 1. Faithful judging of reachability from a newly started session
- When a check judges whether a freshly installed command can be reached by its name from a newly started terminal session, the session it uses starts the way the user's own new session starts and reads the same start-up settings such a session reads.
- A session that does not read the start-up settings the installation wrote never decides a reachability verdict, for or against an installation.
- A freshly installed command is found by its name in a newly started session of the kind the user actually starts, and the verdict comes from a session that reads the settings such a session reads.
- No reachability verdict — passing or failing — is produced by a session that ignores the start-up settings the installation wrote.

### 2. Evidence behind every reachability verdict
- When the installation makes the installed command reachable by its name in a newly started session, the check passes and the installed version is reported.
- When the installation leaves the installed command unreachable by its name in a newly started session, the installation ends unsuccessfully, reports no version, and names the start-up setting it changed, the block it added there and what the new session resolved.
- For an installation that makes the command reachable by its name, the check passes and the installed version is reported.
- For an installation that leaves the command unreachable by its name, the check fails and its evidence names the start-up setting changed, the block added and what the new session resolved.

### 3. Clean result with all existing coverage preserved
- The project's own automated checks complete with no failures and no errors, including every check that judges the reachability of a freshly installed command.
- No check that existed before this change is removed, skipped, weakened or made unconditional.
- The project's own automated checks complete with no failures and no errors.
- The change set removes, skips or weakens no pre-existing check.

### 4. Installed client's real-terminal surface unchanged
- The real-terminal verification of the installed client keeps covering every behaviour it covers today, with none removed, weakened or replaced by a stand-in session.
- The real-terminal verification of the installed client still declares and exercises its full set of named behaviours.

## End-to-end Scope

—

## Scope Boundaries

- Faithful judging of the reachability of a freshly installed command from a newly started terminal session
- Keeping the installation's diagnostics — the setting changed, the block added, what the new session resolved — as the evidence behind every verdict
- Keeping each such check isolated from the invoking user's own start-up settings and repeatable
- Restoring the project's own checks to a clean result while preserving the coverage that already existed
- Changing how the engine installs itself
- Changing how the client side installs itself
- Changing, narrowing or replacing the real-terminal verification of the installed client
- Making the owner repair start-up settings by hand
- Adding any automated check that reads a documentation file

## Risks

- The genuine defect may sit in the client side's installation, which this work cannot change; faithful judging may then expose a real failure this work cannot repair, leaving the checks red and the gap open.
- A judged session that is not fully isolated can pick up the invoking user's own settings, making verdicts depend on the environment rather than on the installation.
- A session that starts like the user's own is slower and the checks are already long; a session that never answers must be reported as a failure, never as a pass.
- Replacing a stand-in session with a faithful one can flip a verdict in either direction; the difference must be shown by the verdicts themselves rather than assumed.
- A remedy that shifts the burden onto the owner repairing start-up settings would contradict the recorded decision that the delivered installation must work as shipped.
- The previously failing checks could be made green by weakening them, leaving the checks honest-looking while the product stays unproven.

## Open Questions

- None.

## Assumptions

- The failing checks exercise a freshly installed command supplied by the same product's client side; this work corrects how reachability is judged, not how the client side installs.
- The kind of session to judge is taken from the user's actual terminal session rather than from a setting that may be unset when the installation is delivered through a pipe.
- Different terminal shells read different start-up settings, so judging follows the kind of session the user starts and the setting that kind reads first.
- The real-terminal verification already proves the installed client runs and behaves on a real terminal, so this work neither duplicates nor extends it.
- Each such check runs against a private, disposable environment so the invoking user's own settings cannot influence the verdict.
- A session that starts the way the user's own session does may be slower than the stand-in it replaces, and that cost is accepted.

## Related Documents

- docs/install.md
- FORGEL.md
- AGENTS.md
- environment.yaml
- tests/e2e/README.md

## Revision History

- 1.0.0 — initial specification written from the release audit gap: the checks exited with failures while judging whether a freshly installed command is reachable by name from a newly started terminal session.
- 1.1.0 — split into cohesive work packages of at most four acceptance criteria each, and removed shell names, file references and other implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — gave every work package an explicit title and kept the requirements and acceptance consistent with the faithful-judging, evidence, clean-suite and unchanged-real-terminal outcomes.
