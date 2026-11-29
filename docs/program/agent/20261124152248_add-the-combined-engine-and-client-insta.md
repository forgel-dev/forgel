# Agent Run: Add the combined engine and client install mode

- Task: `20261124152248_add-the-combined-engine-and-client-insta`
- Status: `done`
- Repository: `code`
- Steps: 1873
- Finished: 2026-11-29T21:22:54+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The client version output baseline for this rework is the state before the attempt: the human report names the engine floor, so that form is restored while the machine-readable form the reviewer flagged is removed.
- The engine contract document linked from the README is the one committed by an earlier attempt of this task; it needs no further change to resolve the link.

## Test Removals

- tests/test_version_report.py::VersionReportTest::test_the_json_flag_is_accepted_after_the_version_flag: removed -> The interface it exercised (`--version --json`) no longer exists; no replacement is needed.
- tests/test_version_report.py::VersionReportTest::test_the_human_readable_version_output_is_unchanged: replaced -> tests/test_version_report.py::VersionReportTest::test_the_human_readable_version_output_names_the_engine_floor

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 1873
- Estimated input tokens (all calls): 146847364
- Provider input/output tokens: 146215461 / 1397384
- Provider cache hit/miss tokens: 145019776 / 1195685
- Estimated prompt at the end: 66288 tokens
- State: not needed

## Specification (`docs/program/specs/20261124152248_add-the-combined-engine-and-client-insta.md`)

# Task Spec: Add the combined engine and client install mode

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add the combined engine and client install mode |
| Project | — |
| Task | `20261124152248_add-the-combined-engine-and-client-insta` |
| Plan | `20261124145600_make-forgel-and-forgel-code-install-and-` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-24T21:24:37+00:00 |
| Source | Plan `20261124145600_make-forgel-and-forgel-code-install-and-` |
| Author | Forgel requirements writer |

## Overview

The documented one-command installation of Forgel Code installs only the client, so on a machine without the engine the first client request fails with an unhelpful missing-engine error. A user who follows the installation exactly still does not get a working pair, and the installation names no origin for a supported engine. In addition, the correctness of the installation instructions is currently enforced by an automated check that reads the documentation text, which the project rules forbid: documentation is text and is verified by review.

**Outcome:** The documented default installation of Forgel Code yields a working client together with a supported engine. The installation is idempotent: it obtains an engine only when none is present or when the version the configured engine source offers is strictly newer than the present one; an engine at or above the offered version is left untouched. The finished state always satisfies the client's declared minimum supported engine version, and when it cannot, the installation fails with a message naming the required minimum, the version that was found or offered, and the action the user can take. A successful installation states which engine version is in place and how it was obtained, and the engine source it depends on is documented configuration. No automated check reads documentation text any more and none replaces it: the installation instructions are accepted or returned solely by review of their text, while every other check and the installer and client behavior outside the combined installation remain unchanged.

## Product Intent

Make Forgel and Forgel Code install and run as one working pair: the client is a thin UI over the engine's parameterized commands, so a client without a supported engine is useless. The client's own documented installation therefore brings a supported engine onto the machine, while the engine's lifecycle stays with the engine. Documentation states behavior and is judged by people reading it, never by automated checks over its text.

## User Experience

The user performs the single documented installation and afterwards has a working client and a supported engine, without a second setup guide and without hunting for an engine. The installation reads like a short report of what it ended with: the engine version in place and whether it was installed, kept or replaced. A user who cannot reach a supported engine never sees a raw process error; the installation stops and says which minimum is required, which version was found or offered, and what to do next. A user who manages the engine themselves, or who only wants the client side, chooses the documented client-only installation and no engine is queried or touched. A contributor experiences no automated verdict on documentation wording: the instructions are read and judged by a reviewer.

## Roadmap

—

## Goals

- A user who follows the documented installation obtains a working client-and-engine pair.
- The combined installation is safe to repeat: no engine churn when nothing newer is offered, and no duplicate client artifacts.
- A user who cannot reach a supported engine gets a clear, actionable failure instead of a raw process error.
- A user who does not want the installation to manage the engine keeps a documented way to install the client alone.
- The engine source the installation depends on is documented configuration rather than hidden behavior.
- The automated checks no longer contain any check that reads documentation text, while every other check and the installer and client behavior outside the combined installation stay unchanged, and the installation instructions are accepted or returned by reading them.

## Non-Goals

- Building or changing the engine's own installation facility
- Uninstalling or downgrading an engine
- Changing the client's startup check of the engine version
- Changing any client request or its output
- Changing the client's installation location, launcher, startup entry, fresh-session verification or removal behavior beyond what the engine decision needs
- Removing the replaced chat mode from the engine
- Installation on Windows
- Managing engine credentials, projects or model configuration
- Adding any automated check of the documentation text in place of the removed one
- Changing, weakening or removing any other check, or changing installer and client behavior outside the combined installation

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client is a thin UI over the engine's parameterized commands; it does not call the model, read project files or run checks itself, so it is only useful with a supported engine beside it. | D-002, User, 2026-11-16 18:31 |
| — | The client is a Python client installed as `forgel-code`, follows a Pareto 20/80 scope and imports nothing from the engine. | D-004, User accepted the proposal, 2026-11-16 18:34 |
| — | The work proceeds in order: machine-readable engine commands first, then the client repository and the console move, then removal of the replaced chat mode from the engine. | D-006, User accepted the proposal, 2026-11-16 18:34 |
| — | Documentation is text and is verified by review: never add, require or accept a test, guard or automated check that reads a documentation file. A documentation task has review-only checks and no test command. | Project rules FORGEL.md and AGENTS.md (D-106); restated by the owner for this task |

## Functional Requirements

