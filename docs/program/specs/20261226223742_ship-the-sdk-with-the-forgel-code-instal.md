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
