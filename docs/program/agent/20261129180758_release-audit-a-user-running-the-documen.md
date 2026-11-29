# Agent Run: Release audit: A user running the documented default installation must end up with a working cl

- Task: `20261129180758_release-audit-a-user-running-the-documen`
- Status: `done`
- Repository: `code`
- Steps: 82
- Finished: 2026-11-29T19:11:38+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The record lives in docs/engine-contract.md and is derived from the engine's published install documentation and its own installer at github.com/forgel-dev/forgel.
- Permitted version-report forms: guaranteed is one JSON object with ok true and a top-level major.minor.patch string; tolerated are one leading v/V, omitted or added trailing zero components, and the object among other output lines; nested or non-numeric values carry no usable version.
- The combined installation now also reads an engine in place at the engine's published entry point (FORGEL_BIN_DIR, default ~/.local/bin) when the current session does not resolve forgel by name.
- The present engine is read before the engine source so a source failure can still name the version found.
- The stand-in engine and inline test fakes were corrected to the permitted report form; the previously assumed nested form is now asserted only as a refused form.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 82
- Estimated input tokens (all calls): 6876233
- Provider input/output tokens: 9853644 / 75393
- Provider cache hit/miss tokens: 9739776 / 113868
- Estimated prompt at the end: 114137 tokens
- State: not needed

## Specification (`docs/program/specs/20261129180758_release-audit-a-user-running-the-documen.md`)

# Task Spec: Release audit: A user running the documented default installation must end up with a working cl

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: A user running the documented default installation must end up with a working cl |
| Project | — |
| Task | `20261129180758_release-audit-a-user-running-the-documen` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-29T18:39:36+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Overview

The documented default installation promises that one action leaves a working client paired with a supported engine. That promise is only as good as the client's knowledge of the engine's published side: how the engine's own installation is obtained and asked which version it would provide, and which forms of an installed engine's version report are permitted. Today that knowledge exists only as a hand-maintained imitation of the engine, so an imitation that differs from the engine the project actually publishes satisfies every behavioural exercise while a real user's installation fails. The client also assumes exactly one shape for the engine's version report, so a report carrying its version in another permitted form is refused even though a supported engine is present.

**Outcome:** The project carries one recorded statement of every engine interface the client relies on, derived from the engine side the project publishes and reviewed as such. The installation and startup behaviour of the client is correct for every form that record permits and gives the documented actionable refusal for everything else. A user therefore either ends with a working client-and-engine pair or is told exactly what is wrong and what to do — never a bare missing-executable or unreadable-answer error.

## Product Intent

One documented installation action leaves a working client and a supported engine, with a clear actionable message instead of a bare missing-executable error.

## User Experience

A user who runs the documented default installation ends with a working client and a supported engine, or with a message naming the required minimum supported engine version, the version found or offered, and the action available to them. Asking the client about itself works with no engine present. A user whose engine is missing, unreadable, unconfirmed or too old is never shown a bare not-found error.

## Roadmap

—

## Goals

- One documented action leaves a working client together with a supported engine, or an actionable failure.
- The engine interfaces the client depends on are stated once, from the engine side the project publishes, instead of being duplicated in a substitute engine.
- A missing, unreadable, unconfirmed or too-old engine produces the documented actionable message rather than a bare missing-executable error.

## Non-Goals

- Changing the engine's own installer, its version report or its command surface.
- Changing the declared minimum supported engine version.
- Adding engine capabilities the client does not already use.
- Making the client import the engine, read project files or run checks itself.
- Changing the client installation's profile handling, fresh-shell verification, uninstall path or client-alone route.
- Publishing, versioning or releasing either program.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin interface over the engine's parameterized operations; it does not call the model, read project files or run checks itself, and model access, the sandbox, review and release approval stay in the engine. | D-002, User, 2026-11-16 18:31 |
| — | The base parameterized command line stays in the engine and the separate client replaces the interactive chat mode. | D-003, User, 2026-11-16 18:31 |
| — | The client's working name is Forgel Code; it is a Python client, follows a Pareto 20/80 scope and imports nothing from the engine. | D-004, User accepted the proposal, 2026-11-16 18:34 |
| — | The single free-text engine entry point remains the one free-text operation, every client-facing operation is a parameterized command with an optional single machine-readable object on standard output, and the active project is an engine-side session. | D-007, User accepted the proposal, 2026-11-16 18:34 |

