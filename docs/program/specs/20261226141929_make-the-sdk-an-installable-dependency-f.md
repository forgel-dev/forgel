# Task Spec: Make the SDK an installable, dependency-free Python package

## Document Information

| Field | Value |
|-------|-------|
| Feature | Make the SDK an installable, dependency-free Python package |
| Project | — |
| Task | `20261226141929_make-the-sdk-an-installable-dependency-f` |
| Plan | `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Repository | `sdk` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T14:19:29+00:00 |
| Source | Plan `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The sdk repository is only a placeholder skeleton: it produces no installable Python package, nothing can be imported from it, and it reports no version of its own, so no SDK capability can ship from it. This task turns the empty carrier into a real installable package whose only runtime requirement is the Python standard library — the substrate every later SDK capability ships inside.

**Outcome:** The sdk repository yields a real Python package whose only runtime requirement is the Python standard library: it installs into a fresh environment that contains nothing but a standard Python installation with no network access and no dependency resolution, is importable afterwards under one documented public name independent of the repository checkout, reports its own version matching the version the installation records for it from one single declared version value, needs neither the engine nor any sibling project component to install or import, is covered by the repository's own proofs that use only the Python standard library, and its user-facing documentation states how to install it, its standard-library-only requirement and how to read the reported version, accepted by review of the text.

## Product Intent

The SDK is a thin client library in its own new public project repository with no runtime dependencies beyond the Python standard library and no dependence on the engine's internals; it works only through the published daemon API contract and never calls the engine's command line as an intermediary, and the owner asked for packaging and installation of the package together with documentation and tests covering each capability. This task delivers that packaging and installation substrate so every later capability ships inside one installable package.

## User Experience

A developer takes the SDK repository and installs it in an environment with no network access and nothing but a standard Python installation present, and gets a working installed package: it imports from any directory and reports its own version, and it needs neither the Forgel engine nor anything else of the product to exist. The repository's user-facing documentation tells the reader how to install it, that it depends only on the standard library, and how to read the installed version; a reviewer accepts or returns that text after reading it.

## Roadmap

—

## Goals

- Turn the placeholder sdk repository into a real installable Python package.
- Guarantee that the package's only runtime requirement is the Python standard library.
- Guarantee that the package installs without network access and without dependency resolution into a fresh environment.
- Make the installed package importable under one stable documented name, independently of the repository checkout.
- Make the package report its own version from the same single source as the version the installation records.
- Keep the package fully independent of the engine and of every sibling project component.
- Cover the packaging behaviour by repository proofs that use the Python standard library only.
- Document installation, the standard-library-only requirement and version reporting for review by a reader.

## Non-Goals

- Any SDK client capability: connecting to a local or remote daemon, trusted local access and access tokens, invoking contract operations, structured results and errors, streaming output and the live work event stream, reconnection and snapshot resubscription, owner questions and answers, request interruption, protocol version checking.
- Exercising the SDK against a real daemon; that proof belongs to the declared end-to-end scenario of a later task in the engine repository.
- Publishing the package to a package index, assigning a release version, or any publication step.
- Changing the engine repository, the client repository, or any installer belonging to them.
- A command-line entry point for the package.
- Automated verification of documentation text; the documentation is judged by a person reading it.
- Weakening, deleting or skipping existing proofs of the repository to make this task pass.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-113: An SDK for the daemon API is delivered in a separate new repository of the project; the SDK is a thin client library with no runtime dependencies beyond the Python standard library, no dependence on engine internals, never calling the engine command line as an intermediary, and it delivers packaging and installation, README and documentation plus tests covering each capability. | Owner message, refactor request item 3, and the recorded roadmap entry for the Python SDK. |
| — | D-118 (also recorded as D-127 and D-139): client operations go through the daemon API and the SDK, while the CLI keeps the daemon's life-cycle operations, so the SDK does not build on the engine's command surface. | Owner message, refactor request items 2 and 4. |
| — | D-123 (also recorded as D-143): automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Earlier owner messages on the rule prohibiting documentation tests. |

