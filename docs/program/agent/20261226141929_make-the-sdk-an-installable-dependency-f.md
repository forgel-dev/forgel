# Agent Run: Make the SDK an installable, dependency-free Python package

- Task: `20261226141929_make-the-sdk-an-installable-dependency-f`
- Status: `done`
- Repository: `sdk`
- Steps: 27
- Finished: 2026-12-26T17:24:29+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The internal declared version literal is kept as spelled by the release process (`0.1.0-alpha.7`) and normalised to PEP 440 when consumed by the build backend and the runtime public attribute.
- The documentation states the offline installation path from repository sources because publishing to a package index is a non-goal of this task.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 27
- Estimated input tokens (all calls): 1014852
- Provider input/output tokens: 1308809 / 44454
- Provider cache hit/miss tokens: 1247872 / 60937
- Estimated prompt at the end: 51597 tokens
- State: not needed

## Specification (`docs/program/specs/20261226141929_make-the-sdk-an-installable-dependency-f.md`)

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


## Summary

Normalised the declared pre-release version into PEP 440 form so the built distribution and the runtime version agree, and restored the offline installation documentation.

- Added `sdk/_version.py`, a standard-library-only PEP 440 normaliser shared by the package and the build backend; it maps forms such as `0.1.0-alpha.7` to `0.1.0a7` (and beta/rc/post/dev/local forms).
- `_build_backend.py` now reads the single declared `__version__` literal and emits the normalised PEP 440 value in the wheel file name, `.dist-info` name, METADATA `Version`, sdist name and PKG-INFO, so the wheel is accepted by pip and installs offline.
- `sdk/__init__.py` keeps the one declared version literal and exposes its PEP 440 normalised form as `__version__`, so run-time reporting equals the installed metadata version.
- `tests/test_packaging.py` derives the expected installed/runtime version from the declared value through the normaliser and adds a proof that the wheel and sdist names and metadata carry the PEP 440 form (`0.1.0-alpha.7` maps to `0.1.0a7`).
- `README.md` installation section now documents installing from repository sources without a package index (`--no-index --no-deps`), the standard-library-only requirement and reading the PEP 440 reported version.

Verification: `python3 -m unittest discover -s tests -t .` — 136 tests, all passing, including the offline no-index/no-deps installation proof.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `FORGEL.md`
- `README.md`
- `_build_backend.py`
- `pyproject.toml`
- `sdk/__init__.py`
- `sdk/_version.py`
- `tests/test_packaging.py`

## Commands

- `["python3", "-c", "import sys, subprocess; print(sys.version); print(subprocess.run([sys.executable, '-m', 'pip', '--version'], capture_output=True, text=True).stdout.strip())"]` → exit 0
- `["python3", "-c", "import importlib.util as u; print('setuptools', bool(u.find_spec('setuptools'))); print('tomllib', bool(u.find_spec('tomllib'))); print('venv', bool(u.find_spec('venv')))"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-t", "."]` → exit 1
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-t", "."]` → exit 0
- `["python3", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"]` → exit 0

## Final Test Output