## Functional Requirements

- **FR-1**: [Engine recognition and refusal] The client reads the installed engine's version from every version-report form the project permits, and a leading version marker or trailing zero components do not change the version it reads.
- **FR-2**: [Engine recognition and refusal] An engine whose version report cannot be read, carries no usable version, or names a version below the declared minimum is refused, and the message names the declared minimum, the version found when one was found, and the upgrade action available to the user.
- **FR-3**: [Engine recognition and refusal] A missing engine produces a message that names the declared minimum, states that the engine could not be started, and points at the installation action that supplies a supported engine; no bare not-found error is shown.
- **FR-4**: [Engine recognition and refusal] Asking the client about itself succeeds with no engine present and reports the client's own version together with the declared minimum supported engine version.
- **FR-5**: [One-action installation] The documented default installation is a single action that leaves both the client and a supported engine in place, and the engine version it learns and installs is the released engine the configured engine source publishes; an unreleased engine is never offered or installed.
- **FR-6**: [One-action installation] The action learns which engine version the configured source would provide without installing anything and reads the version of an engine already in place, then decides: an absent engine is installed when the offered version satisfies the declared minimum, a present engine that satisfies the minimum is kept when the offered version is not strictly newer, a strictly newer offered version replaces it in place, and a version equal to or older than the one in place is never installed.
- **FR-7**: [One-action installation] When the engine source cannot be read, no offered version can be determined, or the offered version is below the declared minimum while no suitable engine is present, the action ends as a failure that names the declared minimum, the version found or offered, and the next action available; it never reports the pair as installed.
- **FR-8**: [One-action installation] A successful action states the engine version left in place and how it was obtained — installed, kept or replaced; the engine left in place always satisfies the declared minimum; the route that installs the client alone neither queries nor changes any engine.
- **FR-9**: [Recorded engine contract] The project records, in one place, every engine interface the client depends on: how the engine's own installation is obtained, how it is asked which version it would install, which forms of the installed engine's version report are permitted, and how the engine is identified when started; the record is derived from the engine side the project publishes and states which forms are guaranteed and which are not.
- **FR-10**: [Recorded engine contract] Every part of the client, and any substitute engine used to exercise the client without a real one, expresses only what that record states; no engine interface or further report form is asserted anywhere else, and a previously assumed form that the record does not permit is removed.

## User Stories

- As a first-time user, I want the documented installation to leave both a working client and a supported engine, so that I do not have to find, install and version-match a second program.
- As a user whose engine is missing, unreadable or too old, I want a message that names the required minimum, the version found and what to do next, so that I can fix the situation without guessing.
- As a maintainer, I want one reviewed statement of the engine interfaces the client relies on, so that a divergence from the published engine is one visible change instead of a silent failure for users.

## Acceptance Criteria

