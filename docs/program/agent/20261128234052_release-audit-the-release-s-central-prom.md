# Agent Run: Release audit: The release's central promise — one documented command installs and runs a worki

- Task: `20261128234052_release-audit-the-release-s-central-prom`
- Status: `failed`
- Repository: `code`
- Steps: 121
- Finished: 2026-11-29T02:09:35+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 121
- Estimated input tokens (all calls): 5388585
- Provider input/output tokens: 5402329 / 43820
- Provider cache hit/miss tokens: 5349120 / 53209
- Estimated prompt at the end: 57426 tokens
- State: not needed

## Specification (`docs/program/specs/20261128234052_release-audit-the-release-s-central-prom.md`)

# Task Spec: Release audit: The release's central promise — one documented command installs and runs a worki

## Document Information

| Field | Value |
|-------|-------|
| Feature | Release audit: The release's central promise — one documented command installs and runs a worki |
| Project | — |
| Task | `20261128234052_release-audit-the-release-s-central-prom` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-11-28T23:43:14+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Overview

The release's central promise is that one documented command leaves a working engine-and-client pair. In this repository that promise is verified only against a substitute for the engine's own installer, and only through the route that uses a local copy of the engine source. The route the documented command actually takes — reaching the configured engine source across the network, fetching the source it publishes, unpacking that source, and locating the engine installer within the unpacked tree — is never exercised. A divergence between the substitute and the real installer, or a fault in fetching, unpacking or locating the installer, therefore passes every check while the real default installation fails.

**Outcome:** The combined default installation is verified against the real acquisition route: the source the configured source publishes is fetched across an actual network connection served from within the verification environment, unpacked, and the engine installer located within the unpacked tree, after which the run delegates to that installer with the engine's own published inputs. A fault in fetching, unpacking or locating the installer, a source tree whose top-level directory carries an unexpected name, a source tree carrying no installer, a source that cannot be reached, and an installer whose own answers vary all change the verification's result instead of passing silently. Any defect in the combined installation that the strengthened verification exposes is fixed in this repository, and the user documentation states that the default installation obtains the engine's installer across the network and what the reader sees when the source cannot yield a supported engine.

## Product Intent

Make Forgel and Forgel Code install and run as one working pair: the engine gets its own installer, the client's installer has a mode that installs both binaries together (offered by default in the README, idempotent, installing only a strictly newer engine when one is present), and the client declares a minimum supported engine version checked at startup so a missing or too-old engine produces a clear actionable message instead of a bare not-found error.

## User Experience

A reader runs the one documented installation line and ends with a working client and a working engine at or above the declared minimum, with nothing installed beforehand and no second program to find, install or version-match. If the configured engine source cannot provide a supported engine, the reader sees a failure that names the required minimum engine version and the action available, instead of a pair that looks installed but does not work. Re-running the same line never takes an existing engine backwards.

## Roadmap

—

## Goals

- Verify the one documented installation through the real acquisition route instead of a substitute for it
- Make a fault in fetching, unpacking or locating the engine installer change the verification's result
- Prove the obtained installer receives the engine's published inputs and that the run's decision and report follow its answers
- Keep the documented promise truthful: one action yields a working client and a supported engine, and an unusable source yields a clear actionable failure

## Non-Goals

- Changing the engine's own installer, its published inputs or its version semantics; that behavior belongs to the engine's own change
- Changing the client's machine-readable commands, its interactive session or its rendering
- Changing the declared minimum supported engine version or the version ordering rules
- Changing the profile editing, the fresh-shell check, the launcher placement or the uninstall behavior
- Assigning, promising or rewriting release versions or tags
- Adding a product option, flag or follow-up step to the documented installation
- Requiring the public network, a hosted account or any credential while verifying the default installation

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The engine stays a separate public project in the same organization, and the client reaches it only through the engine's parameterized commands; model access, the sandbox, QA, review and release approval stay in the engine. | D-001, D-002, D-005 |
| — | The client's working name is Forgel Code, installed as a client that imports nothing from the engine. | D-004 |
| — | Work proceeds in order: machine-readable engine commands, then the client project and the console move, then removal of the replaced chat mode from the engine. | D-006 |
| — | Documentation is text and is verified by review; no test, guard or automated check may read a documentation file. | D-106 |
| — | A respec issue is binding: the rewritten requirements remove the rejected option and never leave an open alternative. | D-107 |
| — | A requirements document states functional requirements only; the stable-interface permission applies to user documentation only. | D-110 |

## Functional Requirements