- **FR-1**: The default client installation also ensures a supported engine is in place in the same run.
- **FR-2**: The installation learns which engine version the configured engine source offers without changing anything on the machine.
- **FR-3**: When no engine is present, the installation obtains the offered engine version.
- **FR-4**: When an engine is present and the offered version is not strictly newer, the installation keeps the present engine and changes nothing about the engine installation.
- **FR-5**: When the offered version is strictly newer than the present engine, the installation replaces the present engine with that newer one.
- **FR-6**: The installation never installs an engine older than, or equal to, the one already present.
- **FR-7**: The finished state always satisfies the client's declared minimum supported engine version; when it cannot, the installation ends as a failure instead of reporting the pair as installed.
- **FR-8**: A failed engine outcome reports the required minimum version, the version that was found or offered, and a concrete action the user can take, and is clearly distinguishable from a successful run.
- **FR-9**: A successful installation states the engine version in place and how it was obtained: installed, kept or replaced.
- **FR-10**: Engine versions are ordered numerically component by component, tolerating one leading version prefix and trailing zero components; a version that cannot be ordered never counts as satisfying the minimum.
- **FR-11**: The documented client-only installation installs the client and neither queries nor changes any engine.
- **FR-12**: Removing the client installs nothing and leaves any engine in place.
- **FR-13**: The documented option that keeps the user's startup configuration unchanged does not disable the engine part of the installation.
- **FR-14**: The engine source the installation resolves against is documented configuration with a stated default and a documented way to point it elsewhere.
- **FR-15**: Repeating the default installation changes nothing about an engine that needs no change, and leaves exactly one client installation and one startup entry.
- **FR-16**: The user documentation presents the default installation as the way to obtain a working client-and-engine pair, documents the client-only installation and the engine source configuration, and no longer instructs the user to supply an engine separately.
- **FR-17**: The project's automated checks contain no check that reads documentation text, and no automated check of documentation text is added in its place.
- **FR-18**: The correctness of the installation instructions is accepted or returned solely by review of their text.
- **FR-19**: Every other automated check stays in place and unchanged, and the installer and client behavior outside the combined installation is unchanged.

## User Stories

- As a new user, I want the documented installation to give me both the client and a supported engine, so that the first thing I type works instead of failing with a missing-engine error.
- As a returning user, I want repeating the installation to leave my current engine alone unless a strictly newer one is offered, so that an update never downgrades or churns my engine.
- As a user whose engine cannot be brought to a supported version, I want to be told the required minimum, what was found and what to do, so that I can fix it without guessing.
- As a user who manages the engine myself, I want a documented client-only installation, so that the installation never touches my engine.
- As a contributor, I want the installation instructions judged by a person reading them, so that a wording change is never blocked or forced by an automated check over documentation text.

## Acceptance Criteria

- **AC-1**: Starting the default installation on a machine with no engine ends successfully, leaves a usable client, leaves an engine at or above the declared minimum, and reports that version and that it was installed.
- **AC-2**: Starting the default installation with an engine already present at exactly the offered version ends successfully, leaves the engine installation unchanged, and reports the engine as kept with its version.
- **AC-3**: Starting the default installation with an engine present below the offered version ends successfully, leaves the strictly newer offered engine in place, and reports it as replaced.
- **AC-4**: Starting the default installation with an engine present above the offered version and at or above the declared minimum ends successfully, leaves the engine installation unchanged, and reports the engine as kept.
- **AC-5**: When the offered version is below the declared minimum and no suitable engine is present, the installation ends as a failure whose message names the required minimum, the version found or offered, and the action the user can take.
- **AC-6**: When obtaining the engine fails, the installation ends as a failure with a message naming what went wrong and the next action, and never reports the pair as installed.
- **AC-7**: Choosing the documented client-only installation installs the client, performs no engine version query, and leaves an engine present beforehand unchanged.
- **AC-8**: Running the default installation twice in a row leaves exactly one client installation and one startup entry, and the second run does not change the engine the first run left.
- **AC-9**: Versions differing only by a leading version prefix or by trailing zero components are treated as the same version, and a version that cannot be ordered never satisfies the minimum.
- **AC-10**: Removing a client installed with an engine leaves the engine in place and leaves no client artifacts behind.
- **AC-11**: The documentation presents the default installation as producing a working client alongside a supported engine, states that the engine version in place and how it was obtained are reported, and describes what a successful installation reports.
- **AC-12**: The documentation states that an absent engine is obtained, that a present engine is kept when the offered version is not strictly newer, that a strictly newer offered engine replaces it, and that the finished state always satisfies the declared minimum or the installation fails with an actionable message naming the minimum and the version found or offered.
- **AC-13**: The documentation documents the client-only installation, the engine source with its default and how to point it elsewhere, and the option that keeps the user's startup configuration unchanged; it no longer instructs the user to supply an engine separately for the default installation.
- **AC-14**: The automated checks contain no check that reads documentation text, and no automated check of documentation text replaces the removed one.
- **AC-15**: All other automated checks run unchanged and pass, and installer and client behavior outside the combined installation is unchanged.
- **AC-16**: The installation instructions are accepted or returned solely by review of their text; a passing or failing verdict on their wording comes from a person reading them, never from an automated check.

## Scope Boundaries

- The default client installation also ensures a supported engine is in place beside the client
- Deciding between obtaining an engine, keeping the present one and replacing it with a strictly newer one
- Enforcing the client's declared minimum supported engine version at the end of the installation
- A failure report naming the required minimum, the version found or offered, and the user action
- A success report naming the engine version in place and how it was obtained
- A documented client-only installation that leaves any engine untouched and unqueried
- The engine source as documented configuration with a documented way to point it elsewhere
- User documentation of the combined default installation, the client-only installation and the engine source
- Automated coverage of the combined installation against a deterministic stand-in for the engine's installation facility
- Removal of the automated check that reads the documentation text, together with the supporting data that reproduces that text
- Building or changing the engine's own installation facility
- Uninstalling or downgrading an engine
- Changing the client's startup check of the engine version
- Changing any client request or its output
- Changing the client's installation location, launcher, startup entry, fresh-session verification or removal behavior beyond what the engine decision needs
- Removing the replaced chat mode from the engine
- Installation on Windows
- Managing engine credentials, projects or model configuration
- Adding any automated check of the documentation text in place of the removed one
- Changing, weakening or removing any other check, or changing installer and client behavior outside the combined installation