- **AC-1**: [Engine recognition and refusal] With an engine present that reports its version in each form the recorded statement permits, an engine-backed operation succeeds and the engine is accepted at startup; a leading version marker or trailing zero components do not change the outcome.
- **AC-2**: [Engine recognition and refusal] An engine whose report cannot be read, carries no usable version, or names a version below the declared minimum makes an engine-backed operation fail, and both the human-readable and the machine-readable answer name the declared minimum, the version found, and the upgrade action.
- **AC-3**: [Engine recognition and refusal] With no engine present, an engine-backed operation fails with a message naming the declared minimum and the installation action that supplies a supported engine, and no bare not-found text appears in either answer.
- **AC-4**: [Engine recognition and refusal] With no engine present, asking the client about itself succeeds and reports the client's own version together with the declared minimum supported engine version.
- **AC-5**: [One-action installation] With no engine present and an offered version at or above the declared minimum, the action leaves a supported engine in place and reports that version and that it was installed.
- **AC-6**: [One-action installation] With a present supported engine and an offered version equal to or older than it, the action leaves that engine as it was and reports it as kept; with a strictly newer offered version the action replaces it and reports it as replaced.
- **AC-7**: [One-action installation] When the engine source cannot be read, no offered version can be determined, or the offered version is below the declared minimum with no suitable engine present, the action ends as a failure naming the declared minimum, the version found or offered, and the next action, and states nothing that presents the pair as installed.
- **AC-8**: [Recorded engine contract] Confirmed by review: the recorded statement exists in one place, covers each engine interface the client depends on, states which report forms are guaranteed and which are not, and is derived from the engine side the project publishes rather than from the client's own assumptions.
- **AC-9**: [Recorded engine contract] Confirmed by review: no engine interface or report form beyond the recorded statement is asserted anywhere in the client or in the substitute engine, and any previously assumed form the record does not permit has been removed.

## Work Packages

### 1. Engine recognition and actionable refusal at startup
- [Engine recognition and refusal] The client reads the installed engine's version from every version-report form the project permits, and a leading version marker or trailing zero components do not change the version it reads.
- [Engine recognition and refusal] An engine whose version report cannot be read, carries no usable version, or names a version below the declared minimum is refused, and the message names the declared minimum, the version found when one was found, and the upgrade action available to the user.
- [Engine recognition and refusal] A missing engine produces a message that names the declared minimum, states that the engine could not be started, and points at the installation action that supplies a supported engine; no bare not-found error is shown.
- [Engine recognition and refusal] Asking the client about itself succeeds with no engine present and reports the client's own version together with the declared minimum supported engine version.
- [Engine recognition and refusal] With an engine present that reports its version in each form the recorded statement permits, an engine-backed operation succeeds and the engine is accepted at startup; a leading version marker or trailing zero components do not change the outcome.
- [Engine recognition and refusal] An engine whose report cannot be read, carries no usable version, or names a version below the declared minimum makes an engine-backed operation fail, and both the human-readable and the machine-readable answer name the declared minimum, the version found, and the upgrade action.
- [Engine recognition and refusal] With no engine present, an engine-backed operation fails with a message naming the declared minimum and the installation action that supplies a supported engine, and no bare not-found text appears in either answer.
- [Engine recognition and refusal] With no engine present, asking the client about itself succeeds and reports the client's own version together with the declared minimum supported engine version.

### 2. One documented action leaves a supported pair, or an actionable failure
- [One-action installation] The documented default installation is a single action that leaves both the client and a supported engine in place, and the engine version it learns and installs is the released engine the configured engine source publishes; an unreleased engine is never offered or installed.
- [One-action installation] The action learns which engine version the configured source would provide without installing anything and reads the version of an engine already in place, then decides: an absent engine is installed when the offered version satisfies the declared minimum, a present engine that satisfies the minimum is kept when the offered version is not strictly newer, a strictly newer offered version replaces it in place, and a version equal to or older than the one in place is never installed.
- [One-action installation] When the engine source cannot be read, no offered version can be determined, or the offered version is below the declared minimum while no suitable engine is present, the action ends as a failure that names the declared minimum, the version found or offered, and the next action available; it never reports the pair as installed.
- [One-action installation] A successful action states the engine version left in place and how it was obtained — installed, kept or replaced; the engine left in place always satisfies the declared minimum; the route that installs the client alone neither queries nor changes any engine.
- [One-action installation] With no engine present and an offered version at or above the declared minimum, the action leaves a supported engine in place and reports that version and that it was installed.
- [One-action installation] With a present supported engine and an offered version equal to or older than it, the action leaves that engine as it was and reports it as kept; with a strictly newer offered version the action replaces it and reports it as replaced.
- [One-action installation] When the engine source cannot be read, no offered version can be determined, or the offered version is below the declared minimum with no suitable engine present, the action ends as a failure naming the declared minimum, the version found or offered, and the next action, and states nothing that presents the pair as installed.