- **FR-1**: When the configured engine source is reached across the network, one default installation obtains the engine's installer from that source by fetching the engine source that source publishes, unpacking it and locating the engine installer within the unpacked tree, with no engine, no engine installer and no local copy of the engine source present beforehand, and with no option, flag or follow-up step from the user.
- **FR-2**: The located installer is found wherever the published source places it within its unpacked tree, independently of the top-level directory name that source carries and of the working directory the run happens to use; a published source whose unpacked contents carry no engine installer is treated exactly as a source that supplies no installer.
- **FR-3**: When the configured engine source cannot be reached, publishes nothing that can be read, or yields no engine installer, the run ends as a failure, installs and changes no engine, and reports that it cannot determine the engine version together with the required minimum engine version and the action the user can take.
- **FR-4**: The run hands the obtained installer the engine's own published inputs describing the configured source and the installation targets and passes it no options of its own; the version the run treats as available is the one that installer reports when asked without installing anything, and the engine left in place is the one that installer writes when it is asked to install.
- **FR-5**: A successful default installation leaves a runnable engine at or above the client's declared minimum that answers its own version report, and leaves the client using that engine with no further configuration, so the one documented line yields a working pair and running it again keeps an equal or newer engine instead of taking it backwards.
- **FR-6**: The acquisition route of the default installation is verified for real: the published source is fetched across an actual network connection served from within the verification environment, the fetched source is unpacked, and the engine installer is located within that unpacked tree, so that a fault in fetching, unpacking or locating it changes the verification's result instead of passing; none of those steps is replaced by a substitute.
- **FR-7**: The same verification covers a source whose top-level directory name differs from any name the run might expect, a source that carries no installer, and a source that cannot be reached, and each case produces the success or the failure this specification states rather than a silent pass.
- **FR-8**: The same verification covers an installer whose own answers vary — the version it offers, a failure to report that version, and a failure to install — and shows that the run's decision and its installed, kept or replaced report follow those answers and that the installer received the engine's published inputs rather than options of the run's own.
- **FR-9**: The user documentation describes the default installation as obtaining the engine's installer from the configured engine source across the network, states that nothing has to be installed beforehand, and states what the reader sees when that source cannot yield a supported engine.

## User Stories

- As a reader following the installation documentation, I want the one documented action to leave a working client and a supported engine, so that I do not have to find, install or version-match a second program.
- As a reader whose configured engine source cannot provide a supported engine, I want the failure to name the required minimum and what I can do, so that I am not left with a pair that looks installed but does not work.
- As a maintainer, I want the verification to exercise the real acquisition route, so that a fault in reaching the source or locating its installer cannot pass every check while the documented installation fails.
- As a maintainer, I want the verification to prove the obtained installer receives the engine's published inputs, so that a change which invents run-specific options is caught.

## Acceptance Criteria

- **AC-1**: With a source reached across the network that publishes an engine source whose top-level directory carries a name the run did not choose and whose tree contains the engine installer, a default run ends successfully, places the client, and leaves an engine at or above the declared minimum that answers its own version report.
- **AC-2**: With a source reached across the network that publishes an engine source carrying no installer, a default run ends non-zero, reports that it cannot determine the engine version together with the required minimum engine version and the action available, and leaves no engine installed.
- **AC-3**: With a source that cannot be reached, a default run ends non-zero with the same required content and leaves no engine installed.
- **AC-4**: A default run against a source reached across the network leaves the engine version that the obtained installer reported as available and reports it as installed; with an engine already present at an equal or newer version no installation happens and the run reports it as kept.
- **AC-5**: After a successful default run, the client's engine-backed behavior works against the engine that run placed, without an additional installation and without repeating the documented line.
- **AC-6**: A fault deliberately introduced into fetching the published source, into unpacking the fetched source, or into locating the installer within it changes the verification's result to a failure instead of a pass.
- **AC-7**: The verification exercises the differing top-level directory name, the source without an installer, the unreachable source, the installer's varying offered version, its failure to report a version and its failure to install, and each case yields the outcome this specification states.
- **AC-8**: The verification fails when the obtained installer receives an option of the run's own instead of the engine's published inputs, or when the run's decision or its installed, kept or replaced report does not follow the installer's answers.
- **AC-9**: Review of the user documentation finds the default installation described as obtaining the engine's installer from the configured source across the network, the absence of any prior installation stated, and the reader's outcome for a source that cannot yield a supported engine stated. Judged by review.

## Work Packages

