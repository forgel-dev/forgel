# Task Spec: Build and pin libsqlite3 from sources in the Docker images with a build-time version check

## Document Information

| Field | Value |
|-------|-------|
| Feature | Build and pin libsqlite3 from sources in the Docker images with a build-time version check |
| Project | — |
| Task | `20261225151842_build-and-pin-libsqlite3-from-sources-in` |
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

Both container images of the project — the image the engine runs in and the image built for the project's own checks and end-to-end runs — inherit the SQLite library supplied by their base image. That base image carries a SQLite release affected by the concurrent write-and-checkpoint corruption fixed in 3.51.3, so a write-ahead-log database written and checkpointed from different connections in different threads or processes can be corrupted; the corruption already happened in practice when the base image carried 3.46.1 and an index page overwrote the database header. Nothing in the image build notices or prevents this: no SQLite source is compiled, no version is verified, and whatever the base image ships is what ends up in force.

**Outcome:** Both container images compile the SQLite library during the image build from the official source release of one pinned version at or above 3.51.3 and install that compiled library into the produced image, so the library the engine and the project's checks actually run on is the compiled pinned one and not the base image's. The image build verifies the SQLite version in force in the produced image and aborts with a clear message naming the version found, the pinned version and the required minimum whenever the found version is below 3.51.3 or differs from the pin, including when the base image's older library would still be the one loaded. Both images pin the same version; the repository's own checks reject a pin below the minimum and reject a mismatch between the two images, and prove the accept-or-reject decision of the verification. Everything the images already provide and every existing assertion about them stays intact.

## Product Intent

The daemon's database must never run on a SQLite release affected by the write-ahead-log corruption fixed in 3.51.3. Guaranteeing this at the container-image level means every Forgel image — the engine image and the image the project's own checks run in — carries a freshly compiled, pinned library, so no base-image update can silently reintroduce the vulnerable version. This is the first step of the parallel-projects work: storage is made trustworthy before more than one project thread writes to it.

## User Experience

Whoever builds the Forgel image gets exactly the pinned SQLite version in the produced image, and gets a clean build failure naming the found, pinned and minimum versions instead of an image that could corrupt the database. Whoever runs the engine or the project's own checks inside the images works on the fixed library with no change to how they work; everything the images provided before — installation of the engine with its optional dependency sets, the container client the per-project sandbox uses, the unprivileged runtime user, version control, the virtual display, the terminal emulator and the display and input client libraries its terminal driver loads — is still there.

## Roadmap

—

## Goals

- Both Forgel container images — the engine image and the project's own check environment — run a SQLite library compiled during the build from one pinned source release at or above 3.51.3, never the base image's older library.
- An image whose SQLite version is below 3.51.3 or different from the pin is never produced: the build stops and names the version found, the pinned version and the required minimum.
- Everything the images already provide stays intact.
- The pin rules and the verification decision are proven by the project test gate and by review, without any automated check reading documentation.

## Non-Goals

- The engine's own SQLite version refusal at start-up and in its diagnostics, and documenting the minimum version in the installation requirements — companion tasks of the same release.
- SQLite connection rules for parallel project work (one connection per worker thread, short transactions, busy timeout, migrations before worker threads start, the daemon lock with the supervisor, a single checkpointer) — companion task.
- Per-project worker threads, the supervisor, routing of client operations, owner messages and interruptions, per-project event attribution, and the documented ordering and concurrency semantics of the API — companion tasks.
- Rewriting the engine to an asynchronous model or starting a separate daemon per project.
- Rewriting Forgel Code, the SDK, the Telegram bot or the web interface — future releases.
- Pinning the base image by digest, adding runtime tooling to the images, or changing which SQLite features are compiled beyond what the engine needs.
- Adding, changing or removing any declared end-to-end scenario.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | Container images must build and install SQLite from sources of a pinned fresh version in a separate build stage and verify at build time that the version is not below 3.51.3 and matches the pinned one, instead of relying on the version of the base image; this is required because SQLite 3.7.0 through 3.51.2 can corrupt a write-ahead-log database on concurrent writes or checkpoints from different connections and the corruption already occurred with the base image's 3.46.1. | Owner request recorded on the roadmap entry 'Parallel work on several projects inside one daemon', item 5 (2026-12-23). |
| — | D-142: e2e rules bind every plan, specification, acceptance criterion, implementation, verification, review and release audit — every scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups with a proportionate reset cost. | User decision log, D-142 (earlier owner message, recorded through D-122). |
| — | D-143: automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | User decision log, D-143 (earlier owner messages, recorded through D-123). |

## Functional Requirements