## Functional Requirements

- **FR-1**: R1 (package P1 — installable, dependency-free package): The repository produces one installable Python package that installs from the repository's own sources into a fresh environment containing nothing but a standard Python installation, with no network access and with dependency resolution disabled.
- **FR-2**: R2 (package P1 — installable, dependency-free package): The package declares no third-party runtime requirement; it imports and works in an environment that holds only the Python standard library, and nothing extra is fetched or needed at install or run time.
- **FR-3**: R3 (package P1 — installable, dependency-free package): Producing the package and installing it download nothing and need nothing beyond a standard Python installation, so an environment with no network access and no package index can both produce and install it.
- **FR-4**: R4 (package P1 — installable, dependency-free package): The package declares the minimum Python version it supports, consistent with the project's Python 3.11+ stack, and installs and imports on any interpreter that meets it.
- **FR-5**: R5 (package P2 — importable package with version reporting and engine independence): After installation the package is importable under one stable, documented public import name from any working directory, with the repository checkout and its sources absent.
- **FR-6**: R6 (package P2 — importable package with version reporting and engine independence): The package reports its own version through its public surface; the reported value is identical to the version the installation records for the installed package, and both derive from one declared version value so they cannot drift apart.
- **FR-7**: R7 (package P2 — importable package with version reporting and engine independence): The package is independent of the engine: installing and importing it requires no other part of the product, it uses no engine internals, and it never invokes the engine's command surface.
- **FR-8**: R8 (package P3 — repository proofs and documentation): The repository's automated proofs exercise the packaging behaviour — installation without network access into a fresh environment, import after installation, agreement between the reported version and the installed version, and the absence of any third-party runtime requirement — and pass using only the Python standard library.
- **FR-9**: R9 (package P3 — repository proofs and documentation): The repository's user-facing documentation is assessed by a person reading its text, and it describes only stable facts about the package rather than volatile internal detail.
- **FR-10**: R10 (package P3 — repository proofs and documentation): The repository's user-facing documentation tells the reader how to install the package without a package index, that its only runtime requirement is the Python standard library, and how to read the reported version.

## User Stories

- As a developer building a client for the Forgel daemon, I want to install the SDK as an ordinary Python package that needs nothing but the standard library, so that I can depend on it in an environment with no network access and no third-party packages.
- As a developer who installed the SDK, I want to import it under a documented name from any directory and read its version, so that I can confirm what I have installed before using it.
- As a maintainer, I want the packaging, the no-network installation, the import after installation, the version agreement and the absence of third-party requirements to be covered by the repository's own proofs, so that a regression in the carrier is caught before any SDK capability ships inside it.
- As a reader of the repository, I want the documentation to tell me how to install the package without a package index and how to read its version, so that I can get started without guessing.

## Acceptance Criteria

- **AC-1**: A1 (package P1, check: repository test gate): Installation into a fresh environment that contains nothing but a standard Python installation succeeds from the repository's own sources, with no network access and with dependency resolution disabled.
- **AC-2**: A2 (package P1, check: repository test gate): The package declares no third-party runtime requirement, and the installed package imports and reports its version in an environment containing only the Python standard library.
- **AC-3**: A3 (package P1, check: repository test gate): Producing and installing the package completes with nothing downloaded and with nothing beyond a standard Python installation required.
- **AC-4**: A4 (package P2, check: repository test gate): From a working directory outside the repository and without the repository sources present, the installed package imports under its single documented public name and reports its version.
- **AC-5**: A5 (package P2, check: repository test gate): The version reported at run time equals the version the installation records for the installed package, and both follow a single declared version value with no second copy that could diverge.
- **AC-6**: A6 (package P2, check: repository test gate): Installing and importing the package succeeds in an environment where no other part of the product is present, and the package reaches neither the engine's internals nor its command surface.
- **AC-7**: A7 (package P3, check: repository test gate): The repository's proofs cover installation without network access, import after installation, version agreement and the absence of third-party runtime requirements, run with the Python standard library only, and are green.
- **AC-8**: A8 (package P3, check: review): The repository's user-facing documentation is accepted by reading its text: it states the installation path that needs no package index, the standard-library-only runtime requirement and how to read the reported version, and it contains no volatile internal detail.
- **AC-9**: A9 (package P3, check: review): The repository's proofs and stated checks verify product behaviour only; documentation claims are credited solely on the reviewer's reading of the text.