### 3. One recorded engine contract that everything else expresses
- [Recorded engine contract] The project records, in one place, every engine interface the client depends on: how the engine's own installation is obtained, how it is asked which version it would install, which forms of the installed engine's version report are permitted, and how the engine is identified when started; the record is derived from the engine side the project publishes and states which forms are guaranteed and which are not.
- [Recorded engine contract] Every part of the client, and any substitute engine used to exercise the client without a real one, expresses only what that record states; no engine interface or further report form is asserted anywhere else, and a previously assumed form that the record does not permit is removed.
- [Recorded engine contract] Confirmed by review: the recorded statement exists in one place, covers each engine interface the client depends on, states which report forms are guaranteed and which are not, and is derived from the engine side the project publishes rather than from the client's own assumptions.
- [Recorded engine contract] Confirmed by review: no engine interface or report form beyond the recorded statement is asserted anywhere in the client or in the substitute engine, and any previously assumed form the record does not permit has been removed.

## Scope Boundaries

- One recorded statement of every engine interface the client depends on, derived from the engine side the project publishes.
- Accepting every form of an installed engine's version report that the recorded statement permits, and refusing the rest.
- The actionable refusal, human-readable and machine-readable, for a missing, unreadable, unconfirmed or too-old engine at startup.
- The combined installation decision: learn the offered engine version without installing, decide, install only when the decision calls for it, and report the outcome.
- The actionable failure of the combined installation when the engine source cannot be read, no offered version can be determined, or the offered version is below the declared minimum with no suitable engine in place.
- Bringing the project's existing behavioural exercises and its substitute engine in line with the recorded statement and with these behaviours.
- Changing the engine's own installer, its version report or its command surface.
- Changing the declared minimum supported engine version.
- Adding engine capabilities the client does not already use.
- Making the client import the engine, read project files or run checks itself.
- Changing the client installation's profile handling, fresh-shell verification, uninstall path or client-alone route.
- Publishing, versioning or releasing either program.

## Risks

- The engine's authoritative published interfaces are not reachable from the client side, so the recorded statement may still be written from the client's understanding; the original divergence would then not be closed and could recur.
- Permitting more than one version-report form risks accepting an answer that names a version unrelated to the engine actually installed, weakening the guarantee.
- The client cannot exercise the engine's real installation itself, so a divergence outside the recorded forms still surfaces only for a real user.
- The one-action installation depends on the engine source publishing released source that carries its own installation; if it publishes development state only, the action cannot work for any user.
- A reviewer without knowledge of the engine's published interfaces can judge the record's internal consistency and coverage, but not fully its accuracy.
- Softening the minimum check or widening the tolerated forms would trade the user guarantee for passing exercises; this specification forbids that trade.

## Open Questions

- None.

## Assumptions

- The engine's own installation published with the engine source already offers a way to report which version it would install without installing it; the client only obtains it and delegates.
- Exactly the report forms the project records are permitted; no further form exists, and the client accepts all permitted forms and refuses the rest.
- The existing installation behaviour of the client — profile handling, fresh-shell verification, uninstall path, configurable engine source and client-alone route — stays as it is.
- The substitute engine used to exercise the client without a real engine stays the vehicle for the behavioural acceptance and is narrowed to what the record permits.
- Every behavioural acceptance criterion is judged by the project's existing behavioural exercises, and the two contract criteria are judged by review.

## Related Documents

- README.md
- CHANGELOG.md
- releases/0.2.0/release.md
- tests/stub_engine/install.sh
- tests/test_stub_contract.py
- tests/test_version_report.py