## Risks

- The engine project may not yet provide an installation facility with the reporting and installation behavior this task relies on, in which case the default installation always fails and the milestone goal is not met.
- A deterministic stand-in for the engine's installation facility is not proof of the real one; if the real facility reports or installs differently, the combined installation fails outside the automated checks even though the checks pass.
- The default engine source is remote, so the automated checks cannot reach it and can only exercise the decision logic through the stand-in; the real dependency must be confirmed on a connected machine before this can be trusted.
- Careless version ordering could treat a pre-release or non-numeric version as satisfying or exceeding the minimum and silently leave an unsupported engine in place.
- Failing the installation after the client is already installed can leave a user with a client and no usable engine unless the failure message is unambiguous about the state and the next action.
- Extending the installation risks regressing the existing startup-entry, fresh-session verification and removal behavior that current coverage protects.
- Documenting the combined installation before the behavior exists would mislead users; the documentation and the behavior must change together.
- With the automated documentation check gone, drift between the documented installation instructions and the installer is caught only by reading the text, so a wrong instruction can reach users if that review is superficial.

## Open Questions

- None.

## Assumptions

- Removing the client leaves the engine in place, because the engine's lifecycle belongs to the engine and may be shared with other tools; this is recorded rather than asked.
- The offered version is whatever the configured engine source provides, as reported by the engine's own installation facility without installing anything.
- An engine whose version cannot be ordered is treated as not satisfying the minimum, and the installation falls through to the obtain-or-replace decision.
- The engine's own installation facility is taken from the machine unless the installation is pointed elsewhere, and the default engine source is the engine project's public source.
- The client-only installation is a positive choice; leaving the user's startup configuration unchanged still performs the engine part of the installation.
- When the installation fails after the client part already succeeded, the client installation stays in place and the message makes the state of the pair and the next action clear.
- Failed and successful installations are told apart by the outcome and by a message that names the minimum, the version and the action, while the success report instead states the version and how it was obtained.
- The engine's own installation facility is produced by the engine project in this same product, so its behavior is a contract between two parts of one product rather than a third-party service; its real behavior is exercised by the engine project's own checks, and this task verifies the client's decisions against a deterministic stand-in.
- The removed documentation check is not replaced by any other automated check of documentation text, and the installation instructions themselves are otherwise unchanged in what they must say.

## Related Documents

- README.md
- CHANGELOG.md
- releases/0.2.0/plan.md

## Revision History

- 1.0 — initial specification for the combined engine and client installation
- 1.1 — removed implementation detail from constraints and assumptions and moved environment-specific detail into the dependency record
- 1.2 — treated the task as documentation only; incorrect, because the task changes installation behavior
- 1.3 — restored behavior requirements and acceptance with executable checks in this repository, kept documentation criteria as review-only, and recorded the engine project's installation facility as an in-product contract rather than an external service
- 1.4 — removed the automated check that reads the documentation text together with the supporting data that reproduces that text, added no replacement automated documentation check, made the installation instructions review-only, and recorded that no other check is removed or weakened and that installer and client behavior outside the combined installation is unchanged
- 1.5 — removed implementation wording from the constraints and requirements; the language rule is stated as a plain artifact-language constraint without process steps


## Summary

Combined engine-and-client installation retained; the three review defects are fixed.

Combined installation (already in place, unchanged): the default installer learns the offered engine version from the configured engine source without changing anything, reads the engine in place, then obtains a missing engine, keeps a present engine when the offered version is not strictly newer, and replaces a present engine only with a strictly newer one; it never installs at or below the present version, always ends at or above the client's declared minimum or fails with the minimum, the version found or offered and the action, reports the version and whether it was installed, kept or replaced, supports the client-only route that touches no engine, leaves the engine in place on removal and with the startup-configuration option, and is idempotent.

Rework in this attempt:
1) Version output restored. `forgel-code --version` again prints the client's version followed by the minimum supported engine version, so client behavior outside the combined installation is what it was; the test `test_the_human_readable_version_output_names_the_engine_floor` is back, and the floor assertions that had been loosened in `tests/test_cli.py`, `tests/test_cli_extra.py`, `tests/test_packaging.py`, `tests/test_install.py` are back to their exact-value form.
2) The undocumented `forgel-code --version --json` interface is removed: the JSON branch and the `version_report()` helper are gone, `--version` ignores `--json`, the tests that exercised it are gone, `tests/test_engine_confirmation.py` reads the declared minimum from the human report instead, and the README and CHANGELOG no longer mention it (the changelog entry asserting the human output is unchanged is removed with it).
3) The engine contract document `docs/engine-contract.md` is present in the repository, so the README link from the installation and engine sections resolves.

Documentation: the README presents the default installation as the way to a working client-and-engine pair, describes obtain/keep/replace and the minimum-or-failure outcome with the engine version and how it was obtained reported, documents the client-only installation, the engine source with its default and how to point it elsewhere, and the option that leaves the startup configuration unchanged. No automated check reads documentation text, and none was added in its place.

Evidence: `python3 -m unittest discover -s tests` — 418 tests, OK.

## Files Changed

- `CHANGELOG.md`
- `README.md`
- `forgel_code/__init__.py`
- `forgel_code/cli.py`
- `tests/test_cli.py`
- `tests/test_cli_extra.py`
- `tests/test_engine_confirmation.py`
- `tests/test_install.py`
- `tests/test_packaging.py`
- `tests/test_version_report.py`