## Work Packages

### 1. Installable, dependency-free package
- R1 (package P1 — installable, dependency-free package): The repository produces one installable Python package that installs from the repository's own sources into a fresh environment containing nothing but a standard Python installation, with no network access and with dependency resolution disabled.
- R2 (package P1 — installable, dependency-free package): The package declares no third-party runtime requirement; it imports and works in an environment that holds only the Python standard library, and nothing extra is fetched or needed at install or run time.
- R3 (package P1 — installable, dependency-free package): Producing the package and installing it download nothing and need nothing beyond a standard Python installation, so an environment with no network access and no package index can both produce and install it.
- R4 (package P1 — installable, dependency-free package): The package declares the minimum Python version it supports, consistent with the project's Python 3.11+ stack, and installs and imports on any interpreter that meets it.
- A1 (package P1, check: repository test gate): Installation into a fresh environment that contains nothing but a standard Python installation succeeds from the repository's own sources, with no network access and with dependency resolution disabled.
- A2 (package P1, check: repository test gate): The package declares no third-party runtime requirement, and the installed package imports and reports its version in an environment containing only the Python standard library.
- A3 (package P1, check: repository test gate): Producing and installing the package completes with nothing downloaded and with nothing beyond a standard Python installation required.

### 2. Importable package with version reporting and engine independence
- R5 (package P2 — importable package with version reporting and engine independence): After installation the package is importable under one stable, documented public import name from any working directory, with the repository checkout and its sources absent.
- R6 (package P2 — importable package with version reporting and engine independence): The package reports its own version through its public surface; the reported value is identical to the version the installation records for the installed package, and both derive from one declared version value so they cannot drift apart.
- R7 (package P2 — importable package with version reporting and engine independence): The package is independent of the engine: installing and importing it requires no other part of the product, it uses no engine internals, and it never invokes the engine's command surface.
- A4 (package P2, check: repository test gate): From a working directory outside the repository and without the repository sources present, the installed package imports under its single documented public name and reports its version.
- A5 (package P2, check: repository test gate): The version reported at run time equals the version the installation records for the installed package, and both follow a single declared version value with no second copy that could diverge.
- A6 (package P2, check: repository test gate): Installing and importing the package succeeds in an environment where no other part of the product is present, and the package reaches neither the engine's internals nor its command surface.

### 3. Repository proofs and documentation
- R8 (package P3 — repository proofs and documentation): The repository's automated proofs exercise the packaging behaviour — installation without network access into a fresh environment, import after installation, agreement between the reported version and the installed version, and the absence of any third-party runtime requirement — and pass using only the Python standard library.
- R9 (package P3 — repository proofs and documentation): The repository's user-facing documentation is assessed by a person reading its text, and it describes only stable facts about the package rather than volatile internal detail.
- R10 (package P3 — repository proofs and documentation): The repository's user-facing documentation tells the reader how to install the package without a package index, that its only runtime requirement is the Python standard library, and how to read the reported version.
- A7 (package P3, check: repository test gate): The repository's proofs cover installation without network access, import after installation, version agreement and the absence of third-party runtime requirements, run with the Python standard library only, and are green.
- A8 (package P3, check: review): The repository's user-facing documentation is accepted by reading its text: it states the installation path that needs no package index, the standard-library-only runtime requirement and how to read the reported version, and it contains no volatile internal detail.
- A9 (package P3, check: review): The repository's proofs and stated checks verify product behaviour only; documentation claims are credited solely on the reviewer's reading of the text.

