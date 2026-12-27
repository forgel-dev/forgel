# Agent Run: Ship the SDK with the Forgel Code installer

- Task: `20261226223742_ship-the-sdk-with-the-forgel-code-instal`
- Status: `done`
- Repository: `code`
- Steps: 48
- Finished: 2026-12-27T04:10:11+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Configuration form for the SDK source is FORGEL_SDK_SOURCE, accepting a local SDK copy (source directory, archive or wheel) or a remote repository source (default https://github.com/forgel-dev/sdk), mirroring FORGEL_ENGINE_SOURCE.
- The client's declared SDK requirement is read from the prepared client's dist-info METADATA Requires-Dist entry, which the build backend derives from pyproject.toml's single declaration.
- Local SDK copies are installed with pip --no-index --no-deps --no-build-isolation into the private stage; test fixtures represent a released SDK as a wheel and as an offline source tree, built from the SDK installed as the client's declared runtime dependency.
- Removing a client installed together with the engine keeps existing removal semantics: only the client's own files are removed from the shared environment, leaving the engine working and the SDK in place.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 48
- Estimated input tokens (all calls): 4911152
- Provider input/output tokens: 6311590 / 71873
- Provider cache hit/miss tokens: 6187520 / 124070
- Estimated prompt at the end: 145495 tokens
- State: not needed

## Specification (`docs/program/specs/20261226223742_ship-the-sdk-with-the-forgel-code-instal.md`)

# Task Spec: Ship the SDK with the Forgel Code installer

## Document Information

| Field | Value |
|-------|-------|
| Feature | Ship the SDK with the Forgel Code installer |
| Project | — |
| Task | `20261226223742_ship-the-sdk-with-the-forgel-code-instal` |
| Plan | `20261226213635_forgel-code-in-its-existing-repository-c` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T22:37:42+00:00 |
| Source | Plan `20261226213635_forgel-code-in-its-existing-repository-c` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code now depends on the SDK of the daemon API, but the client's one-command installation still knows only the client (and the optional paired engine): it prepares and places the client alone into the environment the installation owns. Without the installation shipping the SDK, a fresh installation leaves a client that cannot perform any client operation, or forces the owner into manual package and environment steps that the recorded decision D-105 forbids and that the owner has repeatedly refused (D-024, D-027).

**Outcome:** One installation run of Forgel Code places the client together with the SDK it depends on into the isolated dependency environment the installation creates and owns — the client's own environment for a client-only installation, or the shared engine environment for a paired installation — so the installation leaves a working client that starts from a new terminal with no manual package, environment or activation step. The SDK is taken from a released version and never from an unreleased default branch, and a locally supplied SDK copy lets the whole installation complete with no network access. Only an SDK release that satisfies the version the client requires is placed; an unsatisfying or unobtainable SDK fails the run with a clear report and leaves any earlier working installation untouched at its previous versions. The SDK brings no engine and the client-only installation still installs no engine; repeated installation, update, removal, command-search-path handling and restarting a running background service behave exactly as before. The client's own checks prove that the installed client runs with the SDK present and that the installation stays self-contained.

## Product Intent

Forgel ships as an installed pair of components: the engine, owned by the engine repository, and Forgel Code in the client repository, which is a thin terminal client over the daemon API and therefore needs the SDK. Recorded decision D-105 makes installation one self-contained action: every dependency the installed components need is placed automatically into an isolated environment the installation owns, nothing relies on the system interpreter or globally installed packages, and the owner never performs a manual dependency or environment step. The SDK is a separate project component with no runtime dependencies and no engine inside it; the engine command line remains the engine's own interface (D-127, D-139). This task delivers the installation half of that intent: the Forgel Code installation ships the SDK.

## User Experience

The owner runs the single installation action of Forgel Code. The run prepares and checks what it needs in private before touching the machine, then places the client and the SDK it depends on into the dependency environment the installation owns, obtains a compatible released SDK when the client requires one, and reports the client version together with the SDK version it placed or kept. The owner opens a new terminal and runs the client command; it starts and uses the SDK from the installed environment with no activation, no extra installation of packages and no written-down environment location. Running the same installation again changes nothing; installing a newer client version replaces the client and, when it needs a newer SDK, the SDK, so no older copy stays selected. An installation that cannot obtain or prepare a compatible SDK ends as a clear failure that names the required version, the version found or offered and the next step, reports no installed state, and leaves the previous installation working. Removing a client installed alone removes its environment together with the SDK while keeping the owner's project data; removing a client installed together with the engine leaves the engine working.

## Roadmap

—

## Goals

- One installation run of Forgel Code leaves a working client together with the SDK it needs in the dependency environment the installation owns.
- The installed client finds the SDK only in that installed environment, with no reliance on system interpreters, user sites or globally installed packages.
- The SDK is taken from a released version, installs with no network access from a local copy, and only a compatible SDK version satisfying the client's requirement is placed.
- Repeats, updates, removal, command-search-path handling, restoration after failure and restarting of a running background service keep the behaviour they have today, and a client-only installation still installs no engine.
- The client's own checks prove the installed client runs with the SDK present and the installation stays self-contained.

## Non-Goals

- Any change to the SDK itself, its packaging or its publishing — the SDK is a separate project component and its released surface is used as it is.
- Any change to the engine: its own installation, its daemon and its command line are used as they already are.
- Rewriting the client's client operations onto the SDK, remote daemon targeting, slash commands, terminal interface or streaming behaviour — delivered by other tasks of this release.
- User-facing documentation of SDK usage or of the terminal interface beyond what the installation itself reports while running.
- Creating or releasing new repositories, or any work outside the client repository.
- Changing how a client-only installation and a paired engine installation are chosen, or adding a new installation mode.
- Proving the real SDK against a real daemon and a real terminal from this task; that integration belongs to the product's declared installation and real-terminal verification run.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The engine and client installations automatically install all dependencies into a separate isolated environment they create and switch every installed executable and launcher — engine, client and daemon — to it; nothing relies on the system interpreter or globally installed packages; installation and update are one self-contained action with no manual dependency or environment steps and work right after installation. | Recorded user decision D-105 (owner message, requirement 3 of the 2026-12-17 request on native tool calling and installations). |
| — | The owner will not hand-edit configuration, for example the shell search path, or otherwise repair a misbehaving installation by hand; what is delivered must work as shipped, including from a new terminal after installation. | Recorded user decisions D-024 and D-027 (owner: «Я НЕ БУДУ НИЧЕГО ДОПИСЫВАТЬ ЭТО НЕПРАВИЛЬНО СРАБОТАВШИЙ УСТАНОВЩИК — НУЖНО ЕГО ЧИНИТЬ»). |
| — | Automated tests, guards and checks that read documentation files are forbidden; documentation correctness is established by review of the text. | Recorded user decision D-123 (earlier owner messages on the rule prohibiting documentation tests). |
| — | Client operations go through the daemon API and the SDK; the engine command line stays the engine's own interface with its daemon life-cycle operations, and the engine executable is used only for the daemon's life-cycle operations and the engine version report. | Recorded user decisions D-127 and D-139; recorded owner question q-24b0d1eda298, owner answer 'Engine binary stays for life-cycle and version only'. |
| — | Forgel Code remains in its own public repository `code` in the organization `forgel-dev`, alongside the engine in its own repository; the client imports nothing from the engine and the SDK pulls in no engine. | Recorded user decisions D-118 and D-128, and the release sizing statement for the SDK and Forgel Code releases. |

## Functional Requirements

- **FR-1**: One installation run of Forgel Code places the client together with the SDK it depends on into the isolated dependency environment the installation creates and owns — the client's own environment for a client-only installation and the shared engine environment for a paired installation — with no manual package, environment or activation step, and the installed client works immediately afterwards.
- **FR-2**: The installed client resolves the SDK only from the environment the installation owns; no system, user or globally installed package or interpreter is used for the SDK, and the installed client keeps running when every other package location on the machine is unavailable.
- **FR-3**: The installation takes the SDK from a released SDK version and never from an unreleased default branch; when a local copy of the SDK is supplied, the whole installation completes with no network access and leaves a working client with the SDK present.
- **FR-4**: Only an SDK release that satisfies the version requirement the client declares is placed; when no satisfying SDK is available or the SDK cannot be obtained or prepared, the run fails with a report naming the required version, the version found or offered and the step the owner can take next, and any earlier working installation keeps working at its previous versions.
- **FR-5**: A successful installation run states the SDK version it placed or kept, alongside the existing client, engine and background-service report, so the SDK in use is visible from the installation output.
- **FR-6**: Repeating the installation of the same versions leaves one installation, one dependency environment, one command-search-path entry and one SDK copy; installing a newer client version replaces the client and, when the SDK in place no longer satisfies the newly declared requirement, replaces the SDK so that no older SDK stays selected.
- **FR-7**: Removing a client installed alone removes the SDK together with the client-owned environment while keeping the owner's project data and unrelated files; removing a client installed together with the engine leaves the engine working, exactly as before.
- **FR-8**: A failure while obtaining, preparing or placing the SDK leaves the previous client and SDK working and the failed run reports no installed state.
- **FR-9**: Obtaining and placing the SDK installs no engine component: a client-only installation installs the client and the SDK and nothing of the engine, and only the existing paired installation installs an engine.
- **FR-10**: Every existing installation guarantee stays as it is: one installation action a newly started terminal picks up with no manual step, command-search-path handling and its fresh-shell check, idempotent repeats, restoration after a failed run, removal behaviour, and moving a running background service onto the newly installed copy only in the paired installation while the client-only installation touches neither the engine nor its service.
- **FR-11**: The client's own checks demonstrate the new installation behaviour entirely from locally supplied inputs, with nothing from outside the client repository required to be present.

## User Stories

- As the owner, I want one installation action to leave Forgel Code able to work with the SDK already in place, so that I never install packages or prepare an environment by hand.
- As the owner, I want a new terminal to find and run the installed client with its SDK without any environment step, so that the installation works as shipped.
- As the owner, I want an installation that cannot obtain a compatible SDK to fail clearly and leave my previous installation working, so that a failed run never breaks what I already had.
- As the owner, I want an installation from locally supplied copies to succeed with no network access, so that I can install or update on a machine without one.

## Acceptance Criteria

- **AC-1**: After one installation run the installed client runs from the environment the installation owns and finds the SDK in that same environment; with every other package location on the machine made unusable the installed client still finds the SDK and runs.
- **AC-2**: An installation carried out with locally supplied client and SDK copies completes with no network access and leaves a working client that uses the SDK from the environment the installation owns.
- **AC-3**: When the available SDK does not satisfy the version the client requires, the installation fails reporting the required version, the version found or offered and the next step, reports no installed state, and a previously working installation keeps working at its previous versions.
- **AC-4**: A client-only installation places the client and the SDK and installs nothing of the engine; a paired installation places the SDK in the shared environment so the client and the engine run from that one dependency set, and the SDK brings no engine of its own.
- **AC-5**: The successful run's output names the SDK version placed or kept, and the installed client resolves exactly that SDK version from the environment the installation owns.
- **AC-6**: Repeating the same installation leaves one dependency environment, one command-search-path entry and one SDK copy; installing a newer client version that requires a newer SDK leaves only the newly required SDK selected in the environment.
- **AC-7**: Removing a client installed alone removes the client-owned environment together with the SDK while the owner's project data and unrelated files remain; removing a combined client keeps the engine working in its environment.
- **AC-8**: A failed SDK step leaves the previous client and SDK working and reports no installed state, so the installation stays usable at its previous versions.
- **AC-9**: From a newly started terminal the installed client starts and uses the SDK with no manual environment, activation or package step.
- **AC-10**: The paired installation still moves a running background service onto the newly installed engine copy, and the client-only installation touches neither the engine nor its running service.
- **AC-11**: The client's own checks demonstrate the SDK installation behaviour entirely from locally supplied inputs, including the unsatisfying-SDK failure with the previous installation restored and the no-network installation.

## Work Packages

### 1. The SDK is present in the installation and chosen by the client's requirement
- One installation run of Forgel Code places the client together with the SDK it depends on into the isolated dependency environment the installation creates and owns — the client's own environment for a client-only installation and the shared engine environment for a paired installation — with no manual package, environment or activation step, and the installed client works immediately afterwards.
- The installed client resolves the SDK only from the environment the installation owns; no system, user or globally installed package or interpreter is used for the SDK, and the installed client keeps running when every other package location on the machine is unavailable.
- The installation takes the SDK from a released SDK version and never from an unreleased default branch; when a local copy of the SDK is supplied, the whole installation completes with no network access and leaves a working client with the SDK present.
- Only an SDK release that satisfies the version requirement the client declares is placed; when no satisfying SDK is available or the SDK cannot be obtained or prepared, the run fails with a report naming the required version, the version found or offered and the step the owner can take next, and any earlier working installation keeps working at its previous versions.
- After one installation run the installed client runs from the environment the installation owns and finds the SDK in that same environment; with every other package location on the machine made unusable the installed client still finds the SDK and runs.
- An installation carried out with locally supplied client and SDK copies completes with no network access and leaves a working client that uses the SDK from the environment the installation owns.
- When the available SDK does not satisfy the version the client requires, the installation fails reporting the required version, the version found or offered and the next step, reports no installed state, and a previously working installation keeps working at its previous versions.
- A client-only installation places the client and the SDK and installs nothing of the engine; a paired installation places the SDK in the shared environment so the client and the engine run from that one dependency set, and the SDK brings no engine of its own.

### 2. The installation reports, repeats, updates, removes and restores the SDK
- A successful installation run states the SDK version it placed or kept, alongside the existing client, engine and background-service report, so the SDK in use is visible from the installation output.
- Repeating the installation of the same versions leaves one installation, one dependency environment, one command-search-path entry and one SDK copy; installing a newer client version replaces the client and, when the SDK in place no longer satisfies the newly declared requirement, replaces the SDK so that no older SDK stays selected.
- Removing a client installed alone removes the SDK together with the client-owned environment while keeping the owner's project data and unrelated files; removing a client installed together with the engine leaves the engine working, exactly as before.
- A failure while obtaining, preparing or placing the SDK leaves the previous client and SDK working and the failed run reports no installed state.
- The successful run's output names the SDK version placed or kept, and the installed client resolves exactly that SDK version from the environment the installation owns.
- Repeating the same installation leaves one dependency environment, one command-search-path entry and one SDK copy; installing a newer client version that requires a newer SDK leaves only the newly required SDK selected in the environment.
- Removing a client installed alone removes the client-owned environment together with the SDK while the owner's project data and unrelated files remain; removing a combined client keeps the engine working in its environment.
- A failed SDK step leaves the previous client and SDK working and reports no installed state, so the installation stays usable at its previous versions.

### 3. Boundaries and preserved installation guarantees
- Obtaining and placing the SDK installs no engine component: a client-only installation installs the client and the SDK and nothing of the engine, and only the existing paired installation installs an engine.
- Every existing installation guarantee stays as it is: one installation action a newly started terminal picks up with no manual step, command-search-path handling and its fresh-shell check, idempotent repeats, restoration after a failed run, removal behaviour, and moving a running background service onto the newly installed copy only in the paired installation while the client-only installation touches neither the engine nor its service.
- The client's own checks demonstrate the new installation behaviour entirely from locally supplied inputs, with nothing from outside the client repository required to be present.
- From a newly started terminal the installed client starts and uses the SDK with no manual environment, activation or package step.
- The paired installation still moves a running background service onto the newly installed engine copy, and the client-only installation touches neither the engine nor its running service.
- The client's own checks demonstrate the SDK installation behaviour entirely from locally supplied inputs, including the unsatisfying-SDK failure with the previous installation restored and the no-network installation.

## End-to-end Scope

—

## Scope Boundaries

- Installing the SDK together with Forgel Code into the dependency environment the installation creates and owns, in the same single installation run.
- Taking the SDK from a released SDK version, never from an unreleased default branch, and allowing a locally supplied SDK copy so the installation needs no network access.
- Enforcing the SDK version the client declares as its requirement, with a clear failure report and restoration of the previous installation when no compatible SDK is available.
- Reporting the SDK version placed or kept in the installation output.
- Keeping repeated installation, update, removal, command-search-path handling, restoration after failure and restarting of a running background service unchanged.
- The client's own checks proving the installed client runs with the SDK present and the installation stays self-contained.
- Any change to the SDK itself, its packaging or its publishing — the SDK is a separate project component and its released surface is used as it is.
- Any change to the engine: its own installation, its daemon and its command line are used as they already are.
- Rewriting the client's client operations onto the SDK, remote daemon targeting, slash commands, terminal interface or streaming behaviour — delivered by other tasks of this release.
- User-facing documentation of SDK usage or of the terminal interface beyond what the installation itself reports while running.
- Creating or releasing new repositories, or any work outside the client repository.
- Changing how a client-only installation and a paired engine installation are chosen, or adding a new installation mode.
- Proving the real SDK against a real daemon and a real terminal from this task; that integration belongs to the product's declared installation and real-terminal verification run.

## Risks

- If the client's declared SDK requirement is not honoured as a single source by the installation, the two can disagree and either place an unusable SDK or reject a usable one.
- A dependency resolution that reaches a package index on the network would break the self-contained, offline-capable installation; the installation must supply the SDK itself from its released source.
- In a paired installation the engine part may create or replace the shared dependency environment, so the SDK must be placed after that environment exists and must not be lost when the engine part replaces it.
- A restoration that puts back only the client files could leave a replaced SDK behind, so the previous client would run against an SDK it does not accept.
- Comparing an SDK release tag against the declared requirement can mis-order pre-release or tagged versions if the product's release ordering is not used.
- The client's own checks must not require the SDK repository to be present beside the client, so they use a locally supplied SDK copy while the real SDK is exercised only by the product's verification run; a divergence between the two is a gap to watch.
- If the SDK release available from its published source is missing or older than the client requires, every installation fails; that is the intended behaviour but will look like an installation defect until the SDK release matches the client's requirement.
- The existing installation output, fresh-shell check and background-service replacement paths are delicate; touching the preparation and placement steps can regress the new-terminal guarantee the owner explicitly refuses to repair by hand.
- Copies of the SDK placed into the shared environment may accumulate across versions; a repeat or update must leave exactly one selected SDK copy.

## Open Questions

- None.

## Assumptions

- The client declares the SDK as its runtime requirement, including the minimum SDK version it needs, in this release; the installation enforces that declared requirement. The declaration itself is delivered by another task of this release.
- The SDK is obtainable from its released source the same way the engine is obtained today, and the installation gains an explicit way to name a local or configured SDK copy; the exact configuration form is a reversible detail left to implementation.
- The SDK can be installed from a local copy with no network access and without a package index, so the installation can prepare and check it before touching the machine, mirroring how the client is prepared today.
- In a paired installation the SDK is placed in the one dependency environment the installation owns for the installed pair; in a client-only installation it is placed in the environment that installation owns.
- Version comparison follows the product's release ordering, so an SDK release tag and the plain version it names compare equal.
- Integration of the real SDK with a real daemon, a real terminal and a real installation is proven by the product's declared verification run; the client's own checks exercise the installation against a locally supplied SDK copy representing a released SDK.
- Removing a client installed together with the engine keeps today's rule of touching only the client's own files in the shared environment; removal semantics stay unchanged as the intent states.

## Related Documents

- README.md
- CHANGELOG.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification for shipping the SDK with the Forgel Code installation in the client repository.
- 1.1.0 — grouped requirements and acceptance criteria into three work packages of at most four acceptance criteria each, and removed implementation wording from the specification.
- 1.2.0 — gave every work package a title and kept the specification free of implementation detail.


## Summary

Shipped the daemon API SDK with the Forgel Code installer. install.sh now reads the SDK version requirement from the prepared client's own metadata (Requires-Dist), resolves the SDK from a released source (local copy via FORGEL_SDK_SOURCE or the latest release of the configured repository, never a default branch), prepares it privately with pip offline (--no-index, --no-deps), enforces the declared requirement before touching the machine, and places it into the dependency environment the installation owns (shared engine environment for paired installs, client-owned environment for --client-only). It reports the placed SDK version alongside the client/engine/worker report, replaces older SDK copies on update, saves and restores the previous SDK together with the previous client on failure (including after an engine environment replacement), removes the SDK with a client-only environment on uninstall, and leaves the engine untouched in paired installs. Failure reports name the required SDK version, the available version and the next step with no installed state reported. The installer guarantees (fresh-shell check, PATH block, repeats, worker replacement, engine acquisition) are preserved.

Tests: updated the installer test harness to supply a locally built released SDK copy through FORGEL_SDK_SOURCE instead of seeding environments from the interpreter wrapper, and added tests/test_install_sdk.py covering the shared/client-only placement, SDK resolution only from the owned environment, offline local copies (wheel and source directory), released remote source acquisition, requirement enforcement and unobtainable SDK failures with the previous installation preserved, rollback after failed placement (including after engine replacement), repeat/update leaving one selected SDK, removal behavior and the reported SDK version. Ran tests.test_install_sdk (13 tests), tests.test_install, tests.test_install_environment, tests.test_install_engine, tests.test_install_acquisition, tests.test_install_worker (126 tests), test_install_fresh_shell_answer/bounded_stop/timeout_verdict/check_cleanup (17 tests) and tests.test_release_audit_installed (20 tests), all passing.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `install.sh`
- `tests/test_install.py`
- `tests/test_install_sdk.py`

## Commands

- `["python3", "-c", "import sdk, importlib.metadata as m; print(getattr(sdk,'__version__',None)); print(m.version('sdk')); print(m.distribution('sdk').locate_file('')); print(m.metadata('sdk').get_all('Requires-Dist'))"]` → exit 0
- `["python3", "-c", "import sys, sdk, importlib.metadata as m; print(sys.executable); print(sys.prefix); print(sdk.__file__); d=m.distribution('sdk'); print(sorted(str(f) for f in (d.files or []))[:80]); print(d.metadata.get_all('Name'), d.metadata.get_all('Version'))"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print(sdk.__all__ if hasattr(sdk,'__all__') else 'no all'); print([n for n in dir(sdk) if not n.startswith('__')])"]` → exit 0
- `["python3", "-c", "import importlib.util; print(importlib.util.find_spec('setuptools') is not None); print(importlib.util.find_spec('wheel') is not None)"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_sdk", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "tests.test_install_environment", "tests.test_install_engine", "tests.test_install_acquisition", "tests.test_install_worker"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "tests.test_install_bounded_stop", "tests.test_install_timeout_verdict", "tests.test_check_cleanup"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_sdk.SdkInstallationTest.test_local_sdk_source_directory_installs_offline", "tests.test_install_sdk.SdkInstallationTest.test_sdk_comes_from_the_released_source_not_a_default_branch", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_sdk.SdkInstallationTest.test_failed_placement_after_an_engine_replacement_restores_previous_sdk", "-v"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_sdk"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "py_compile", "tests/test_install.py", "tests/test_install_sdk.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_sdk", "tests.test_install"]` → exit 0

## Final Test Output

```
running tests.test_install_sdk.SdkInstallationTest.test_client_only_places_client_and_sdk_and_no_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_client_only_places_client_and_sdk_and_no_engine", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_client_only_places_client_and_sdk_and_no_engine (3.662s)
FORGEL_TEST_EVENT {"duration": 3.662397, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_client_only_places_client_and_sdk_and_no_engine", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_combined_install_places_sdk_in_the_shared_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_combined_install_places_sdk_in_the_shared_environment", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_combined_install_places_sdk_in_the_shared_environment (4.493s)
FORGEL_TEST_EVENT {"duration": 4.492808, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_combined_install_places_sdk_in_the_shared_environment", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_failed_placement_after_an_engine_replacement_restores_previous_sdk", "type": "test_start"}
running tests.test_install_sdk.SdkInstallationTest.test_failed_placement_after_an_engine_replacement_restores_previous_sdk
passed tests.test_install_sdk.SdkInstallationTest.test_failed_placement_after_an_engine_replacement_restores_previous_sdk (8.357s)
FORGEL_TEST_EVENT {"duration": 8.356686, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_failed_placement_after_an_engine_replacement_restores_previous_sdk", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_failed_placement_restores_the_previous_client_and_sdk
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_failed_placement_restores_the_previous_client_and_sdk", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_failed_placement_restores_the_previous_client_and_sdk (7.549s)
FORGEL_TEST_EVENT {"duration": 7.54852, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_failed_placement_restores_the_previous_client_and_sdk", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_local_sdk_copy_installs_with_no_network_access
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_local_sdk_copy_installs_with_no_network_access", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_local_sdk_copy_installs_with_no_network_access (4.393s)
FORGEL_TEST_EVENT {"duration": 4.392745, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_local_sdk_copy_installs_with_no_network_access", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_local_sdk_source_directory_installs_offline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_local_sdk_source_directory_installs_offline", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_local_sdk_source_directory_installs_offline (3.799s)
FORGEL_TEST_EVENT {"duration": 3.799249, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_local_sdk_source_directory_installs_offline", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_removing_a_client_installed_alone_removes_sdk_with_its_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_removing_a_client_installed_alone_removes_sdk_with_its_environment", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_removing_a_client_installed_alone_removes_sdk_with_its_environment (3.506s)
FORGEL_TEST_EVENT {"duration": 3.506225, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_removing_a_client_installed_alone_removes_sdk_with_its_environment", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_removing_a_combined_client_keeps_the_engine_working
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_removing_a_combined_client_keeps_the_engine_working", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_removing_a_combined_client_keeps_the_engine_working (4.465s)
FORGEL_TEST_EVENT {"duration": 4.464752, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_removing_a_combined_client_keeps_the_engine_working", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_repeat_keeps_one_sdk_and_update_replaces_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_repeat_keeps_one_sdk_and_update_replaces_it", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_repeat_keeps_one_sdk_and_update_replaces_it (12.571s)
FORGEL_TEST_EVENT {"duration": 12.571091, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_repeat_keeps_one_sdk_and_update_replaces_it", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_sdk_comes_from_the_released_source_not_a_default_branch
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_sdk_comes_from_the_released_source_not_a_default_branch", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_sdk_comes_from_the_released_source_not_a_default_branch (4.087s)
FORGEL_TEST_EVENT {"duration": 4.087248, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_sdk_comes_from_the_released_source_not_a_default_branch", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_the_installed_client_resolves_sdk_only_from_the_owned_environment
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_the_installed_client_resolves_sdk_only_from_the_owned_environment", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_the_installed_client_resolves_sdk_only_from_the_owned_environment (4.609s)
FORGEL_TEST_EVENT {"duration": 4.608963, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_the_installed_client_resolves_sdk_only_from_the_owned_environment", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_unobtainable_sdk_fails_and_keeps_the_previous_installation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_unobtainable_sdk_fails_and_keeps_the_previous_installation", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_unobtainable_sdk_fails_and_keeps_the_previous_installation (5.318s)
FORGEL_TEST_EVENT {"duration": 5.31843, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_unobtainable_sdk_fails_and_keeps_the_previous_installation", "type": "test_finish"}
running tests.test_install_sdk.SdkInstallationTest.test_unsatisfying_sdk_fails_and_keeps_the_previous_installation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install_sdk.SdkInstallationTest.test_unsatisfying_sdk_fails_and_keeps_the_previous_installation", "type": "test_start"}
passed tests.test_install_sdk.SdkInstallationTest.test_unsatisfying_sdk_fails_and_keeps_the_previous_installation (6.058s)
FORGEL_TEST_EVENT {"duration": 6.057639, "status": "passed", "test": "tests.test_install_sdk.SdkInstallationTest.test_unsatisfying_sdk_fails_and_keeps_the_previous_installation", "type": "test_finish"}
running tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent", "type": "test_start"}
passed tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent (0.073s)
FORGEL_TEST_EVENT {"duration": 0.072779, "status": "passed", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_is_idempotent", "type": "test_finish"}
running tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker", "type": "test_start"}
passed tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049581, "status": "passed", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_preserves_orphan_end_marker", "type": "test_finish"}
running tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block", "type": "test_start"}
passed tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block (0.049s)
FORGEL_TEST_EVENT {"duration": 0.049499, "status": "passed", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_removes_only_wellformed_block", "type": "test_finish"}
running tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged", "type": "test_start"}
passed tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged (0.040s)
FORGEL_TEST_EVENT {"duration": 0.040126, "status": "passed", "test": "tests.test_install.InstallerBlockRemovalTest.test_remove_profile_block_unmatched_start_marker_leaves_file_unchanged", "type": "test_finish"}
running tests.test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed", "type": "test_start"}
passed tests.test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed (4.588s)
FORGEL_TEST_EVENT {"duration": 4.588381, "status": "passed", "test": "tests.test_install.InstallerBoundedCheckTest.test_check_directory_is_owner_only_and_then_removed", "type": "test_finish"}
running tests.test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry", "type": "test_start"}
passed tests.test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry (3.874s)
FORGEL_TEST_EVENT {"duration": 3.874129, "status": "passed", "test": "tests.test_install.InstallerBoundedCheckTest.test_failed_check_leaves_no_temporary_entry", "type": "test_finish"}
running tests.test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded", "type": "test_start"}
passed tests.test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded (7.040s)
FORGEL_TEST_EVENT {"duration": 7.040079, "status": "passed", "test": "tests.test_install.InstallerBoundedCheckTest.test_shell_that_ignores_the_stop_is_still_bounded", "type": "test_finish"}
running tests.test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry", "type": "test_start"}
passed tests.test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry (4.210s)
FORGEL_TEST_EVENT {"duration": 4.210261, "status": "passed", "test": "tests.test_install.InstallerBoundedCheckTest.test_successful_check_leaves_no_temporary_entry", "type": "test_finish"}
running tests.test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success", "type": "test_start"}
passed tests.test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success (5.034s)
FORGEL_TEST_EVENT {"duration": 5.034207, "status": "passed", "test": "tests.test_install.InstallerBoundedTimeoutDecisionTest.test_a_decision_that_never_arrives_is_not_a_success", "type": "test_finish"}
running tests.test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success", "type": "test_start"}
passed tests.test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success (4.988s)
FORGEL_TEST_EVENT {"duration": 4.987674, "status": "passed", "test": "tests.test_install.InstallerBoundedTimeoutDecisionTest.test_shell_that_outlives_the_limit_never_reports_success", "type": "test_finish"}
running tests.test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout", "type": "test_start"}
passed tests.test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout (0.007s)
running tests.test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path
FORGEL_TEST_EVENT {"duration": 0.006732, "status": "passed", "test": "tests.test_install.InstallerBoundedToolsTest.test_install_sh_never_invokes_gnu_timeout", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path", "type": "test_start"}
passed tests.test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path (4.409s)
FORGEL_TEST_EVENT {"duration": 4.408796, "status": "passed", "test": "tests.test_install.InstallerBoundedToolsTest.test_install_succeeds_with_a_failing_timeout_first_on_path", "type": "test_finish"}
running tests.test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too", "type": "test_start"}
passed tests.test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too (3.998s)
FORGEL_TEST_EVENT {"duration": 3.998096, "status": "passed", "test": "tests.test_install.InstallerOptOutTest.test_legacy_opt_out_name_is_honoured_too", "type": "test_finish"}
running tests.test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched", "type": "test_start"}
passed tests.test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched (4.006s)
FORGEL_TEST_EVENT {"duration": 4.006169, "status": "passed", "test": "tests.test_install.InstallerOptOutTest.test_opt_out_leaves_the_profile_untouched", "type": "test_finish"}
running tests.test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories", "type": "test_start"}
passed tests.test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002232, "status": "passed", "test": "tests.test_install.InstallerOptOutTest.test_opt_out_writes_nothing_outside_the_target_directories", "type": "test_finish"}
running tests.test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile", "type": "test_start"}
passed tests.test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile (8.238s)
FORGEL_TEST_EVENT {"duration": 8.238266, "status": "passed", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_install_rerun_then_uninstall_preserves_profile", "type": "test_finish"}
running tests.test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable", "type": "test_start"}
passed tests.test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable (8.254s)
FORGEL_TEST_EVENT {"duration": 8.254035, "status": "passed", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_profile_with_a_final_newline_is_byte_stable", "type": "test_finish"}
running tests.test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable", "type": "test_start"}
passed tests.test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable (8.274s)
FORGEL_TEST_EVENT {"duration": 8.274206, "status": "passed", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_profile_without_a_final_newline_is_byte_stable", "type": "test_finish"}
running tests.test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines", "type": "test_start"}
passed tests.test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines (8.219s)
FORGEL_TEST_EVENT {"duration": 8.218629, "status": "passed", "test": "tests.test_install.InstallerProfileByteStabilityTest.test_repeated_install_does_not_accumulate_blank_lines", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once (0.048s)
FORGEL_TEST_EVENT {"duration": 0.048471, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_override_naming_a_standard_profile_is_cleaned_once", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023129, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_leaves_a_marker_free_override_profile_alone", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left (3.980s)
FORGEL_TEST_EVENT {"duration": 3.979757, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_a_failed_install_left", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile (0.042s)
FORGEL_TEST_EVENT {"duration": 0.042417, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_from_the_override_profile", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed (4.294s)
FORGEL_TEST_EVENT {"duration": 4.294056, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_removes_the_block_of_an_override_that_installed", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile (0.016s)
FORGEL_TEST_EVENT {"duration": 0.01648, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_tolerates_a_missing_override_profile", "type": "test_finish"}
running tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile", "type": "test_start"}
passed tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile (0.042s)
FORGEL_TEST_EVENT {"duration": 0.04198, "status": "passed", "test": "tests.test_install.InstallerProfileOverrideUninstallTest.test_uninstall_without_the_override_cleans_the_standard_profile", "type": "test_finish"}
running tests.test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.337831, "status": "passed", "test": "tests.test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists", "type": "test_finish"}
passed tests.test_install.InstallerShellDetectionTest.test_bash_creates_a_bash_profile_when_none_exists (4.338s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile", "type": "test_start"}
running tests.test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile
passed tests.test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile (4.284s)
FORGEL_TEST_EVENT {"duration": 4.284366, "status": "passed", "test": "tests.test_install.InstallerShellDetectionTest.test_bash_uses_an_existing_bash_profile", "type": "test_finish"}
running tests.test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns", "type": "test_start"}
passed tests.test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns (4.323s)
FORGEL_TEST_EVENT {"duration": 4.323151, "status": "passed", "test": "tests.test_install.InstallerShellDetectionTest.test_unknown_shell_writes_profile_and_warns", "type": "test_finish"}
running tests.test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc", "type": "test_start"}
passed tests.test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc (4.698s)
FORGEL_TEST_EVENT {"duration": 4.697902, "status": "passed", "test": "tests.test_install.InstallerShellDetectionTest.test_unset_shell_puts_the_block_in_zshrc", "type": "test_finish"}
running tests.test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc", "type": "test_start"}
passed tests.test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc (4.576s)
FORGEL_TEST_EVENT {"duration": 4.57556, "status": "passed", "test": "tests.test_install.InstallerShellDetectionTest.test_zsh_without_shell_puts_the_block_in_zshrc", "type": "test_finish"}
running tests.test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path", "type": "test_start"}
passed tests.test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path (3.927s)
FORGEL_TEST_EVENT {"duration": 3.927092, "status": "passed", "test": "tests.test_install.InstallerTest.test_failed_verification_reports_file_block_shell_and_path", "type": "test_finish"}
running tests.test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced", "type": "test_start"}
passed tests.test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced (4.258s)
FORGEL_TEST_EVENT {"duration": 4.258391, "status": "passed", "test": "tests.test_install.InstallerTest.test_guard_keeps_one_entry_when_several_profiles_are_sourced", "type": "test_finish"}
running tests.test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory", "type": "test_start"}
passed tests.test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory (4.381s)
FORGEL_TEST_EVENT {"duration": 4.381119, "status": "passed", "test": "tests.test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory", "type": "test_finish"}
running tests.test_install.InstallerTest.test_install_exits_zero_and_prints_the_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_install_exits_zero_and_prints_the_version", "type": "test_start"}
passed tests.test_install.InstallerTest.test_install_exits_zero_and_prints_the_version (0.002s)
FORGEL_TEST_EVENT {"duration": 0.002018, "status": "passed", "test": "tests.test_install.InstallerTest.test_install_exits_zero_and_prints_the_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check", "type": "test_start"}
running tests.test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check
passed tests.test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check (0.002s)
running tests.test_install.InstallerTest.test_launcher_prints_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.001735, "status": "passed", "test": "tests.test_install.InstallerTest.test_install_reports_the_shell_profile_and_the_fresh_check", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_launcher_prints_the_installed_version", "type": "test_start"}
passed tests.test_install.InstallerTest.test_launcher_prints_the_installed_version (0.128s)
FORGEL_TEST_EVENT {"duration": 0.128193, "status": "passed", "test": "tests.test_install.InstallerTest.test_launcher_prints_the_installed_version", "type": "test_finish"}
running tests.test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install", "type": "test_start"}
passed tests.test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install (0.021s)
FORGEL_TEST_EVENT {"duration": 0.021242, "status": "passed", "test": "tests.test_install.InstallerTest.test_login_shell_resolves_forgel_code_after_install", "type": "test_finish"}
running tests.test_install.InstallerTest.test_missing_interpreter_fails_with_a_message
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_missing_interpreter_fails_with_a_message", "type": "test_start"}
passed tests.test_install.InstallerTest.test_missing_interpreter_fails_with_a_message (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020235, "status": "passed", "test": "tests.test_install.InstallerTest.test_missing_interpreter_fails_with_a_message", "type": "test_finish"}
running tests.test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin", "type": "test_start"}
passed tests.test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin (4.499s)
FORGEL_TEST_EVENT {"duration": 4.498743, "status": "passed", "test": "tests.test_install.InstallerTest.test_piped_install_does_not_read_the_script_from_stdin", "type": "test_finish"}
running tests.test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin", "type": "test_start"}
passed tests.test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin (4.407s)
FORGEL_TEST_EVENT {"duration": 4.406821, "status": "passed", "test": "tests.test_install.InstallerTest.test_piped_install_reads_the_script_from_stdin", "type": "test_finish"}
running tests.test_install.InstallerTest.test_profile_gets_one_marked_path_block
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_profile_gets_one_marked_path_block", "type": "test_start"}
passed tests.test_install.InstallerTest.test_profile_gets_one_marked_path_block (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001988, "status": "passed", "test": "tests.test_install.InstallerTest.test_profile_gets_one_marked_path_block", "type": "test_finish"}
running tests.test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification", "type": "test_start"}
passed tests.test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification (3.854s)
FORGEL_TEST_EVENT {"duration": 3.853974, "status": "passed", "test": "tests.test_install.InstallerTest.test_profile_the_login_shell_ignores_fails_verification", "type": "test_finish"}
running tests.test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry", "type": "test_start"}
passed tests.test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry (8.499s)
FORGEL_TEST_EVENT {"duration": 8.499019, "status": "passed", "test": "tests.test_install.InstallerTest.test_repeated_install_keeps_one_block_and_one_path_entry", "type": "test_finish"}
running tests.test_install.InstallerTest.test_script_is_executable_and_parses_with_sh
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_script_is_executable_and_parses_with_sh", "type": "test_start"}
passed tests.test_install.InstallerTest.test_script_is_executable_and_parses_with_sh (0.016s)
FORGEL_TEST_EVENT {"duration": 0.015512, "status": "passed", "test": "tests.test_install.InstallerTest.test_script_is_executable_and_parses_with_sh", "type": "test_finish"}
running tests.test_install.InstallerTest.test_second_run_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerTest.test_second_run_is_idempotent", "type": "test_start"}
passed tests.test_install.InstallerTest.test_second_run_is_idempotent (12.041s)
FORGEL_TEST_EVENT {"duration": 12.041432, "status": "passed", "test": "tests.test_install.InstallerTest.test_second_run_is_idempotent", "type": "test_finish"}
running tests.test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent", "type": "test_start"}
passed tests.test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent (0.254s)
FORGEL_TEST_EVENT {"duration": 0.253766, "status": "passed", "test": "tests.test_install.InstallerUninstallTest.test_repeated_uninstall_of_bashrc_is_idempotent", "type": "test_finish"}
running tests.test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile", "type": "test_start"}
passed tests.test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile (4.434s)
FORGEL_TEST_EVENT {"duration": 4.433782, "status": "passed", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_clears_every_candidate_profile", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile", "type": "test_start"}
running tests.test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile
passed tests.test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile (4.396s)
FORGEL_TEST_EVENT {"duration": 4.396038, "status": "passed", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_keeps_the_rest_of_the_profile", "type": "test_finish"}
running tests.test_install.InstallerUninstallTest.test_uninstall_removes_everything
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_removes_everything", "type": "test_start"}
passed tests.test_install.InstallerUninstallTest.test_uninstall_removes_everything (4.431s)
FORGEL_TEST_EVENT {"duration": 4.43145, "status": "passed", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_removes_everything", "type": "test_finish"}
running tests.test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc", "type": "test_start"}
passed tests.test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc (0.045s)
FORGEL_TEST_EVENT {"duration": 0.045091, "status": "passed", "test": "tests.test_install.InstallerUninstallTest.test_uninstall_removes_the_marked_block_from_bashrc", "type": "test_finish"}
running tests.test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported", "type": "test_start"}
passed tests.test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported (4.920s)
FORGEL_TEST_EVENT {"duration": 4.919838, "status": "passed", "test": "tests.test_install.InstallerWatchdogTest.test_hanging_login_shell_is_killed_and_reported", "type": "test_finish"}
running tests.test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version", "type": "test_start"}
passed tests.test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version (0.356s)
FORGEL_TEST_EVENT {"duration": 0.355989, "status": "passed", "test": "tests.test_install.PlainPipInstallTest.test_console_script_prints_the_installed_version", "type": "test_finish"}
running tests.test_install.PlainPipInstallTest.test_install_exits_zero
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.PlainPipInstallTest.test_install_exits_zero", "type": "test_start"}
passed tests.test_install.PlainPipInstallTest.test_install_exits_zero (0.000s)
running tests.test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements
FORGEL_TEST_EVENT {"duration": 5.7e-05, "status": "passed", "test": "tests.test_install.PlainPipInstallTest.test_install_exits_zero", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements", "type": "test_start"}
passed tests.test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000793, "status": "passed", "test": "tests.test_install.PlainPipInstallTest.test_install_needs_no_network_and_no_build_requirements", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version", "type": "test_start"}
running tests.test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version
passed tests.test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version (0.101s)
FORGEL_TEST_EVENT {"duration": 0.101146, "status": "passed", "test": "tests.test_install.PlainPipInstallTest.test_module_entry_point_prints_the_installed_version", "type": "test_finish"}

----------------------------------------------------------------------
Ran 69 tests in 244.713s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 69, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: install.sh
- read_file: pyproject.toml
- read_file: forgel_code/__init__.py
- read_file: install.sh
- read_file: install.sh
- read_file: _build_backend.py
- read_file: install.sh
- read_file: install.sh
- read_file: install.sh
- search_files: ^[a-zA-Z_]+\(\) @ install.sh — Outline installer functions to locate dependency placement steps.
- search_files: FORGEL_CODE_SOURCE|FORGEL_ENGINE_SOURCE|sdk|SDK @ tests/test_install.py — Find install test helpers and SDK references.
- search_files: def test_ @ tests/test_install.py — List existing install tests.
- read_file: install.sh
- read_file: install.sh
- read_file: install.sh
- read_file: install.sh
- read_file: install.sh
- read_file: install.sh
- search_files: sdk @ forgel_code — Find how the client imports the SDK.
- read_file: tests/test_install.py
- read_file: tests/stub_engine/install.sh
- read_file: tests/test_install.py
- read_file: tests/test_install.py
- read_file: tests/stub_engine/install.sh
- read_file: tests/test_install_environment.py
- search_files: _sdk_seeded_python|FORGEL_CODE_PYTHON|FORGEL_PYTHON @ tests — Find all uses of the SDK-seeding test harness.
- read_file: tests/test_install_acquisition.py
- read_file: tests/test_install_environment.py
- read_file: tests/test_install_environment.py
- read_file: tests/test_install_environment.py
- search_files: SDK|sdk @ forgel_code/__init__.py — Check whether the client declares a minimum SDK requirement.
- search_files: MIN_SDK|SDK_VERSION|sdk>=|sdk== @ . — Locate any SDK version requirement declaration.
- run: ['python3', '-c', "import sdk, importlib.metadata as m; print(getattr(sdk,'__version__',None)); print(m.version('sdk')); print(m.distribution('sdk').locate_file('')); print(m.metadata('sdk').get_all('Requires-Dist'))"] — Inspect the installed SDK version and metadata for the contract.
- search_files: sdk|SDK @ docs — Check contract docs for SDK repository and requirement declarations.
- search_files: sdk|SDK @ README.md — Check README references to SDK source and installation.
- run: ['python3', '-c', "import pathlib, importlib.util, importlib.metadata as m; s=pathlib.Path(list(importlib.util.find_spec('sdk').submodule_search_locations)[0]); print(sorted(str(p.relative_to(s)) for p in s.rglob('*') if p.is_file())[:60]); d=m.distribution('sdk'); print('meta:', d._path if hasattr(d,'_path') else d); print((d._path/'METADATA').read_text()[:1200] if hasattr(d,'_path') else '')"] — Inspect the installed SDK package layout and metadata to know its installable form.
- run: ['python3', '-c', "import sys, sdk, importlib.metadata as m; print(sys.executable); print(sys.prefix); print(sdk.__file__); d=m.distribution('sdk'); print(sorted(str(f) for f in (d.files or []))[:80]); print(d.metadata.get_all('Name'), d.metadata.get_all('Version'))"] — Identify the SDK distribution layout and how it can be supplied locally.
- read_file: tests/test_install_engine.py
- read_file: tests/test_install.py
- read_file: forgel_code/cli.py
- read_file: forgel_code/__main__.py
- search_files: ^from \.|^import  @ forgel_code/cli.py — See client import graph for sdk dependency at startup.
- read_file: tests/test_extras.py
- run: ['python3', '-c', "import importlib.metadata as m; d=m.distribution('sdk'); print(d.read_text('direct_url.json')); print(d.read_text('WHEEL')); print(d.read_text('METADATA'))"] — Inspect SDK distribution metadata to learn its released source form.
- run: ['python3', '-c', "import sdk, inspect; print(sdk.__all__ if hasattr(sdk,'__all__') else 'no all'); print([n for n in dir(sdk) if not n.startswith('__')])"] — Check the SDK public surface for fixture and compatibility constraints.
- search_files: SDK|sdk @ CHANGELOG.md — Read recorded release notes about the SDK requirement.
- read_file: CHANGELOG.md
- search_files: sdk|SDK @ releases — Find planning notes about SDK shipping and requirement declarations.
- search_files: version_compare|VERSION_HELPER|version ordering|alpha @ tests — Find existing tests of version ordering used by the installer.
- read_file: tests/test_minimum_engine.py
- read_file: tests/test_install.py
- run: ['python3', '-c', "import importlib.util; print(importlib.util.find_spec('setuptools') is not None); print(importlib.util.find_spec('wheel') is not None)"] — Check whether locally supplied source directories can build offline with setuptools.
- search_files: _installer_environment|_engine_environment|FORGEL_CODE_SOURCE|_sdk_seeded_python @ tests — Find all test modules that configure the installer environment.
- run: ["python3", "-m", "unittest", "tests.test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created"] — Confirm the baseline installation test passes before changes.
- read_file: forgel_code/daemon.py
- read_file: forgel_code/work_feed.py
- read_file: forgel_code/stream.py
- search_files: ^sdk\.|^[A-Za-z_]+ = sdk\. @ forgel_code — Check whether the client evaluates SDK attributes at import time.
- read_file: tests/test_release_audit_installed.py
- search_files: install\.sh|_clean_environment|_installer_environment|FORGEL_SDK @ tests — Find every test module invoking the installer.
- read_file: tests/test_install.py
- read_file: tests/test_release_audit_installed.py
- read_file: tests/test_install_fresh_shell_answer.py
- read_file: tests/test_install_worker.py
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- edit_file: install.sh
- search_files: import sdk|sdk @ tests/stub_engine/install.sh — Check whether the stub engine depends on the SDK.
- edit_file: tests/test_install.py
- edit_file: tests/test_install.py
- edit_file: tests/test_install.py
- bash: sh -n install.sh && echo OK — Check the modified installer parses as POSIX sh.
- bash: python3 -m unittest tests.test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created -v 2>&1 | tail -n 60 — Run one real installation test end to end after the installer change.
- run: ['sh', '-n', 'install.sh'] — Check the modified installer parses as POSIX sh.
- run: ['python3', '-m', 'unittest', 'tests.test_install_environment.SharedEnvironmentTest.test_the_client_runs_from_the_dependency_environment_it_created', '-v'] — Run one real installation test after the installer change.
- edit_file: tests/test_install.py
- edit_file: tests/test_install.py
- write_file: tests/test_install_sdk.py
- edit_file: tests/test_install_sdk.py
- edit_file: tests/test_install_sdk.py
- edit_file: tests/test_install_sdk.py
- edit_file: tests/test_install_sdk.py
- run: ['python3', '-m', 'unittest', 'tests.test_install_sdk', '-v'] — Verify all new SDK installation scenarios pass.
- run: ['python3', '-m', 'unittest', 'tests.test_install', 'tests.test_install_environment', 'tests.test_install_engine', 'tests.test_install_acquisition', 'tests.test_install_worker'] — Verify existing installation guarantees still pass with the SDK shipped.
- search_files: _sdk_seeded_python|FORGEL_SDK_SOURCE @ tests — Confirm no stale references to the removed seeding helper.
- run: ['python3', '-m', 'unittest', 'tests.test_install_fresh_shell_answer', 'tests.test_install_bounded_stop', 'tests.test_install_timeout_verdict', 'tests.test_check_cleanup'] — Verify shell-check and cleanup installer suites still pass after SDK staging.
- edit_file: tests/test_install_sdk.py
- edit_file: tests/test_install_sdk.py
- edit_file: tests/test_install_sdk.py
- edit_file: tests/test_install_sdk.py
- run: ['python3', '-m', 'unittest', 'tests.test_install_sdk.SdkInstallationTest.test_local_sdk_source_directory_installs_offline', 'tests.test_install_sdk.SdkInstallationTest.test_sdk_comes_from_the_released_source_not_a_default_branch', '-v'] — Verify local source-directory and released-remote SDK installation paths.
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed'] — Verify installer-dependent release audit scenarios still pass with the SDK installed.
- edit_file: tests/test_install_sdk.py
- run: ['python3', '-m', 'unittest', 'tests.test_install_sdk.SdkInstallationTest.test_failed_placement_after_an_engine_replacement_restores_previous_sdk', '-v'] — Verify previous SDK restoration after the engine replaces the shared environment.
- run: ['python3', '-m', 'unittest', 'tests.test_install_sdk'] — Run the complete SDK installation test module after the final addition.
- run: ['sh', '-n', 'install.sh'] — Final check that install.sh parses.
- run: ['python3', '-m', 'py_compile', 'tests/test_install.py', 'tests/test_install_sdk.py'] — Final syntax check of modified test modules.