## Commands

- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "--", "tests/test_cli.py"]` → exit 0
- `["git", "diff", "--numstat"]` → exit 0
- `["python3", "-m", "pytest", "tests/test_install.py", "--collect-only", "-q"]` → exit 0
- `["python3", "-m", "pytest", "tests/test_install_engine.py", "-q"]` → exit 4
- `["python3", "-m", "pytest", "tests/test_install_engine.py", "-q"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "diff", "--numstat"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "--", "tests/test_cli.py"]` → exit 0
- `["git", "diff", "--", "forgel_code/__init__.py"]` → exit 0
- `["python3", "-m", "pytest", "tests/test_install_engine.py", "-q"]` → exit 0
- `["python3", "-m", "pytest", "tests/test_install_engine.py", "-q"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "--", "README.md"]` → exit 0
- `["git", "diff", "--", "tests/test_install.py"]` → exit 0
- `["python3", "-c", "print(1)"]` → exit 0
- `["git", "diff", "--numstat", "HEAD"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-p", "test_install_engine.py"]` → exit 0
- `["python3", "-m", "pytest", "tests/test_install_engine.py", "-q"]` → exit 0
- `["python3", "-m", "pytest", "tests/test_install_engine.py", "-q", "--collect-only"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "-v"]` → exit 0
- `["git", "diff", "--", "README.md", "forgel_code/__init__.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "-v", "-k", "engine"]` → exit 5
- `["python3", "-m", "unittest", "tests.test_install_engine", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install.InstallerBoundedTimeoutDecisionTest", "-v"]` → exit 0
- `["git", "diff", "--", "install.sh"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "diff", "--", "tests/test_cli.py"]` → exit 0
- `["python3", "-m", "pytest", "--collect-only", "-q", "-k", "readme or docs or documentation"]` → exit 5
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "tests/_restore_cli_comments.py"]` → exit 0
- `["git", "diff", "--stat", "--", "tests/test_cli.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "pytest", "-q", "tests/test_cli.py", "tests/test_install_engine.py"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "diff", "--", "tests/test_cli.py", "forgel_code/__init__.py"]` → exit 0
- `["git", "diff", "--", "README.md"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["git", "diff", "--", "tests/test_install.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.zz_probe_scan", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.zz_probe_scan", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.zz_probe_scan2", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.zz_probe_refs", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["sed", "-n", "1,80p", "tests/stub_engine/install.sh"]` → exit 0
- `["grep", "-n", "-i", "resolve", ".engine_probe/forgel/forgel/install.sh"]` → exit 0
- `["sed", "-n", "640,700p", ".engine_probe/forgel/forgel/install.sh"]` → exit 0
- `["sed", "-n", "700,910p", ".engine_probe/forgel/forgel/install.sh"]` → exit 0
- `["sed", "-n", "100,260p", ".engine_probe/forgel/forgel/install.sh"]` → exit 0
- `["sed", "-n", "300,470p", ".engine_probe/forgel/forgel/install.sh"]` → exit 0
- `["grep", "-n", "FORGEL_SOURCE", ".engine_probe/forgel/forgel/install.sh"]` → exit 0
- `["grep", "-n", "FORGEL_ENGINE_SOURCE", "tests/test_install.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-V"]` → exit 0
- `["git", "ls-files", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["grep", "-n", "session", ".engine_probe/forgel/forgel/install.sh"]` → exit 0
- `["python3", "-c", "import os\nprint('tests/engine:', os.path.isdir('tests/engine'))\nfor root, dirs, files in os.walk('tests/engine'):\n    print(' ', root, sorted(dirs), sorted(files))\nprint('stub:', sorted(os.listdir('tests/stub_engine')))\n"]` → exit 0
- `["python3", "-c", "import os\nfor d in ('tests','tests/engine','tests/enginesrc','tests/stub_engine'):\n    print(d, 'dir' if os.path.isdir(d) else 'missing')\n    if os.path.isdir(d):\n        print('   ', sorted(os.listdir(d)))"]` → exit 0
- `["python3", "-c", "import os\nfor d in ('tests/engine','tests/engine2'):\n    print(d, os.path.isdir(d), sorted(os.listdir(d)) if os.path.isdir(d) else '')\n"]` → exit 0
- `["grep", "-c", "Forgel engine installer", "tests/stub_engine/install.sh"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_engine", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_engine", "-v"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["grep", "-rn", "STUB_ENGINE", "tests"]` → exit 0
- `["git", "ls-files", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_engine", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "diff", "--stat", "HEAD"]` → exit 0
- `["git", "log", "--oneline", "-10", "--", "tests/stub_engine_install.py"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-rn", "-E", "STUB_ENGINE|FORGEL_ENGINE_INSTALLER|stub_engine_install", "tests", "install.sh", "README.md", "CHANGELOG.md"]` → exit 0
- `["grep", "-n", "-E", "FORGEL_ENGINE", "install.sh"]` → exit 0
- `["grep", "-n", "installer", "install.sh"]` → exit 0
- `["grep", "-n", "ENGINE_INSTALLER", "install.sh"]` → exit 0
- `["grep", "-n", "-E", "STUB_ENGINE_INSTALL|stub_engine_install|_engine_environment|_installer_environment", "tests/test_install.py", "tests/test_install_engine.py"]` → exit 0
- `["grep", "-n", "-E", "install\\.sh|engine|Engine", "README.md"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "ls-files", "tests"]` → exit 0
- `["grep", "-rn", "stub_engine_install", "tests", "install.sh", "README.md", "CHANGELOG.md"]` → exit 0
- `["grep", "-n", "-E", "stub_engine|FORGEL_STUB|ENGINE", "tests/test_stub_contract.py"]` → exit 0
- `["grep", "-n", "-E", "FORGEL_SOURCE|FORGEL_REF|--resolve|--install|usage", ".engine_probe/forgel/forgel/install.sh"]` → exit 0
- `["grep", "-n", "FORGEL_ENGINE_INSTALLER", "README.md", "CHANGELOG.md", "install.sh", "tests/test_install.py", "tests/test_install_engine.py"]` → exit 0
- `["grep", "-n", "^#", "README.md"]` → exit 0
- `["sed", "-n", "105,150p", "README.md"]` → exit 0
- `["sed", "-n", "110,150p", "README.md"]` → exit 0
- `["sed", "-n", "12,60p", "README.md"]` → exit 0
- `["grep", "-rn", "README", "tests"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-c", "import shutil, os\nshutil.rmtree('.engine_probe', ignore_errors=True)\nprint('probe removed', os.path.isdir('.engine_probe'))"]` → exit 0
- `["sed", "-n", "58,112p", "README.md"]` → exit 0
- `["grep", "-n", "supply", "README.md"]` → exit 0
- `["grep", "-rn", "forgel-install", "README.md", "CHANGELOG.md", "install.sh"]` → exit 1
- `["python3", "-c", "import os, shutil\nn = 0\nfor root, dirs, files in os.walk('.'):\n    for d in list(dirs):\n        if d == '__pycache__':\n            shutil.rmtree(os.path.join(root, d), ignore_errors=True)\n            dirs.remove(d)\n            n += 1\nprint('removed', n)"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["sed", "-n", "112,152p", "README.md"]` → exit 0
- `["sed", "-n", "130,152p", "README.md"]` → exit 0
- `["grep", "-n", "-E", "otherwise supply an|own install above|the way to obtain a supported one", "README.md"]` → exit 0
- `["sed", "-n", "148,205p", "README.md"]` → exit 0
- `["grep", "-rn", "-E", "FORGEL_ENGINE_INSTALLER|forgel-install|supply an engine", "README.md", "install.sh", "tests", "CHANGELOG.md"]` → exit 0
- `["git", "log", "--oneline", "-3", "--", "tests/stub_engine_install.py"]` → exit 0
- `["grep", "-n", "-E", "FORGEL_ENGINE_INSTALLER|forgel-install", "README.md", "install.sh", "tests/test_install.py", "tests/test_install_engine.py"]` → exit 0
- `["grep", "-n", "FORGEL_ENGINE", "tests/test_install.py"]` → exit 0
- `["grep", "-n", "FORGEL_ENGINE", "tests/test_install.py"]` → exit 0
- `["grep", "-rn", "FORGEL_ENGINE_INSTALLER", "README.md", "install.sh", "tests", "CHANGELOG.md"]` → exit 0
- `["grep", "-c", "FORGEL_ENGINE_INSTALLER", "tests/test_install.py"]` → exit 0
- `["grep", "-rn", "FORGEL_ENGINE_INSTALLER", "README.md", "install.sh", "tests", "CHANGELOG.md"]` → exit 1
- `["python3", "-c", "import os, shutil\nn = 0\nfor root, dirs, files in os.walk('.'):\n    for d in list(dirs):\n        if d == '__pycache__':\n            shutil.rmtree(os.path.join(root, d), ignore_errors=True)\n            dirs.remove(d)\n            n += 1\nprint('removed', n)"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_check_cleanup.CheckCleanupTest.test_timed_out_check_stops_its_background_process", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["grep", "-rn", "-E", "STUB_ENGINE|FORGEL_ENGINE_INSTALLER|stub_engine_install|forgel-install", "install.sh", "tests", "README.md", "CHANGELOG.md"]` → exit 0
- `["grep", "-n", "-E", "def |STUB_ENGINE_INSTALL|FORGEL_STUB_ENGINE|FORGEL_ENGINE|stub_engine", "tests/test_install.py"]` → exit 0
- `["git", "ls-files", "tests"]` → exit 0
- `["grep", "-n", "-E", "^[a-z_]+\\(\\)", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["grep", "-rn", "stub_engine_install", "."]` → exit 0
- `["git", "log", "--oneline", "--", "tests/stub_engine_install.py"]` → exit 0
- `["ls", "-a", "tests/stub_engine"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["grep", "-n", "-E", "FORGEL_ENGINE_SOURCE|client-only|kept|replaced|installed from", "README.md"]` → exit 0
- `["grep", "-rn", "stub_engine_install", "tests", "install.sh"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["ls", "tests"]` → exit 0
- `["find", "tests/engine", "-type", "f"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["grep", "-n", "-i", "engine", "README.md"]` → exit 0
- `["git", "diff", "--stat"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "show", "--stat", "--oneline", "d51e06a"]` → exit 0
- `["grep", "-rln", "-E", "README|readme|\\.md", "tests", "--include=*.py"]` → exit 0
- `["git", "ls-files", "tests"]` → exit 0
- `["grep", "-n", "-E", "HEAD|master|default branch|releases/latest|archive/refs/tags", "install.sh"]` → exit 0
- `["grep", "-n", "-E", "README|readme|\\.md", "tests/test_install_acquisition.py"]` → exit 0
- `["grep", "-n", "-E", "def test_", "tests/test_install_engine.py", "tests/test_install_acquisition.py", "tests/test_stub_contract.py"]` → exit 0
- `["grep", "-rn", "-i", "-E", "readme|engine-contract|\\.md['\\\"]", "tests", "install.sh", "forgel_code", "_build_backend.py", "pyproject.toml"]` → exit 0
- `["git", "log", "--oneline", "--all", "--", "tests/test_readme_install.py"]` → exit 0
- `["grep", "-n", "-E", "Version|version|Engine|engine", "CHANGELOG.md"]` → exit 0
- `["git", "ls-files"]` → exit 0
- `["git", "status", "--porcelain", "--ignored"]` → exit 0
- `["grep", "-n", "-i", "-E", "standalone|engine alone|forgel-dev/forgel|its own install|download the engine|install the engine first", "README.md"]` → exit 0
- `["git", "log", "--oneline", "-6", "--", "README.md"]` → exit 0
- `["git", "log", "-S", "engine alone", "--oneline", "--", "README.md"]` → exit 0
- `["git", "show", "28a08eb:README.md"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "show", "bc5a3be^:tests/engine/ENGINE.md"]` → exit 128
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "--", "tests/stub_engine_install.py"]` → exit 0
- `["git", "log", "--oneline", "--diff-filter=D", "--name-only", "-12"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "-10"]` → exit 0
- `["git", "show", "--stat", "--oneline", "f25708b"]` → exit 0
- `["git", "show", "--stat", "--oneline", "79d0891"]` → exit 0
- `["git", "log", "--oneline", "--", "tests/test_install_acquisition.py"]` → exit 0
- `["git", "log", "--oneline", "--", "forgel_code/__init__.py"]` → exit 0
- `["git", "show", "--stat", "--oneline", "d51e06a"]` → exit 0
- `["grep", "-rn", "-E", "--version --json|minimum_supported|minimum supported", "forgel_code", "tests", "README.md", "CHANGELOG.md", "install.sh"]` → exit 2
- `["git", "show", "79d0891^:tests/stub_engine_install.py"]` → exit 0
- `["grep", "-rn", "-E", "-e", "--version ", "-n", "forgel_code/cli.py"]` → exit 1
- `["grep", "-rn", "-e", "version", "forgel_code/cli.py"]` → exit 0
- `["git", "log", "--oneline", "--", "forgel_code/cli.py"]` → exit 0
- `["git", "log", "-S", "minimum_engine_version", "--oneline", "--", "forgel_code"]` → exit 0
- `["grep", "-n", "-e", "--version", "-e", "minimum", "README.md", "CHANGELOG.md"]` → exit 0
- `["git", "show", "697f080", "--stat", "--oneline"]` → exit 0
- `["git", "diff", "79d0891^..79d0891", "--", "README.md"]` → exit 0
- `["git", "show", "f25708b", "--", "CHANGELOG.md"]` → exit 0
- `["git", "log", "--oneline", "-3", "--", "CHANGELOG.md"]` → exit 0
- `["git", "show", "697f080", "--", "forgel_code/cli.py", "forgel_code/compat.py"]` → exit 0
- `["git", "show", "c505a24", "--stat", "--oneline"]` → exit 0
- `["grep", "-rn", "-e", "stub_engine/install.sh", "-e", "stub_engine.py", "-e", "install_acquisition", "tests"]` → exit 0
- `["git", "show", "79d0891^:tests/test_install.py"]` → exit 0
- `["git", "blame", "-L", "95,125", "--date=short", "--", "README.md"]` → exit 0
- `["git", "blame", "-L", "180,195", "--date=short", "--", "README.md"]` → exit 0
- `["grep", "-rn", "-e", "version_report", "-e", "report_version", "forgel_code", "tests"]` → exit 0
- `["git", "log", "--oneline", "-5", "--", "tests/test_version_report.py"]` → exit 0
- `["git", "show", "--stat", "--oneline", "bc5a3be"]` → exit 0
- `["git", "show", "--stat", "--oneline", "bc13e6e"]` → exit 0
- `["git", "show", "bc13e6e", "--", "forgel_code/cli.py", "forgel_code/__init__.py"]` → exit 0
- `["grep", "-n", "-e", "STUB", "-e", "stub_engine", "tests/test_install.py", "tests/test_install_engine.py", "tests/test_install_acquisition.py"]` → exit 0
- `["grep", "-n", "-e", "MIN_ENGINE", "-e", "minimum", "install.sh"]` → exit 0
- `["grep", "-rn", "-e", "minimum", "tests/test_cli.py", "tests/test_cli_extra.py", "tests/test_packaging.py", "tests/test_version_report.py", "tests/test_install.py"]` → exit 0
- `["git", "show", "697f080", "--", "tests/test_cli.py", "tests/test_cli_extra.py", "tests/test_packaging.py", "tests/test_version_report.py", "README.md"]` → exit 0
- `["grep", "-rn", "-e", "version", "-n", "install.sh"]` → exit 0
- `["grep", "-rn", "-e", "--version", "docs/engine-contract.md"]` → exit 1
- `["grep", "-rn", "-e", "forgel-code %s", "-e", "--version", "tests/test_cli.py", "tests/test_cli_extra.py", "tests/test_packaging.py", "tests/test_version_report.py", "tests/test_install.py", "tests/test_engine_confirmation.py"]` → exit 0
- `["git", "blame", "-L", "498,512", "--date=short", "--", "tests/test_install.py"]` → exit 0
- `["git", "log", "-S", "names_the_engine_floor", "--oneline", "--", "tests/test_version_report.py"]` → exit 0
- `["grep", "-n", "-e", "human-readable", "-e", "human readable", "-e", "--version", "CHANGELOG.md"]` → exit 0
- `["git", "log", "-S", "human-readable", "--oneline", "--", "CHANGELOG.md"]` → exit 0
- `["git", "show", "3d3ab026:tests/test_install.py"]` → exit 0
- `["grep", "-rn", "-e", "minimum supported engine version:", "forgel_code", "tests", "README.md"]` → exit 0
- `["grep", "-rn", "-e", "together with the minimum", "-e", "splitlines()[0]", "tests", "README.md"]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "log", "--oneline", "--diff-filter=D", "--name-only", "-15"]` → exit 0
- `["git", "log", "--oneline", "--", "tests/engine/ENGINE.md"]` → exit 0
- `["grep", "-rn", "-E", "-e", "README", "-e", "readme", "-e", "\\\\.md", "tests", "--include=*.py"]` → exit 0
- `["grep", "-rn", "-e", "install.sh", "tests/test_readme", "--include=*.py"]` → exit 1
- `["git", "diff"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_version_report", "tests.test_cli", "tests.test_cli_extra", "tests.test_packaging", "tests.test_install_engine", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["git", "log", "--oneline", "-8"]` → exit 0
- `["git", "ls-files", "docs"]` → exit 0
- `["grep", "-n", "-e", "version", "-e", "json", "-e", "minimum", "-e", "engine_floor", "forgel_code/cli.py"]` → exit 0
- `["git", "show", "d51e06a:forgel_code/cli.py"]` → exit 0
- `["git", "ls-files", "forgel_code"]` → exit 0
- `["git", "status", "--porcelain", "--untracked-files=all", "--ignored"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "ls-files", "tests"]` → exit 0
- `["git", "log", "-S", "names_the_engine_floor", "--oneline", "--all"]` → exit 0
- `["git", "log", "-S", "version_requested", "--oneline", "--", "forgel_code/cli.py"]` → exit 0
- `["git", "show", "--stat", "--oneline", "d3a25ef"]` → exit 0
- `["git", "show", "f25708b:forgel_code/cli.py", "--", "x"]` → exit 0
- `["git", "show", "bc13e6e", "--", "forgel_code/cli.py", "forgel_code/__init__.py", "tests/test_version_report.py"]` → exit 0
- `["grep", "-rn", "-e", "version_report", "-e", "--version", "forgel_code", "tests", "install.sh", "README.md", "CHANGELOG.md", "_build_backend.py", "pyproject.toml"]` → exit 0
- `["git", "show", "d3a25ef", "--", "README.md", "CHANGELOG.md", "tests/test_version_report.py", "tests/test_install.py", "tests/test_cli.py"]` → exit 0
- `["git", "show", "d3a25ef", "--", "tests/test_cli_extra.py", "tests/test_packaging.py"]` → exit 0
- `["grep", "-n", "installed", "install.sh"]` → exit 0
- `["grep", "-n", "-A", "8", "_declared_minimum", "tests/test_install.py"]` → exit 0
- `["grep", "-rn", "--include=*.py", "--include=*.md", "--include=*.sh", "-e", "version --json", "-e", "version_report", "-e", "minimum_engine_version", "-e", "forgel_code_version", "forgel_code", "tests", "README.md", "CHANGELOG.md", "docs", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_version_report", "tests.test_cli", "tests.test_cli_extra", "tests.test_packaging", "tests.test_engine_confirmation", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0
- `["git", "status", "--porcelain"]` → exit 0
- `["grep", "-n", "engine-contract", "README.md"]` → exit 0
- `["git", "ls-files", "--error-unmatch", "docs/engine-contract.md"]` → exit 0
- `["git", "diff"]` → exit 0
- `["grep", "-rln", "-E", "README|\\.md['\\\"]|read_text.*md", "tests", "--include=*.py"]` → exit 0
- `["grep", "-n", "-E", "README|\\.md['\\\"]|read_text.*md", "tests/test_install_acquisition.py"]` → exit 0
- `["git", "log", "--diff-filter=D", "--name-only", "--format=%h %s", "-12"]` → exit 0
- `["git", "log", "--oneline", "--all", "--", "tests/engine/ENGINE.md"]` → exit 0
- `["git", "log", "--oneline", "-4", "--", "tests/test_install_acquisition.py", "tests/test_install_engine.py", "tests/stub_engine/install.sh", "install.sh", "docs/engine-contract.md"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests"]` → exit 0

## Final Test Output

```
..................................................................................................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 418 tests in 386.312s

OK

```

## Actions

- bash: git status --porcelain; echo '--- log'; git log --oneline -8; echo '--- contract'; ls -la docs/ 2>/dev/null — Assess the current working tree and whether docs/engine-contract.md exists.
- bash: grep -n -e 'version' -e 'json' -e 'minimum' forgel_code/cli.py | head -60 — Inspect the current --version implementation in the client CLI.
- run: ['git', 'status', '--porcelain'] — Check the current working tree state.
- run: ['git', 'log', '--oneline', '-8'] — See recent commits to know what work is already committed.
- list_files — Check whether docs/engine-contract.md exists in the repository.
- run: ['git', 'ls-files', 'docs'] — List tracked docs files.
- run: ['grep', '-n', '-e', 'version', '-e', 'json', '-e', 'minimum', '-e', 'engine_floor', 'forgel_code/cli.py'] — Inspect the current --version implementation in the client CLI.
- run: ['git', 'show', 'd51e06a:forgel_code/cli.py'] — Compare with the CLI before the audit change that introduced the version report.
- run: ['git', 'ls-files', 'forgel_code'] — Confirm which client modules are tracked.
- run: ['git', 'status', '--porcelain', '--untracked-files=all', '--ignored'] — Check for untracked or ignored files in the working tree.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Establish the current pass/fail state of the repository gate.
- run: ['git', 'ls-files', 'tests'] — List tracked test files to compare with the working tree.
- read_file: forgel_code/__init__.py — Check where the version report is defined.
- read_file: forgel_code/cli.py — Read the current version-report implementation.
- run: ['git', 'log', '-S', 'names_the_engine_floor', '--oneline', '--all'] — Find when the engine-floor version test appeared.
- run: ['git', 'log', '-S', 'version_requested', '--oneline', '--', 'forgel_code/cli.py'] — Find when the custom version report was introduced.
- run: ['git', 'show', '--stat', '--oneline', 'd3a25ef'] — See what the previous attempt committed.
- run: ['git', 'show', 'f25708b:forgel_code/cli.py', '--', 'x'] — placeholder
- run: ['git', 'show', 'bc13e6e', '--', 'forgel_code/cli.py', 'forgel_code/__init__.py', 'tests/test_version_report.py'] — See what the earlier accepted minimum-version task added to the client.
- run: ['grep', '-rn', '-e', 'version_report', '-e', '--version', 'forgel_code', 'tests', 'install.sh', 'README.md', 'CHANGELOG.md', '_build_backend.py', 'pyproject.toml'] — Find every consumer and documentation of the version report and --version.
- run: ['git', 'show', 'd3a25ef', '--', 'README.md', 'CHANGELOG.md', 'tests/test_version_report.py', 'tests/test_install.py', 'tests/test_cli.py'] — See exactly what the previous attempt changed in docs and tests.
- run: ['git', 'show', 'd3a25ef', '--', 'tests/test_cli_extra.py', 'tests/test_packaging.py'] — See the remaining version assertions the previous attempt changed.
- read_file: tests/test_engine_confirmation.py — Check how this test consumes the version report.
- read_file: tests/test_stub_contract.py — Check the stub contract test that mentions the version report.
- read_file: README.md — Read the client version and installation sections of the README.
- read_file: CHANGELOG.md — Read the unreleased changelog entries.
- read_file: tests/test_version_report.py — Read the full version report test to adapt it.
- read_file: tests/test_install.py — Read the launcher version assertions in the installer tests.
- read_file: install.sh — Check how the installer consumes the launcher --version output.
- read_file: tests/test_packaging.py — Read how the packaging test invokes --version.
- run: ['grep', '-n', 'installed', 'install.sh'] — Check every use of the launcher version output in the installer.
- read_file: tests/test_install.py — Read the local launcher version check in the installer tests.
- run: ['grep', '-n', '-A', '8', '_declared_minimum', 'tests/test_install.py'] — Check how the tests derive the declared minimum.
- read_file: tests/test_install.py — Check assertions on the installer's printed launcher version.
- read_file: tests/test_engine_confirmation.py — Read the imports and helpers of the engine confirmation tests.
- edit_file: forgel_code/cli.py — Report the engine floor from the declaration instead of the removed JSON report.
- edit_file: forgel_code/cli.py — Remove the undocumented JSON form and restore the human report that names the engine floor.
- edit_file: forgel_code/cli.py — Call the report without the removed machine-readable variant.
- read_file: forgel_code/__init__.py — Prepare to remove the now unused version report helper.
- edit_file: forgel_code/__init__.py — Drop the helper that only served the removed machine-readable version report.
- write_file: tests/test_version_report.py — Adapt the version report tests to the human report that names the engine floor and drops the JSON interface.
- edit_file: tests/test_engine_confirmation.py — Read the declared minimum from the human version report now that the JSON form is gone.
- edit_file: tests/test_engine_confirmation.py — Use the helper that parses the human version report.
- edit_file: tests/test_cli.py — Restore the assertion that the version output names the engine floor.
- edit_file: tests/test_cli_extra.py — Restore the engine floor assertion in the client smoke test.
- read_file: tests/test_cli.py — Read the version test before restoring the floor assertion.
- read_file: tests/test_cli_extra.py — Read the version smoke test before restoring the floor assertion.
- read_file: tests/test_packaging.py — Read the packaging version tests before restoring the first-line form.
- edit_file: tests/test_cli.py — Restore the assertion that the version output names the engine floor.
- edit_file: tests/test_cli_extra.py — Restore the engine floor assertion in the client smoke test.
- edit_file: tests/test_packaging.py — Read the client version from the first line of the restored two-line report.
- edit_file: tests/test_packaging.py — Read the client version from the first line of the restored two-line report.
- edit_file: tests/test_install.py — Restore the assertion that the installed launcher reports the engine floor too.
- edit_file: README.md — Document the single version output and drop the undocumented machine-readable form.
- edit_file: README.md — Keep the installation section consistent with the version output.
- edit_file: CHANGELOG.md — Drop the changelog entry for the removed machine-readable version report.
- run: ['grep', '-rn', '--include=*.py', '--include=*.md', '--include=*.sh', '-e', 'version --json', '-e', 'version_report', '-e', 'minimum_engine_version', '-e', 'forgel_code_version', 'forgel_code', 'tests', 'README.md', 'CHANGELOG.md', 'docs', 'install.sh'] — Verify no reference to the removed interface remains.
- run: ['python3', '-m', 'unittest', 'tests.test_version_report', 'tests.test_cli', 'tests.test_cli_extra', 'tests.test_packaging', 'tests.test_engine_confirmation', '-v'] — Run the affected client, packaging and version tests.
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests'] — Run the repository test gate after the rework.
- run: ['git', 'status', '--porcelain'] — Confirm the rework touched only the intended files.
- run: ['grep', '-n', 'engine-contract', 'README.md'] — Verify the documentation link points at the tracked engine contract document.
- run: ['git', 'ls-files', '--error-unmatch', 'docs/engine-contract.md'] — Confirm the linked document is part of the repository.
- run: ['git', 'diff'] — Review the complete rework diff before finishing.
- read_file: docs/engine-contract.md — Verify the linked engine contract document is present and substantive.
- run: ['grep', '-rln', '-E', 'README|\\.md[\'\\"]|read_text.*md', 'tests', '--include=*.py'] — Confirm no automated check reads documentation text.
- run: ['grep', '-n', '-E', 'README|\\.md[\'\\"]|read_text.*md', 'tests/test_install_acquisition.py'] — Check the documentation-related match in the acquisition test.
- run: ['git', 'log', '--diff-filter=D', '--name-only', '--format=%h %s', '-12'] — Identify the files this task deleted, for the change report.
- run: ['git', 'log', '--oneline', '--all', '--', 'tests/engine/ENGINE.md'] — Check whether the engine contract notes file was ever committed.
- run: ['git', 'log', '--oneline', '-4', '--', 'tests/test_install_acquisition.py', 'tests/test_install_engine.py', 'tests/stub_engine/install.sh', 'install.sh', 'docs/engine-contract.md'] — Confirm which installer files belong to this task's change.