- **FR-1**: Both container images of the project — the image the engine runs in and the image the project's own checks and end-to-end runs execute in — carry a SQLite library compiled during the image build from the official source release of one pinned version and installed into the produced image, instead of the library supplied by their base image.
- **FR-2**: Both images pin the same SQLite version, and that pinned version is a published SQLite release at or above 3.51.3.
- **FR-3**: The image build refuses to produce an image whenever the SQLite version in force inside it is below 3.51.3 or differs from the pinned version, and the failure names the version found, the pinned version and the required minimum.
- **FR-4**: An image whose runtime would still load the base image's older SQLite library fails its own build instead of being produced: the version of the base image's library is never taken as evidence of compliance.
- **FR-5**: The accept-or-reject decision for a SQLite version against the pinned configuration is an observable behaviour: a version below 3.51.3 is rejected, a version above 3.51.3 that differs from the pin is rejected, and the exact pinned version is accepted.
- **FR-6**: Everything the images provide today keeps working: the engine image still installs the engine with its optional dependency sets, still carries the container client used by the per-project sandbox, and still runs as its unprivileged user with its existing startup behaviour and settings; the check-environment image still provides version control, a virtual display, a terminal emulator, its fonts and the display and input client libraries the terminal driver loads.
- **FR-7**: The produced images carry no compilation toolchain and no SQLite source tree at runtime: compilation happens only while the image is built.
- **FR-8**: No engine behaviour outside the container images changes: the engine's own SQLite version check at start-up and in its diagnostics, and the connection rules for parallel project work, are not part of this task and stay as they are.

## User Stories

- As the owner running the daemon in its container image, I want the image to carry a freshly compiled SQLite at or above 3.51.3 so that concurrent work on several projects can never corrupt the database through a vulnerable library.
- As a maintainer rebuilding the images, I want the build to stop and name the versions when the SQLite library is too old or not the pinned one, so that a base image update cannot silently reintroduce the bug.
- As the owner running the project's own checks, I want the check environment built the same way as the engine image, so that the checks and the engine never run on different SQLite libraries.

## Acceptance Criteria

- **AC-1**: Both produced images obtain their SQLite library by compiling the pinned source release during the image build and installing it into the image, so the library in force is the compiled pinned one and not the base image's — judged by the project test gate and by review of how the images are built.
- **AC-2**: The same pinned version at or above 3.51.3 is required for both images, and the project test gate fails when either image pins a version below 3.51.3 or when the two images pin different versions.
- **AC-3**: A version below 3.51.3 is rejected, a version above 3.51.3 that differs from the pin is rejected, and the exact pinned version is accepted — judged by the project test gate exercising that decision with those values.
- **AC-4**: An image whose runtime would still load the base image's older SQLite library fails its own build, naming the version found, the pinned version and the required minimum, instead of being produced — judged by review of what the build verifies and at which point of the build it runs.
- **AC-5**: The existing checks that assert the check environment's capabilities, including its display, terminal and input support, and the existing assertions about the project's environment pass unchanged — judged by the project test gate.
- **AC-6**: Neither produced image needs a compilation toolchain or SQLite sources at runtime, and the engine's behaviour outside the images is unchanged — judged by review and by the project test gate passing unchanged.

## Work Packages

### 1. Pinned SQLite compiled into both images
- Both container images of the project — the image the engine runs in and the image the project's own checks and end-to-end runs execute in — carry a SQLite library compiled during the image build from the official source release of one pinned version and installed into the produced image, instead of the library supplied by their base image.
- Both images pin the same SQLite version, and that pinned version is a published SQLite release at or above 3.51.3.
- The produced images carry no compilation toolchain and no SQLite source tree at runtime: compilation happens only while the image is built.
- Both produced images obtain their SQLite library by compiling the pinned source release during the image build and installing it into the image, so the library in force is the compiled pinned one and not the base image's — judged by the project test gate and by review of how the images are built.
- The same pinned version at or above 3.51.3 is required for both images, and the project test gate fails when either image pins a version below 3.51.3 or when the two images pin different versions.

### 2. Build-time version verification
- The image build refuses to produce an image whenever the SQLite version in force inside it is below 3.51.3 or differs from the pinned version, and the failure names the version found, the pinned version and the required minimum.
- An image whose runtime would still load the base image's older SQLite library fails its own build instead of being produced: the version of the base image's library is never taken as evidence of compliance.
- The accept-or-reject decision for a SQLite version against the pinned configuration is an observable behaviour: a version below 3.51.3 is rejected, a version above 3.51.3 that differs from the pin is rejected, and the exact pinned version is accepted.
- A version below 3.51.3 is rejected, a version above 3.51.3 that differs from the pin is rejected, and the exact pinned version is accepted — judged by the project test gate exercising that decision with those values.
- An image whose runtime would still load the base image's older SQLite library fails its own build, naming the version found, the pinned version and the required minimum, instead of being produced — judged by review of what the build verifies and at which point of the build it runs.

### 3. Images keep working and nothing else changes
- Everything the images provide today keeps working: the engine image still installs the engine with its optional dependency sets, still carries the container client used by the per-project sandbox, and still runs as its unprivileged user with its existing startup behaviour and settings; the check-environment image still provides version control, a virtual display, a terminal emulator, its fonts and the display and input client libraries the terminal driver loads.
- No engine behaviour outside the container images changes: the engine's own SQLite version check at start-up and in its diagnostics, and the connection rules for parallel project work, are not part of this task and stay as they are.
- The existing checks that assert the check environment's capabilities, including its display, terminal and input support, and the existing assertions about the project's environment pass unchanged — judged by the project test gate.
- Neither produced image needs a compilation toolchain or SQLite sources at runtime, and the engine's behaviour outside the images is unchanged — judged by review and by the project test gate passing unchanged.