## Revision History

- 1.0 — first specification for the release-audit behaviour gap.
- 1.1 — regrouped into three work packages of at most four acceptance criteria each; removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions; stated the guaranteed report forms through the recorded contract.
- 1.2 — every work package now carries an explicit title.


## Summary

Implemented the release-audit requirements as one coherent change across the client, the installer, the stand-in engine and the project record.

**Engine recognition and refusal (WP1)**
- `forgel_code/compat.py` now reads the installed engine's version only from the report form the engine publishes: a non-refusal JSON object with a string in the top-level `version` field. The previously assumed nested `engine.version` location is gone.
- Version ordering now accepts only an optional leading `v`/`V` plus dot-separated numeric components (trailing zeros ignored). Answers such as `0.1.0rc1` or `banana` carry no usable version and are refused instead of being silently ordered.
- Refusals are distinguished: a process that could not start (exit 126/127) gets the missing-engine message that names the minimum, says the engine could not be started and points at the combined install; an engine that answered unusably gets the outdated/unconfirmed message naming the minimum, the value found and the upgrade line; an answer that cannot be read gets an explicit "could not read the engine's version answer" message. All carry the same actionable guidance, in both human and `--json` output.

**One-action installation (WP2)**
- `install.sh` reads the engine already in place before obtaining the engine source, so a failure caused by an unreadable source still names the version found.
- An engine already in place is now also identified at the engine's published entry point (`FORGEL_BIN_DIR`, default `~/.local/bin`) when the current session does not resolve `forgel` by name yet. A repeat default install therefore keeps an equal/newer engine instead of installing an equal version over it.

**Recorded engine contract (WP3)**
- Added `docs/engine-contract.md`, the single record of every engine interface the client depends on: how the engine's installer is obtained from the published release, the installer's modes and inputs, how the version a target would install is asked for, the permitted installed-engine version-report forms with guaranteed vs. tolerated forms stated, and how the engine is identified when started. It is derived from the engine's published install documentation and its own installer.
- The stand-in engine (`tests/stub_engine.py`), the stand-in installer's written engine, and every inline test fake now emit the permitted top-level `version` report. The nested form is asserted only as a refused form in a new negative test.
- The README points at the record and its refusal/identification wording was brought in line with the behaviour.

**Tests**
- `tests/test_engine_confirmation.py`: permitted-form acceptance (guaranteed, `v` prefix, trailing zeros, report among other lines); unreadable report (human and JSON); non-numeric/suffixed/empty versions refused with minimum, value and upgrade; reader unit tests including the removed nested form; missing engine in JSON.
- `tests/test_stub_contract.py`: the stand-in's version report is the permitted form and carries no second location.
- `tests/test_install_engine.py`: the present-engine report test now uses the real form; new scenarios keep an equal engine placed at its published entry point and replace it with a strictly newer one; a present engine is named when the source cannot be read.
- Existing inline fakes in `tests/test_cli.py`, `tests/test_cli_extra.py` and `tests/test_interactive.py` were corrected to the permitted form (their premise claimed a report shape the engine does not publish).

**Verification:** `python3 -m unittest discover -s tests` — 420 tests, OK (baseline was 402). `sh -n` passes for both edited shell scripts.

## Files Changed

- `README.md`
- `docs/engine-contract.md`
- `forgel_code/compat.py`
- `install.sh`
- `tests/stub_engine.py`
- `tests/stub_engine/install.sh`
- `tests/test_cli.py`
- `tests/test_cli_extra.py`
- `tests/test_engine_confirmation.py`
- `tests/test_install_acquisition.py`
- `tests/test_install_engine.py`
- `tests/test_interactive.py`
- `tests/test_stub_contract.py`

## Commands