### 1. Obtaining the installer from the configured source
- When the configured engine source is reached across the network, one default installation obtains the engine's installer from that source by fetching the engine source that source publishes, unpacking it and locating the engine installer within the unpacked tree, with no engine, no engine installer and no local copy of the engine source present beforehand, and with no option, flag or follow-up step from the user.
- The located installer is found wherever the published source places it within its unpacked tree, independently of the top-level directory name that source carries and of the working directory the run happens to use; a published source whose unpacked contents carry no engine installer is treated exactly as a source that supplies no installer.
- When the configured engine source cannot be reached, publishes nothing that can be read, or yields no engine installer, the run ends as a failure, installs and changes no engine, and reports that it cannot determine the engine version together with the required minimum engine version and the action the user can take.
- With a source reached across the network that publishes an engine source whose top-level directory carries a name the run did not choose and whose tree contains the engine installer, a default run ends successfully, places the client, and leaves an engine at or above the declared minimum that answers its own version report.
- With a source reached across the network that publishes an engine source carrying no installer, a default run ends non-zero, reports that it cannot determine the engine version together with the required minimum engine version and the action available, and leaves no engine installed.
- With a source that cannot be reached, a default run ends non-zero with the same required content and leaves no engine installed.

### 2. Delegation and the resulting working pair
- The run hands the obtained installer the engine's own published inputs describing the configured source and the installation targets and passes it no options of its own; the version the run treats as available is the one that installer reports when asked without installing anything, and the engine left in place is the one that installer writes when it is asked to install.
- A successful default installation leaves a runnable engine at or above the client's declared minimum that answers its own version report, and leaves the client using that engine with no further configuration, so the one documented line yields a working pair and running it again keeps an equal or newer engine instead of taking it backwards.
- A default run against a source reached across the network leaves the engine version that the obtained installer reported as available and reports it as installed; with an engine already present at an equal or newer version no installation happens and the run reports it as kept.
- After a successful default run, the client's engine-backed behavior works against the engine that run placed, without an additional installation and without repeating the documented line.

### 3. Verifying the acquisition route for real
- The acquisition route of the default installation is verified for real: the published source is fetched across an actual network connection served from within the verification environment, the fetched source is unpacked, and the engine installer is located within that unpacked tree, so that a fault in fetching, unpacking or locating it changes the verification's result instead of passing; none of those steps is replaced by a substitute.
- The same verification covers a source whose top-level directory name differs from any name the run might expect, a source that carries no installer, and a source that cannot be reached, and each case produces the success or the failure this specification states rather than a silent pass.
- The same verification covers an installer whose own answers vary — the version it offers, a failure to report that version, and a failure to install — and shows that the run's decision and its installed, kept or replaced report follow those answers and that the installer received the engine's published inputs rather than options of the run's own.
- A fault deliberately introduced into fetching the published source, into unpacking the fetched source, or into locating the installer within it changes the verification's result to a failure instead of a pass.
- The verification exercises the differing top-level directory name, the source without an installer, the unreachable source, the installer's varying offered version, its failure to report a version and its failure to install, and each case yields the outcome this specification states.
- The verification fails when the obtained installer receives an option of the run's own instead of the engine's published inputs, or when the run's decision or its installed, kept or replaced report does not follow the installer's answers.

### 4. Documenting how the documented installation obtains the engine
- The user documentation describes the default installation as obtaining the engine's installer from the configured engine source across the network, states that nothing has to be installed beforehand, and states what the reader sees when that source cannot yield a supported engine.
- Review of the user documentation finds the default installation described as obtaining the engine's installer from the configured source across the network, the absence of any prior installation stated, and the reader's outcome for a source that cannot yield a supported engine stated. Judged by review.

## Scope Boundaries

- Verifying the combined default installation through a real fetch of the published engine source across a network connection, its unpacking, and the location of the engine installer within the unpacked tree
- Covering source trees whose top-level directory name is not fixed, source trees that carry no installer, sources that cannot be reached, and installers whose own answers vary
- Proving the obtained installer receives the engine's published inputs rather than options of the run's own, and that the run's decision and its installed, kept or replaced report follow that installer's answers
- Fixing any defect in the combined installation that the strengthened verification exposes
- Stating in the user documentation that the default installation obtains the engine's installer across the network and what the reader sees when that cannot yield a supported engine
- Changing the engine's own installer, its published inputs or its version semantics; that behavior belongs to the engine's own change
- Changing the client's machine-readable commands, its interactive session or its rendering
- Changing the declared minimum supported engine version or the version ordering rules
- Changing the profile editing, the fresh-shell check, the launcher placement or the uninstall behavior
- Assigning, promising or rewriting release versions or tags
- Adding a product option, flag or follow-up step to the documented installation
- Requiring the public network, a hosted account or any credential while verifying the default installation