```
running tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000149, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_start"}
passed tests.test_connection.BoundaryTests.test_categories_are_distinguishable_and_stable (0.000s)
running tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command
passed tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command (0.110s)
FORGEL_TEST_EVENT {"duration": 0.110473, "status": "passed", "test": "tests.test_connection.BoundaryTests.test_connections_need_no_engine_and_invoke_no_command", "type": "test_finish"}
running tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder (0.054s)
FORGEL_TEST_EVENT {"duration": 0.05394, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_accepts_private_access_files_inside_a_private_folder", "type": "test_finish"}
running tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default (0.054s)
running tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token
FORGEL_TEST_EVENT {"duration": 0.05358, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_configured_engine_home_environment_is_used_by_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054085, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_connects_to_local_daemon_without_configuring_a_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home
passed tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home (0.054s)
running tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default
FORGEL_TEST_EVENT {"duration": 0.05405, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_default_engine_home_is_the_users_engine_home", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default (0.053s)
FORGEL_TEST_EVENT {"duration": 0.053142, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_explicit_engine_home_overrides_the_default", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent
FORGEL_TEST_EVENT {"duration": 0.206423, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_identity_is_confirmed_before_the_credential_is_ever_sent (0.206s)
running tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable
passed tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable (0.255s)
FORGEL_TEST_EVENT {"duration": 0.255253, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_missing_or_unusable_local_material_reports_unavailable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one
passed tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one (0.001s)
running tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user
FORGEL_TEST_EVENT {"duration": 0.001282, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_no_daemon_reports_unavailable_without_starting_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user (0.456s)
running tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting
FORGEL_TEST_EVENT {"duration": 0.456306, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_local_material_not_private_to_the_current_user", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting (0.612s)
FORGEL_TEST_EVENT {"duration": 0.611755, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_refuses_non_loopback_recorded_address_without_connecting", "type": "test_finish"}
running tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait (0.256s)
FORGEL_TEST_EVENT {"duration": 0.255888, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_silent_listener_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_start"}
running tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number
passed tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001928, "status": "passed", "test": "tests.test_connection.LocalConnectionTests.test_timeout_must_be_a_positive_finite_number", "type": "test_finish"}
running tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token (0.052s)
running tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message
FORGEL_TEST_EVENT {"duration": 0.052198, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_message_cannot_disclose_the_access_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205239, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_daemon_refusals_report_the_daemons_own_code_and_message", "type": "test_finish"}
running tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token (0.104s)
running tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token
FORGEL_TEST_EVENT {"duration": 0.103626, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_hostname_mismatch_refuses_without_sending_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052542, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_plaintext_peer_is_never_given_the_token", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon
passed tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon (0.204s)
FORGEL_TEST_EVENT {"duration": 0.204182, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_attempt_never_reads_local_material_or_addresses_a_local_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_start"}
running tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls
passed tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls (0.053s)
running tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.052943, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_remote_connection_verifies_peer_and_sends_token_over_tls", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait (0.256s)
running tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token
FORGEL_TEST_EVENT {"duration": 0.255505, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_silent_tls_peer_fails_within_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_start"}
passed tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token (0.063s)
FORGEL_TEST_EVENT {"duration": 0.063257, "status": "passed", "test": "tests.test_connection.RemoteTlsTests.test_untrusted_peer_certificate_refuses_without_sending_the_token", "type": "test_finish"}
running tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_start"}
passed tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting (0.152s)
FORGEL_TEST_EVENT {"duration": 0.151865, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_malformed_remote_addresses_refused_before_connecting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_start"}
running tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection
passed tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection (0.306s)
FORGEL_TEST_EVENT {"duration": 0.305941, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_missing_remote_settings_refused_without_any_connection", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_start"}
running tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting
passed tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting (0.153s)
FORGEL_TEST_EVENT {"duration": 0.153125, "status": "passed", "test": "tests.test_connection.RemoteValidationTests.test_unusable_token_refused_before_connecting", "type": "test_finish"}
running tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000387, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_accepted_parameters_match_the_documented_surface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented
passed tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000156, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_client_exposes_one_callable_per_operation_and_none_invented", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters
passed tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters (0.062s)
running tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations
FORGEL_TEST_EVENT {"duration": 0.062336, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_every_documented_operation_can_be_invoked_with_its_parameters", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_library_offers_exactly_the_documented_operations (0.000s)
running tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in
passed tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in (0.053s)
running tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface
FORGEL_TEST_EVENT {"duration": 0.053068, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_omitted_optional_parameters_are_not_filled_in", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface (0.000s)
running tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused
FORGEL_TEST_EVENT {"duration": 0.000214, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_returned_result_fields_match_the_documented_surface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused", "type": "test_start"}
passed tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053902, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_missing_or_wrongly_typed_parameters_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon", "type": "test_start"}
running tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon
passed tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054075, "status": "passed", "test": "tests.test_operations.OperationSurfaceTests.test_undocumented_operation_is_refused_without_contacting_a_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement
passed tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement (0.054s)
running tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation
FORGEL_TEST_EVENT {"duration": 0.053575, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_call_without_stated_version_is_the_default_agreement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation (0.062s)
FORGEL_TEST_EVENT {"duration": 0.062277, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_caller_stated_version_is_carried_unchanged_for_every_operation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error
passed tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error (0.056s)
running tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.05564, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_caller_stated_version_is_one_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055065, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_daemon_refusal_of_library_version_is_one_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version
passed tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version (0.062s)
FORGEL_TEST_EVENT {"duration": 0.06237, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_every_default_request_states_the_library_protocol_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error
passed tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104739, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_reporting_no_version_raises_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused
passed tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054823, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_output_frame_of_unsupported_version_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error", "type": "test_start"}
running tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error
passed tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error (0.055s)
running tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact
FORGEL_TEST_EVENT {"duration": 0.054527, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_reply_with_unsupported_version_raises_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact (0.056s)
running tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error
FORGEL_TEST_EVENT {"duration": 0.055689, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_unsupported_version_refusal_leaves_default_agreement_intact", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error", "type": "test_start"}
passed tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104879, "status": "passed", "test": "tests.test_operations.ProtocolVersionTests.test_version_mismatch_delivered_as_error_body_is_incompatibility_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message", "type": "test_start"}
running tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message
passed tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message (0.061s)
FORGEL_TEST_EVENT {"duration": 0.060871, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_every_documented_failure_category_carries_its_code_and_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured", "type": "test_start"}
running tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured
passed tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured (0.079s)
running tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller
FORGEL_TEST_EVENT {"duration": 0.078969, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_malformed_request_http_refusals_are_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller (0.054s)
running tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays
FORGEL_TEST_EVENT {"duration": 0.054003, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_unknown_failure_code_and_attached_detail_reach_the_caller", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays", "type": "test_start"}
passed tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays (0.055s)
running tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result
FORGEL_TEST_EVENT {"duration": 0.055004, "status": "passed", "test": "tests.test_operations.StructuredFailureTests.test_unsupported_operations_detail_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result", "type": "test_start"}
passed tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053964, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_failed_operation_exposes_its_own_failure_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone", "type": "test_start"}
running tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone
passed tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone (0.057s)
FORGEL_TEST_EVENT {"duration": 0.057169, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_success_and_failure_follow_the_structured_indication_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields", "type": "test_start"}
running tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields
passed tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields (0.064s)
FORGEL_TEST_EVENT {"duration": 0.063739, "status": "passed", "test": "tests.test_operations.StructuredResultTests.test_successful_call_exposes_common_and_operation_specific_fields", "type": "test_finish"}
running tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths", "type": "test_start"}
passed tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths (0.114s)
running tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability
FORGEL_TEST_EVENT {"duration": 0.113706, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_answers_questions_input_and_interruption_match_on_both_paths", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability", "type": "test_start"}
passed tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability (0.057s)
FORGEL_TEST_EVENT {"duration": 0.05718, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_refused_access_is_a_structured_error_for_every_capability", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone", "type": "test_start"}
running tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone
passed tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054764, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_success_is_read_from_the_structured_indication_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine", "type": "test_start"}
running tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine
passed tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine (0.057s)
FORGEL_TEST_EVENT {"duration": 0.056557, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_these_capabilities_need_no_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error", "type": "test_start"}
running tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error
passed tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error (0.072s)
FORGEL_TEST_EVENT {"duration": 0.072041, "status": "passed", "test": "tests.test_owner_conversation.AccessAndErrorTests.test_unsupported_reply_version_is_an_incompatibility_error", "type": "test_finish"}
running tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order (0.056s)
running tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path
FORGEL_TEST_EVENT {"duration": 0.05597, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_each_piece_of_input_is_acknowledged_and_keeps_the_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056406, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_identifier_addresses_the_request_through_its_path", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered", "type": "test_start"}
running tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered
passed tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055503, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_from_another_thread_leaves_the_stream_ordered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error", "type": "test_start"}
running tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error
passed tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error (0.055s)
running tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request
FORGEL_TEST_EVENT {"duration": 0.054616, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_input_to_an_unknown_request_is_a_structured_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request (0.054s)
running tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none
FORGEL_TEST_EVENT {"duration": 0.053645, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_invalid_input_arguments_are_refused_before_any_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none (0.056s)
running tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier
FORGEL_TEST_EVENT {"duration": 0.056485, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_library_names_the_request_when_the_caller_supplies_none", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier", "type": "test_start"}
passed tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055865, "status": "passed", "test": "tests.test_owner_conversation.AnswerInputTests.test_stream_declares_answer_input_and_carries_its_identifier", "type": "test_finish"}
running tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable", "type": "test_start"}
passed tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable (0.056s)
running tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged
FORGEL_TEST_EVENT {"duration": 0.055782, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_decline_settles_the_question_and_it_stays_answerable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged", "type": "test_start"}
passed tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged (0.060s)
running tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project
FORGEL_TEST_EVENT {"duration": 0.059938, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_each_refused_answer_leaves_the_question_unchanged", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project", "type": "test_start"}
passed tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054974, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_explicit_project_confines_answering_to_that_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text", "type": "test_start"}
running tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text
passed tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055763, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_multiple_choice_answer_takes_options_and_own_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client", "type": "test_start"}
running tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client
passed tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client (0.056s)
running tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option
FORGEL_TEST_EVENT {"duration": 0.056082, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_settled_answer_is_the_same_for_every_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option", "type": "test_start"}
passed tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055805, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_answer_records_the_chosen_option", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text", "type": "test_start"}
running tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text
passed tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054453, "status": "passed", "test": "tests.test_owner_conversation.AnswerRecordingTests.test_single_choice_question_accepts_the_owners_own_text", "type": "test_finish"}
running tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome (0.055s)
running tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text
FORGEL_TEST_EVENT {"duration": 0.054712, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupt_reports_the_structured_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text (0.056s)
running tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty
FORGEL_TEST_EVENT {"duration": 0.055971, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_reports_its_outcome_and_delivered_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty (0.055s)
running tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations
FORGEL_TEST_EVENT {"duration": 0.055226, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interrupted_request_without_delivered_text_is_empty", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations (0.056s)
running tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary
FORGEL_TEST_EVENT {"duration": 0.055922, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_leaves_waiting_questions_and_confirmations", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054998, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_interruption_stops_the_named_request_at_its_step_boundary", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request", "type": "test_start"}
running tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request
passed tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request (0.054s)
FORGEL_TEST_EVENT {"duration": 0.05404, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_invalid_request_identifier_is_refused_before_any_request", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally", "type": "test_start"}
running tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally
passed tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055787, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_not_interruptible_request_reads_so_and_finishes_naturally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption", "type": "test_start"}
running tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption
passed tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption (0.056s)
FORGEL_TEST_EVENT {"duration": 0.05583, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_project_scope_confines_interruption", "type": "test_finish"}
running tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed", "type": "test_start"}
passed tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed (0.056s)
FORGEL_TEST_EVENT {"duration": 0.056191, "status": "passed", "test": "tests.test_owner_conversation.InterruptionTests.test_unknown_finished_and_repeated_interruptions_succeed", "type": "test_finish"}
running tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field", "type": "test_start"}
passed tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05333, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_each_question_carries_every_documented_field", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting", "type": "test_start"}
running tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting
passed tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting (0.055s)
running tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first
FORGEL_TEST_EVENT {"duration": 0.055361, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_empty_scope_succeeds_and_states_no_decision_is_waiting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first", "type": "test_start"}
passed tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054947, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_no_project_scope_returns_every_projects_questions_oldest_first", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions", "type": "test_start"}
running tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions
passed tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions (0.055s)
running tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.055119, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_project_scope_returns_only_that_projects_waiting_questions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing", "type": "test_start"}
passed tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055872, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_reading_questions_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure", "type": "test_start"}
running tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure
passed tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054053, "status": "passed", "test": "tests.test_owner_conversation.QuestionListingTests.test_unresolvable_project_is_a_structured_failure", "type": "test_finish"}
running tests.test_packaging.BuildBackendTests.test_distribution_carries_a_pep_440_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTests.test_distribution_carries_a_pep_440_version", "type": "test_start"}
passed tests.test_packaging.BuildBackendTests.test_distribution_carries_a_pep_440_version (0.000s)
running tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library
FORGEL_TEST_EVENT {"duration": 0.000396, "status": "passed", "test": "tests.test_packaging.BuildBackendTests.test_distribution_carries_a_pep_440_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library", "type": "test_start"}
passed tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library (0.000s)
running tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources
FORGEL_TEST_EVENT {"duration": 0.000186, "status": "passed", "test": "tests.test_packaging.BuildBackendTests.test_producing_the_distribution_needs_nothing_beyond_the_standard_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources", "type": "test_start"}
passed tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources (0.003s)
running tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata
FORGEL_TEST_EVENT {"duration": 0.0025, "status": "passed", "test": "tests.test_packaging.BuildBackendTests.test_sdist_carries_the_project_sources", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata", "type": "test_start"}
passed tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001919, "status": "passed", "test": "tests.test_packaging.BuildBackendTests.test_wheel_carries_the_package_and_consistent_metadata", "type": "test_finish"}
running tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement", "type": "test_start"}
passed tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement (0.201s)
FORGEL_TEST_EVENT {"duration": 0.201314, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_declares_no_third_party_runtime_requirement", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command", "type": "test_start"}
running tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command
passed tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104786, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_import_needs_no_engine_and_invokes_no_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name", "type": "test_start"}
running tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name
passed tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name (0.094s)
FORGEL_TEST_EVENT {"duration": 0.094496, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_importable_from_outside_the_repository_under_its_public_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network", "type": "test_start"}
running tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network
passed tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00011, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_install_from_repository_sources_needs_no_network", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value", "type": "test_start"}
running tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value
passed tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value (0.114s)
FORGEL_TEST_EVENT {"duration": 0.113509, "status": "passed", "test": "tests.test_packaging.InstalledPackageTests.test_reported_version_matches_installed_version_from_one_declared_value", "type": "test_finish"}
running tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome", "type": "test_start"}
passed tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome (0.110s)
FORGEL_TEST_EVENT {"duration": 0.110015, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_pieces_and_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors", "type": "test_start"}
running tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors
passed tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors (0.109s)
FORGEL_TEST_EVENT {"duration": 0.109329, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_local_and_remote_streams_yield_the_same_structured_errors", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token", "type": "test_start"}
running tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token
passed tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token (0.063s)
FORGEL_TEST_EVENT {"duration": 0.06261, "status": "passed", "test": "tests.test_streaming.StreamingAccessTests.test_remote_stream_refuses_unverified_peer_before_any_token", "type": "test_finish"}
running tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed (0.065s)
running tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel
FORGEL_TEST_EVENT {"duration": 0.064553, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_documented_operation_can_be_streamed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054549, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_every_piece_keeps_production_order_and_channel", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end
passed tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end (0.055s)
running tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon
FORGEL_TEST_EVENT {"duration": 0.054679, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_first_piece_arrives_before_the_next_is_sent_and_before_the_end", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon", "type": "test_start"}
passed tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053582, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_invalid_streaming_invocations_contact_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome
passed tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061008, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_operation_with_no_output_yields_only_its_terminal_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply
passed tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054255, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_stream_over_content_length_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match", "type": "test_start"}
running tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match
passed tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054733, "status": "passed", "test": "tests.test_streaming.StreamingDeliveryTests.test_streaming_and_non_streaming_terminal_results_match", "type": "test_finish"}
running tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration", "type": "test_start"}
passed tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053675, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_closed_stream_is_idempotent_and_stops_iteration", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply", "type": "test_start"}
running tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply
passed tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055876, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_partially_read_stream_never_misreads_the_next_reply", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work", "type": "test_start"}
running tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work
passed tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055556, "status": "passed", "test": "tests.test_streaming.StreamingEarlyStopTests.test_stopping_early_returns_at_once_and_later_calls_work", "type": "test_finish"}
running tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output (0.054s)
running tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version
FORGEL_TEST_EVENT {"duration": 0.053628, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_failed_operation_is_a_structured_error_after_its_output", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055026, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_incompatibility_error_names_the_caller_stated_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success", "type": "test_start"}
running tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success
passed tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success (0.105s)
running tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait
FORGEL_TEST_EVENT {"duration": 0.104773, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_incompatible_contract_version_is_reported_and_never_success", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait (0.864s)
running tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable
FORGEL_TEST_EVENT {"duration": 0.86437, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_long_running_stream_outlives_the_bounded_setup_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable", "type": "test_start"}
passed tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104828, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_lost_connection_before_terminal_outcome_is_distinct_and_client_stays_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error", "type": "test_start"}
running tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error
passed tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055521, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_refusal_before_operation_runs_is_a_structured_error", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing", "type": "test_start"}
running tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing
passed tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing (0.056s)
FORGEL_TEST_EVENT {"duration": 0.055884, "status": "passed", "test": "tests.test_streaming.StreamingFailureTests.test_unavailable_daemon_failure_starts_nothing_and_delivers_nothing", "type": "test_finish"}
running tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text", "type": "test_start"}
passed tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053854, "status": "passed", "test": "tests.test_streaming.StreamingProgressTests.test_live_text_is_distinguished_from_whole_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing", "type": "test_start"}
running tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing
passed tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054631, "status": "passed", "test": "tests.test_streaming.StreamingProgressTests.test_structured_progress_and_plain_text_are_exposed_without_parsing", "type": "test_finish"}
running tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried (0.156s)
running tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon
FORGEL_TEST_EVENT {"duration": 0.156058, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_http_refusals_keep_the_daemon_reason_and_are_not_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon (0.054s)
running tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once
FORGEL_TEST_EVENT {"duration": 0.054046, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_invalid_stream_requests_contact_no_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once (0.260s)
FORGEL_TEST_EVENT {"duration": 0.259616, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_refusal_during_restoration_ends_the_stream_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried
passed tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried (0.155s)
FORGEL_TEST_EVENT {"duration": 0.155165, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_refused_subscriptions_keep_the_daemon_reason_and_are_not_retried", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure
passed tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053779, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unavailable_daemon_is_a_clear_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream", "type": "test_start"}
running tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream
passed tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream (0.054s)
running tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure
FORGEL_TEST_EVENT {"duration": 0.054323, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unknown_project_is_refused_inside_the_accepted_stream", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure", "type": "test_start"}
passed tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure (0.105s)
FORGEL_TEST_EVENT {"duration": 0.104629, "status": "passed", "test": "tests.test_work_events.WorkEventRefusalTests.test_unsupported_contract_version_is_a_single_version_mismatch_failure", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores
passed tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores (0.260s)
FORGEL_TEST_EVENT {"duration": 0.260461, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_closed_accepted_stream_without_events_still_restores", "type": "test_finish"}
running tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot (0.260s)
running tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state
FORGEL_TEST_EVENT {"duration": 0.260116, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_snapshot", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state (0.261s)
running tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.260605, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_lost_accepted_stream_restores_with_fresh_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait (0.464s)
running tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state
FORGEL_TEST_EVENT {"duration": 0.464425, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_restoration_attempts_are_separated_by_a_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state", "type": "test_start"}
passed tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state (0.258s)
FORGEL_TEST_EVENT {"duration": 0.258045, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_restored_subscription_repeats_no_old_event_and_carries_no_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection
passed tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054855, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_presents_no_further_event_and_releases_connection", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt
passed tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt (0.155s)
FORGEL_TEST_EVENT {"duration": 0.155132, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_before_another_attempt_is_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt", "type": "test_start"}
running tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt
passed tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt (0.154s)
FORGEL_TEST_EVENT {"duration": 0.154147, "status": "passed", "test": "tests.test_work_events.WorkEventRestorationTests.test_stop_while_waiting_for_the_next_event_is_prompt", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent
passed tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053869, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_each_event_reaches_the_user_before_the_next_is_sent", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge
passed tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge (0.055s)
FORGEL_TEST_EVENT {"duration": 0.055427, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_events_arrive_in_order_without_drop_reorder_or_merge", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query
passed tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query (0.054s)
FORGEL_TEST_EVENT {"duration": 0.054194, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_opening_scoped_stream_presents_ack_first_and_scoped_query", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally
passed tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally (0.054s)
FORGEL_TEST_EVENT {"duration": 0.05396, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_active_tasks_and_releases_structurally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally
passed tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054529, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_snapshot_exposes_work_tasks_and_releases_structurally", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution", "type": "test_start"}
running tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution
passed tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution (0.055s)
FORGEL_TEST_EVENT {"duration": 0.054566, "status": "passed", "test": "tests.test_work_events.WorkEventStreamTests.test_unscoped_stream_covers_every_project_and_keeps_attribution", "type": "test_finish"}

----------------------------------------------------------------------
Ran 136 tests in 16.727s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 136, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['python3', '-c', "import pathlib; [print(p) for p in sorted(pathlib.Path('.').rglob('*')) if '.git' not in p.parts]"] — inspect the current repository tree and existing work
- read_files: 4 file(s) — read the packaging implementation to locate the PEP 440 version normalisation gap
- list_files — see the full current file tree
- read_file: sdk/__init__.py — read the declared version value and public surface
- read_file: tests/test_packaging.py — inspect the packaging proofs and version expectations
- search_files: __version__|version|0\.1\.0 @ README.md — find version documentation in README
- read_file: tests/test_packaging.py — read the remaining packaging proofs
- read_file: README.md — read the documented installation and version section
- search_files: no-index|no-deps|checkout|repository sources|local @ README.md — check whether README documents installation without a package index
- search_files: _version|_version\(|0\.1\.0|alpha @ . — find all places where the declared version or its handling appears
- search_files: install|Install @ README.md — check all installation documentation in README
- bash: python3 -m unittest discover -s tests -t . 2>&1 | tail -20 — see the current state of the repository test suite
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-t', '.'] — check the current repository unit suite before changing anything
- search_files: __version__|0\.1\.0-alpha|packaging @ tests — find all tests that depend on the declared version form
- read_file: sdk/__init__.py — read the rest of the package init
- write_file: sdk/_version.py — add the single PEP 440 normaliser used by the package and the build backend
- edit_file: _build_backend.py — point the backend at the shared version normaliser
- edit_file: _build_backend.py — normalise the declared version to PEP 440 for wheel name and metadata
- edit_file: sdk/__init__.py — import the shared version normaliser into the package
- edit_file: sdk/__init__.py — document the PEP 440 normalisation of the single declared version value
- edit_file: sdk/__init__.py — report the same PEP 440 version the installation records
- edit_file: tests/test_packaging.py — use the package normaliser to derive the expected installed version
- edit_file: tests/test_packaging.py — separate the declared literal from its PEP 440 installed form
- edit_file: tests/test_packaging.py — check runtime and installed version against the PEP 440 form of the one declared value
- edit_file: tests/test_packaging.py — keep the independence proof aligned with the normalised version
- edit_file: tests/test_packaging.py — prove the wheel name and metadata use the normalised PEP 440 version
- edit_file: tests/test_packaging.py — keep sdist proof aligned with the normalised version
- edit_file: README.md — document installation without a package index and the PEP 440 reported version
- run: ['python3', '-m', 'unittest', 'discover', '-s', 'tests', '-t', '.'] — verify the packaging acceptance and the full sdk unit suite