- `["wc", "-l", "install.sh", "forgel_code/cli.py", "forgel_code/commands.py", "tests/stub_engine.py", "tests/test_stub_contract.py", "tests/test_version_report.py", "tests/test_engine_confirmation.py", "tests/test_install_engine.py", "tests/stub_engine/install.sh"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/install.sh"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/docs/install.md"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/src/forgel/entry.py"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/src/forgel/engine_version.py"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/src/forgel/client_cli.py"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/src/forgel/cli.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["which", "forgel"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_engine_confirmation", "tests.test_stub_contract", "tests.test_cli_extra", "tests.test_version_report"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli", "tests.test_interactive"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_engine"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_acquisition"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "tests.test_install_timeout_verdict"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["sh", "-n", "tests/stub_engine/install.sh"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
....................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 420 tests in 359.408s

OK

```

## Actions

- list_files — Inspect the test tree to see what exists before the change.
- read_file: forgel_code/engine.py — Engine version recognition is the core of work package 1.
- read_file: README.md — The documented default installation is the subject of work package 2.
- bash: wc -l install.sh forgel_code/cli.py forgel_code/commands.py tests/stub_engine.py tests/test_stub_contract.py tests/test_version_report.py tests/test_engine_confirmation.py tests/test_install_engine.py tests/test_install.py tests/test_install_acquisition.py tests/test_install_timeout_verdict.py tests/stub_engine/install.sh — Size up the files involved.
- bash: grep -n "version\|VERSION\|minimum\|MINIMUM" install.sh | head -80 — Find the engine version logic in the installer.
- run: ['wc', '-l', 'install.sh', 'forgel_code/cli.py', 'forgel_code/commands.py', 'tests/stub_engine.py', 'tests/test_stub_contract.py', 'tests/test_version_report.py', 'tests/test_engine_confirmation.py', 'tests/test_install_engine.py', 'tests/stub_engine/install.sh'] — Size up the files involved.
- search_files: MIN_ENGINE|minimum|engine_version|version @ install.sh
- read_file: install.sh — Read the installer header and version ordering.
- read_file: install.sh — Read the engine version and installation logic.
- read_file: forgel_code/compat.py — Version report reading lives here.
- read_file: forgel_code/__init__.py — Client version and minimum declaration.
- read_file: tests/test_version_report.py — Existing version report tests.
- read_file: tests/test_stub_contract.py — Existing stub contract tests.
- read_file: tests/stub_engine.py — The substitute engine must express only the recorded contract.
- read_file: tests/stub_engine/install.sh — The substitute engine installer models the engine's own installer.
- read_file: tests/test_engine_confirmation.py — Existing startup refusal tests.
- search_files: engine.{0,20}version|version.{0,20}json|forgel version|--resolve @ . — Find every place the engine's version interfaces are asserted.
- list_files — Check the empty-looking engine test directory.
- read_file: releases/0.2.0/release.md — Release record may state the engine interfaces.
- run: ['curl', '-fsSL', '--max-time', '20', 'https://raw.githubusercontent.com/forgel-dev/forgel/main/install.sh'] — Fetch the published engine installer to derive the contract from the authoritative engine side.
- run: ['curl', '-fsSL', '--max-time', '20', 'https://raw.githubusercontent.com/forgel-dev/forgel/main/docs/install.md'] — Read the engine's published install and version interface documentation.
- run: ['curl', '-fsSL', '--max-time', '20', 'https://raw.githubusercontent.com/forgel-dev/forgel/main/src/forgel/entry.py'] — Read the engine entry point to see its command surface and version command.
- run: ['curl', '-fsSL', '--max-time', '20', 'https://raw.githubusercontent.com/forgel-dev/forgel/main/src/forgel/engine_version.py'] — Read the engine's own version report implementation, the authoritative source for permitted forms.
- run: ['curl', '-fsSL', '--max-time', '20', 'https://raw.githubusercontent.com/forgel-dev/forgel/main/src/forgel/client_cli.py'] — Read the engine's envelope shape for the version report.
- run: ['curl', '-fsSL', '--max-time', '20', 'https://raw.githubusercontent.com/forgel-dev/forgel/main/src/forgel/cli.py'] — Check any other version-report form the engine publishes.
- run: ['python3', '-c', "import urllib.request,re; t=urllib.request.urlopen('https://raw.githubusercontent.com/forgel-dev/forgel/main/src/forgel/cli.py',timeout=20).read().decode(); [print(i+1, l) for i,l in enumerate(t.splitlines()) if 'version' in l.lower()]"] — Locate every version-report form in the engine CLI.
- run: ['curl', '-fsSL', '--max-time', '20', '-o', '/tmp/forgel-cli.py', 'https://raw.githubusercontent.com/forgel-dev/forgel/main/src/forgel/cli.py'] — Save the engine CLI to inspect its version-report surface.
- search_files: contract|interface the engine|published @ . *.md — Look for an existing place intended for the engine contract record.
- read_file: forgel_code/cli.py — Read the client CLI to see how failures are rendered in both forms.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Establish the current test baseline.
- read_file: tests/test_install_engine.py — Understand how the combined install is exercised.
- read_file: install.sh — Read how the engine installer is obtained from the published releases.
- read_file: tests/test_install_acquisition.py — See how acquisition tests assert the engine installer interface.
- read_file: tests/test_install_acquisition.py — Read the acquisition harness and its stand-in installer.
- search_files: "engine":|engine\.get\(|\["engine"\]|reported_version @ . *.py — Find every assertion of the engine's version report shape.
- read_file: tests/test_cli.py — See the fake engine version report in the CLI tests.
- read_file: tests/test_cli_extra.py — See the fake engine version report in the extra CLI tests.
- read_file: tests/test_interactive.py — See the fake engine version report in the interactive tests.
- read_file: tests/test_install_acquisition.py — Read the remaining acquisition scenarios.
- read_file: tests/test_install.py — Read the installer test base and its stand-ins.
- search_files: class InstallerCase|def install\(|def setUp|FORGEL_ENGINE=|FORGEL_ENGINE_SOURCE @ tests/test_install.py — Locate the base installer scenario setup.
- read_file: tests/test_install.py — Read the environment helper the installer scenarios use.
- read_file: tests/test_install.py — Read InstallerCase setup and install helper.
- search_files: compat\.|confirm\( @ forgel_code — Find every startup confirmation path.
- read_file: forgel_code/interactive.py — See how the interactive session reports a refused engine.
- search_files: stub_engine|FORGEL_STUB_VERSION|"version"|--version @ tests *.py — Find direct uses of the stub and its version switch.
- read_file: tests/test_cli.py — Read the fake engine setup in the CLI tests.
- read_file: tests/test_cli_extra.py — Read the extra CLI test fake engine context.
- read_file: tests/test_install.py — See how the installer test environment sets PATH.
- search_files: sdist|wheel|README|names|members|\.md @ _build_backend.py — Check whether a new docs file affects the built artifacts.
- search_files: sdist|README|names\(|\.md @ . tests/test_packaging*.py — Check packaging tests for a fixed artifact listing.
- search_files: could not confirm|could not be started|requires engine version|Install the engine|Upgrade the engine|executable not found @ . *.py — Find tests pinning the refusal wording that will change.
- edit_file: forgel_code/compat.py
- edit_file: forgel_code/compat.py
- edit_file: tests/stub_engine.py
- edit_file: tests/stub_engine.py
- edit_file: tests/stub_engine/install.sh
- edit_file: tests/stub_engine/install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: tests/test_cli.py
- edit_file: tests/test_cli_extra.py
- edit_file: tests/test_interactive.py
- edit_file: tests/test_install_engine.py
- edit_file: tests/test_install_engine.py
- search_files: command -v|perl|setsid|\bps\b|\bawk\b|\bsed\b|\buname\b|PIP|python3 @ install.sh — Know which tools must remain on PATH for a trimmed-PATH scenario.
- run: ['/bin/sh', '-c', "d=$(mktemp -d); printf '#!/bin/sh\\nexit 1\\n' > $d/forgel; chmod 644 $d/forgel; PATH=$d:/usr/bin:/bin command -v forgel; echo status=$?"] — Check whether a non-executable PATH entry counts for command -v.
- run: ['sh', '-c', 'command -v forgel || true'] — Check whether the test host resolves a forgel by name.
- run: ['which', 'forgel'] — Check whether the test host resolves a forgel by name.
- edit_file: tests/test_install_engine.py
- read_file: tests/test_install_engine.py — Verify the helper edit.
- edit_file: tests/test_install_engine.py
- edit_file: tests/test_install_engine.py
- edit_file: tests/test_install_engine.py
- edit_file: tests/test_install_engine.py
- read_file: forgel_code/render.py — Know the minimum engine answer a status command needs to succeed.
- edit_file: tests/test_engine_confirmation.py
- read_file: tests/test_engine_confirmation.py — Read the remaining scenario helpers and classes.
- read_file: tests/test_engine_confirmation.py — Check whether the missing-engine helper survived the edit.
- edit_file: tests/test_engine_confirmation.py
- edit_file: tests/test_engine_confirmation.py
- edit_file: tests/test_engine_confirmation.py
- edit_file: tests/test_engine_confirmation.py
- edit_file: tests/test_stub_contract.py
- edit_file: tests/test_stub_contract.py
- run: ['python3', '-m', 'unittest', 'tests.test_engine_confirmation', 'tests.test_stub_contract', 'tests.test_cli_extra', 'tests.test_version_report'] — Verify the client-side contract and refusal tests.
- run: ['python3', '-m', 'unittest', 'tests.test_cli', 'tests.test_interactive'] — Verify the inline fake engines still satisfy the client.
- run: ['python3', '-m', 'unittest', 'tests.test_install_engine'] — Verify the combined installation scenarios.
- run: ['python3', '-m', 'unittest', 'tests.test_install_acquisition'] — Verify the release-acquisition scenarios still pass with the reordered engine reading.
- write_file: docs/engine-contract.md — Record the engine interfaces once, derived from the engine's published side.
- edit_file: README.md
- search_files: "engine":\s*\{[^}]*version|\"engine\"\]\[|\bengine\.get\(\"version\"\) @ . *.py — Confirm no nested version report form remains anywhere.
- search_files: reported_version|numeric_version @ . *.py — Check every caller of the version reader.
- edit_file: docs/engine-contract.md
- edit_file: README.md
- edit_file: README.md
- edit_file: README.md
- read_file: forgel_code/compat.py — Review the final compatibility module.
- run: ['python3', '-m', 'unittest', 'tests.test_install', 'tests.test_install_timeout_verdict'] — Verify the installer suite after the engine changes and stub installer report change.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate over the whole suite.
- read_file: tests/test_engine_confirmation.py — Review the final confirmation tests.
- read_file: install.sh — Review the final engine decision flow.
- search_files: FORGEL_STUB_VERSION|0\.9\.0 @ tests/test_cli.py — Check the CLI tests do not depend on a specific report shape.
- search_files: 0\.1\.1|SESSION_STUB_PAYLOAD @ tests/test_interactive.py — Check interactive tests for version-report assumptions.
- read_file: docs/engine-contract.md — Final review of the recorded engine contract.
- edit_file: docs/engine-contract.md
- edit_file: docs/engine-contract.md
- search_files: README|docs/ @ . tests/*.py — Confirm no test reads the documentation files this task changed.
- search_files: rc[0-9]|dev[0-9]|suffix|non-numeric|banana @ . tests/*.py — Check no existing test expected a non-permitted suffix to be accepted.
- run: ['sh', '-n', 'install.sh'] — Syntax-check the edited installer script.
- run: ['sh', '-n', 'tests/stub_engine/install.sh'] — Syntax-check the edited stand-in installer script.