## End-to-end Scope

—

## Scope Boundaries

- A real installable Python package built from the sdk repository, replacing the placeholder skeleton.
- Installation into a fresh environment that contains nothing but a standard Python installation, with no network access and no dependency resolution.
- Zero third-party runtime requirements: the Python standard library is the only runtime requirement.
- Producing and installing the package with nothing beyond a standard Python installation, starting nothing from a package index.
- One stable, documented public import name available after installation, independent of the working directory and of the repository checkout.
- Runtime version reporting whose value matches the version the installation records, derived from one declared source.
- Full independence from the engine and from every sibling project component when installing, importing and reporting the version.
- Repository proofs of the packaging behaviour that use only the Python standard library.
- User-facing documentation of installation, the standard-library-only requirement and version reporting, accepted by review of the text.
- Any SDK client capability: connecting to a local or remote daemon, trusted local access and access tokens, invoking contract operations, structured results and errors, streaming output and the live work event stream, reconnection and snapshot resubscription, owner questions and answers, request interruption, protocol version checking.
- Exercising the SDK against a real daemon; that proof belongs to the declared end-to-end scenario of a later task in the engine repository.
- Publishing the package to a package index, assigning a release version, or any publication step.
- Changing the engine repository, the client repository, or any installer belonging to them.
- A command-line entry point for the package.
- Automated verification of documentation text; the documentation is judged by a person reading it.
- Weakening, deleting or skipping existing proofs of the repository to make this task pass.

## Risks

- A packaging setup that depends on fetching a component from a package index at build time would fail without network access; everything needed to produce and install the package must already be present in a standard Python installation.
- Version reporting can drift from the version recorded for the installed package if the value is written in two places; one source is required and proven.
- Proofs that reach the network, or that assume third-party proof tooling, would fail in the offline environment and would break the standard-library-only constraint.
- The skeleton carries a placeholder version; if the release process does not assign a version, the package still reports a valid one, but publication lies outside this task.
- Documentation correctness rests on a reviewer reading the text, so the documented installation path must be written carefully; a wrong instruction there would send readers back to a package index.
- Later capabilities could accidentally introduce a use of engine internals or a call to the engine's command surface; this task establishes and proves the independence the package must keep.
- The declared minimum Python version could fall out of step with the project's Python stack, which would make installation fail on a supported interpreter.

## Open Questions

- None.

## Assumptions

- The package's distribution name and its stable public import name were fixed at planning as a reversible detail and are not an open choice; this specification refers to each as one documented name rather than prescribing the spelling.
- The repository's existing declared proof gate stays the gate for this task and runs with the Python standard library alone.
- The environment's Python installation provides the means to install a local package without a package index and without dependency resolution; the offline installation is exercised that way into a fresh temporary location.
- The version value carried by the package is owned by the release process; this task guarantees only that one value exists and that run-time reporting and installed version agree, not which value it is.
- The recorded owner answers on the access model (loopback HTTP with an auto-issued local credential for local use; remote access only behind a TLS-terminating reverse proxy) belong to later SDK tasks and are not exercised here; this task only builds the carrier they ship in.
- The real-daemon proof lives in the declared end-to-end scenario of a later task in the engine repository, so this task declares no end-to-end command and is proven by its repository's own proofs.
- The package intentionally exposes only what this task requires — a public import surface and version reporting — leaving client capabilities to the following tasks.

## Related Documents

- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification for the first SDK task: installable, dependency-free Python package.
- 1.1.0 — grouped requirements and acceptance into three cohesive work packages of at most four acceptance criteria each; removed implementation details (commands, file names, tool names, identifiers) from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — gave every work package an explicit title field.
- 1.3.0 — removed remaining implementation wording from the constraints (repository and commit references) and restated engine independence purely as a product constraint.
- 1.4.0 — restated documentation requirements and acceptance as review-only (reading the text), removing any requirement about automated checks over documentation.