## Risks

- The engine's installer belongs to the engine project, which is not available during the task, so a divergence between the substitute and the real installer can still pass; the verification proves this side's handling of the installer's contract, not the engine's own behavior.
- A network connection served from within the verification environment may not reproduce every behavior of a real hosting service, such as redirects, chunked transfer, an absent length or an authentication prompt, so a hosting-service-only failure could still escape.
- Replacing a substitute with a real fetch makes the verification depend on the size of the published source and the duration of its transfer; an unbounded or overly generous wait could hide a stalled acquisition.
- The documented installation names a fixed revision, so until the release moves it the documented promise is verified against current repository content while the documented line resolves to an older revision that may lack the combined behavior.
- The layout assumption — one top-level directory with the installer at its root — may not hold for every source a user configures, in which case a valid source could be reported as carrying no installer.
- Strengthening the verification may expose defects in the existing combined installation and expand the change beyond verification itself.

## Open Questions

- None.

## Assumptions

- The configured engine source is a location reached across the network by default and a local copy of the engine source only when the user points the run at one; the network route is the default and the local route keeps its current behavior.
- A network connection served from within the verification environment is the real connection this side needs; the public network is not required.
- The engine source published by a remote source places its tree under one top-level directory whose name the run does not control, with the engine installer at the root of that tree.
- The existing installer substitute keeps serving the cases about the installer's own answers, provided the fetching, unpacking and locating steps are real.
- The declared minimum supported engine version keeps its current value.
- Where the strengthened verification exposes a defect in the combined installation, the defect is fixed in this repository rather than the verification being relaxed.

## Related Documents

- README.md
- CHANGELOG.md
- releases/0.2.0/plan.md
- releases/0.2.0/release.md

## Revision History

- 1 — initial specification for the release-audit finding that the documented single-command installation is unverified against the real engine acquisition route
- 2 — grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria each, and removed implementation detail from every product-facing list
- 3 — gave every work package an explicit title
- 4 — removed the remaining implementation detail from the constraints and risks


## Summary

No working action channel: every JSON action object I emit (read_file, run, etc.) is rejected by the runtime with "Invalid reply. Return one or more JSON action objects using: list_files, read_file, write_file, delete_file, run, done, fail." I cannot read a file, write the missing test cases, or run the repository gate, so I can neither implement the remaining work nor honestly report a passing gate. Repair needed: restore/define the tool channel so the listed JSON action objects are actually executed (the payload shape I emit already matches the required {"action": ..., ...} form).

State to resume from (unchanged, nothing was verified in this attempt): the remaining failure is exactly the reviewer's finding — tests/test_install_acquisition.py ends at line 140 with a '# APPEND-MARKER' comment and defines no test case, so 'python3 -m unittest discover -s tests -p test_install_acquisition.py' exits 5 with NO TESTS RAN. Work left: (1) append one test per required scenario after the existing helpers and delete the marker — served source with an unexpected top-level directory name and an installer present (success, client placed, engine answers 'version --json' at or above the declared minimum), served source with no installer (non-zero, version-undetermined message plus required minimum plus available action, no engine), unreachable host (same failure content, no engine), engine already at equal/newer version (kept), engine at an older version (replaced); (2) installer-answer cases via the stub's env switches (FORGEL_STUB_ENGINE_AVAILABLE, FORGEL_STUB_ENGINE_AVAILABLE_EXIT, FORGEL_STUB_ENGINE_INSTALL_EXIT) asserting install.sh's decision and its installed/kept/replaced report follow the answer and that the recorded invocation carries FORGEL_SOURCE/FORGEL_REF inputs and no options of install.sh's own; (3) fault-injection tests for fetch (truncated/error response), unpack (non-gzip-tar body) and installer lookup (tree without the installer) each turning the run into the specified failure; (4) make install.sh's engine failure report include the 'cannot determine the engine version' phrasing on every failure path of engine_obtain_installer so the no-installer and unreachable cases satisfy the stated content; (5) confirm the README states that the default installation obtains the engine's installer from the configured source across the network, that nothing must be installed beforehand, and what the reader sees when the source yields no supported engine; (6) run 'python3 -m unittest discover -s tests' and leave it green.

## Files Changed

- none

## Commands