## End-to-end Scope

—

## Scope Boundaries

- The engine container image of this project.
- The container image built for the project's own test and end-to-end environment.
- Compiling the SQLite library from the official source release of one pinned version during the image build and installing it into the produced image.
- A build-time verification of the SQLite version in force in the produced image against the pinned version and the minimum 3.51.3.
- Keeping one pinned version, at or above 3.51.3, shared by both images, guarded by the project's own checks.
- Making the accept-or-reject decision of the verification observable so that the project's own checks prove it.
- Preserving existing image capabilities and existing assertions about them.
- The engine's own SQLite version refusal at start-up and in its diagnostics, and documenting the minimum version in the installation requirements — companion tasks of the same release.
- SQLite connection rules for parallel project work (one connection per worker thread, short transactions, busy timeout, migrations before worker threads start, the daemon lock with the supervisor, a single checkpointer) — companion task.
- Per-project worker threads, the supervisor, routing of client operations, owner messages and interruptions, per-project event attribution, and the documented ordering and concurrency semantics of the API — companion tasks.
- Rewriting the engine to an asynchronous model or starting a separate daemon per project.
- Rewriting Forgel Code, the SDK, the Telegram bot or the web interface — future releases.
- Pinning the base image by digest, adding runtime tooling to the images, or changing which SQLite features are compiled beyond what the engine needs.
- Adding, changing or removing any declared end-to-end scenario.

## Risks

- The image build now downloads the SQLite source release; a build environment without access to the official SQLite site fails, although the failure is clear.
- A compiled library that does not end up as the one the image's runtime loads silently leaves the base image's older library in force; the version query against the produced image is the only thing that catches it, so it must interrogate the runtime rather than a version string in source text.
- Compiling SQLite in every image build increases build time; a large increase would slow every rebuild of the check environment.
- A pin naming a version that was never released would make every build fail; the developer must pin a published release at or above 3.51.3.
- The two image definitions can drift to different pins; without the check over both images the engine image and the check environment could run different SQLite libraries.
- Existing assertions about the check environment's terminal, display and input support can be weakened while the image is reorganised; they must survive unchanged.
- If the accept-or-reject decision lives only inside the image build steps, it cannot be proven without a container build; the task requires it to be observable to the project's own checks, which the implementation must make possible.
- The engine's own start-up and diagnostic version refusal lands in a companion task; until then a wrong SQLite in a pre-built image is reported only by the image build, not by the engine.
- The base image can move between builds and change how its runtime links against SQLite; the build-time verification remains the safeguard.

## Open Questions

- None.

## Assumptions

- The exact pinned version is chosen by the developer among published SQLite releases at or above 3.51.3; the owner's request names 3.55.0 only as an example, so the binding part is the floor of 3.51.3 and one shared exact pin.
- Public research confirms the corruption is fixed in 3.51.3 (released 2026-03-13) with backports in 3.44.6 and 3.50.7, and that newer SQLite releases exist as source archives.
- Both images keep building for the processor architectures they build today, and the library is compiled per architecture during the build.
- The runtime of each image loads its database support from a system library, so placing the compiled library ahead of the base image's copy is what makes it take effect; asking the produced image's own runtime which SQLite version it loaded observes the library actually in force.
- The image build has network access, as it already fetches the base image and its other content.
- Reading the image build definitions from the project's own checks is acceptable because they are build definitions, not documentation; only documentation files are off limits to automated checks.
- The project's check environment is built from its image definition during the project's runs, so a wrong pin or a failed image build surfaces in the project's own checks.
- No declared end-to-end scenario builds or inspects the container images, so the project test gate plus review are the proof for this task and no end-to-end scenario is affected.
- How the accept-or-reject decision is made observable to the project's own checks is left to the developer.
- Where no container build is performed in the task's own checks, the build definitions and the placement of the verification are judged by review, while the accept-or-reject decision itself is proven by the project test gate.

## Related Documents

- Dockerfile
- environment/Dockerfile
- environment.yaml
- docs/install.md

## Revision History

- 1.0.0 — 2026-12-23 — Initial specification: pinned SQLite compiled from source in both container images with a build-time version verification.
- 1.0.1 — 2026-12-23 — Grouped requirements and acceptance into three cohesive work packages of at most four acceptance criteria each; removed implementation detail from requirement, acceptance, constraint, goal, user-story, risk and assumption text.
- 1.0.2 — 2026-12-23 — Gave every work package a title; removed remaining tool, runtime and file references from requirement, acceptance, constraint, goal, user-story, risk and assumption text.
- 1.0.3 — 2026-12-23 — Removed repository, publication and tagging wording from the scope constraint; the constraint now states only that the change is confined to the project's two container images.