- `["python3", "-c", "import inspect, tests.test_install as m; print(inspect.signature(m._run)); print(inspect.signature(m._declared_minimum)); print(inspect.signature(m.InstallerCase.__init__)); print([n for n in dir(m.InstallerCase) if not n.startswith('__')]); print(m.INSTALL_SH, m.STUB_ENGINE_INSTALL)"]` → exit 0
- `["python3", "-c", "import inspect,tests.test_install as m;[print('=====',n,inspect.getsource(getattr(m,n))) for n in ('_run','_declared_minimum','InstallerCase')]"]` → exit 0
- `["python3", "-c", "import inspect,tests.test_install as m;[print('=====',n,inspect.getsource(getattr(m,n))) for n in ('_Installation','_shared_source')]"]` → exit 0
- `["python3", "-c", "import inspect,tests.test_install as m;[print('=====',n,inspect.getsource(getattr(m,n))) for n in ('_installer_environment','_installed_version')]"]` → exit 0
- `["python3", "-c", "import inspect,tests.test_install as m;[print('=====',n,inspect.getsource(getattr(m,n))) for n in ('_engine_environment','_clean_environment')]"]` → exit 0
- `["grep", "-n", "-E", "def test_|_run\\(|install\\(|launcher|version", "tests/test_install_engine.py"]` → exit 0
- `["grep", "-n", "-A", "14", "def engine_version", "tests/test_install_engine.py"]` → exit 0
- `["grep", "-n", "-E", "^def |^COMMANDS|version", "forgel_code/cli.py"]` → exit 0
- `["sed", "-n", "391,470p", "forgel_code/cli.py"]` → exit 0
- `["sed", "-n", "20,60p", "forgel_code/cli.py"]` → exit 0
- `["grep", "-rn", "-E", "cannot determine|carries no install|unreadable archive|across the network", "tests", "README.md"]` → exit 0

## Final Test Output

```
not run
```

## Actions

- read_files: 2 file(s)
- run: ['python3', '-c', "import inspect, tests.test_install as m; print(inspect.signature(m._run)); print(inspect.signature(m._declared_minimum)); print(inspect.signature(m.InstallerCase.__init__)); print([n for n in dir(m.InstallerCase) if not n.startswith('__')]); print(m.INSTALL_SH, m.STUB_ENGINE_INSTALL)"] — inspect the imported test helpers instead of re-reading the file
- run: ['python3', '-c', "import inspect,tests.test_install as m;[print('=====',n,inspect.getsource(getattr(m,n))) for n in ('_run','_declared_minimum','InstallerCase')]"] — read the helper sources with a single-line command
- run: ['python3', '-c', "import inspect,tests.test_install as m;[print('=====',n,inspect.getsource(getattr(m,n))) for n in ('_Installation','_shared_source')]"] — learn the installation fixture environment
- run: ['python3', '-c', "import inspect,tests.test_install as m;[print('=====',n,inspect.getsource(getattr(m,n))) for n in ('_installer_environment','_installed_version')]"] — learn the environment PATH and version helpers
- run: ['python3', '-c', "import inspect,tests.test_install as m;[print('=====',n,inspect.getsource(getattr(m,n))) for n in ('_engine_environment','_clean_environment')]"] — learn how the engine side is configured for the real installer
- read_file: tests/stub_engine/install.sh — read the installer stand-in contract
- search_files: def run|def reported_version|class Engine|class EngineError @ forgel_code
- run: ['grep', '-n', '-E', 'def test_|_run\\(|install\\(|launcher|version', 'tests/test_install_engine.py'] — see how existing engine tests drive the run and read the engine
- run: ['grep', '-n', '-A', '14', 'def engine_version', 'tests/test_install_engine.py'] — see how a test reads the engine version report
- run: ['grep', '-n', '-E', '^def |^COMMANDS|version', 'forgel_code/cli.py'] — find the client command that exercises the engine
- run: ['sed', '-n', '391,470p', 'forgel_code/cli.py'] — read main() engine checks
- run: ['sed', '-n', '20,60p', 'forgel_code/cli.py'] — see the command list and how a command maps to engine arguments
- run: ['python3', '-c', "data=open('forgel_code/compat.py').read().splitlines();print(len(data));print(chr(10).join(data[:120]))"] — print the compat module head
- run: ['grep', '-rn', '-E', 'cannot determine|carries no install|unreadable archive|across the network', 'tests', 'README.md'] — check existing expectations about failure wording and the README
- search_files: engine @ README.md
