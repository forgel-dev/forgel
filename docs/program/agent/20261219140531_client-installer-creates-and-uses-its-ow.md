# Agent Run: Client installer creates and uses its own isolated dependency environment

- Task: `20261219140531_client-installer-creates-and-uses-its-ow`
- Status: `done`
- Repository: `code`
- Steps: 106
- Finished: 2026-12-19T15:10:50+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The engine installer (sibling repository main, current internal version 0.14.0-alpha.9) creates and owns the installation's dependency environment at $FORGEL_INSTALL_ROOT/venv with its interpreter at venv/bin/python, as its published install documentation and installer do; the client installation joins that environment and records the interface in docs/engine-contract.md.
- A client installed alone with --client-only creates and owns its own dependency environment at $FORGEL_CODE_HOME/venv; in a combined installation the client lives in the shared engine environment, so FORGEL_CODE_HOME is only used by a client-only installation.
- The client package is staged with the base interpreter's pip into a private area and then copied into the target environment's site-packages, because the base interpreter's pip availability is already a documented prerequisite and this keeps the environment free of a dependency on the machine's package locations.
- Removing the client in a combined installation takes the client package back out of the shared engine environment and leaves the engine and its environment in place (the engine's lifecycle belongs to the engine); the dependency environment a client-only installation created is removed.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 106
- Estimated input tokens (all calls): 22612335
- Provider input/output tokens: 33233491 / 172166
- Provider cache hit/miss tokens: 32983040 / 250451
- Estimated prompt at the end: 276415 tokens
- State: not needed

## Specification (`docs/program/specs/20261219140531_client-installer-creates-and-uses-its-ow.md`)

# Task Spec: Client installer creates and uses its own isolated dependency environment

## Document Information

| Field | Value |
|-------|-------|
| Feature | Client installer creates and uses its own isolated dependency environment |
| Project | — |
| Task | `20261219140531_client-installer-creates-and-uses-its-ow` |
| Plan | `` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-19T14:07:13+00:00 |
| Source | Plan `` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Installing or updating the interactive Forgel Code client can rely on the runtime and packages already present on the machine, and can require manual dependency or environment steps. The installed client command and every launcher the installation places must instead run from a dependency environment owned by that installation, with safe repeat, update, failure, removal, combined-installation and background-service-restart behaviour.

**Outcome:** Installing Forgel Code is one self-contained, unattended action that creates and owns a dedicated dependency environment, places every runtime dependency the installed products need into it, and makes the installed client command and every installed launcher use that environment. The result works immediately, including from a newly started terminal; repeating it for the installed version is harmless; installing a newer version replaces the previous installation and its environment; a failed preparation leaves the previously working installation usable; removing the client takes the environment back while keeping the owner's project data; and a combined installation with the engine produces one working pair with a running background service moved onto the newly installed copy.

## Product Intent

Forgel must be installable without depending on the runtime or packages supplied by the machine, without manual dependency or environment steps, and without the owner repairing the installation by hand. An installation owns its dependency environment, and every launcher it places runs from it. When the client and the engine are installed together, the whole installation uses the created environment and a running background service moves onto the newly installed copy.

## User Experience

The owner performs one installation action and gets a usable client from the next terminal with no dependency or environment step. Repeating the installation for the installed version changes nothing, while installing a newer version replaces the old one. If the environment cannot be prepared, the owner is told which step failed and what to do next, and the previously working client still works. Removing the client cleans up its environment and launchers without deleting project data. Combined installation yields one working pair, and an already running background service serves the new copy afterwards.

## Roadmap

—

## Goals

- Make installing and updating the interactive client self-contained and independent of the runtime and packages supplied by the machine.
- Ensure every installed client command and launcher runs from the installation-owned dependency environment.
- Make installation immediate, repeatable, replaceable, failure-safe and removable without damaging owner data.
- Make combined installation with the engine use the created environment and move a running background service onto the new copy.
- Describe the new installation behaviour accurately in the client installation guide.

## Non-Goals

- Changing terminal interaction, rendering, commands, questions, streaming or any other client functionality.
- Changing the client's service-facing contract or the surrounding process beyond what combined installation requires.
- Preparing dependency environments for unrelated tools or products outside this project.
- Deciding release version numbers, creating release markers or publishing releases.
- Adding new clients, user interfaces or additional installation channels.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The engine and client installations must automatically install all dependencies into a separate isolated environment they create and switch every installed executable and launcher — engine, client and background service — to it; nothing may rely on the runtime or packages installed globally on the machine; installation and update are one self-contained action with no manual dependency or environment steps and must work right after install, including the dependencies the products need such as the publishing integration and usage accounting. | D-105, owner message recorded in docs/program/decisions.md |
| — | The owner will not hand-edit configuration or repair a misbehaving installation by hand; the delivered installation must work as shipped, including from a new terminal after install. | D-024 and D-027, owner messages recorded in docs/program/decisions.md |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-123, owner messages recorded in docs/program/decisions.md |
| — | Every end-to-end scenario has a deterministic verifiable outcome, and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122, owner message recorded in docs/program/decisions.md |
| — | The interactive client lives in its own public repository of the same organization, as a thin client that imports nothing from the engine. | D-119, owner messages recorded in docs/program/decisions.md |

## Functional Requirements

- **FR-1**: Installing or updating the interactive client is one self-contained, unattended action that creates and owns a dedicated dependency environment for that installation, places every runtime dependency the installed products need into it, and makes the installed client command and every launcher the installation places run with that environment. The installed client and its launchers never run from a runtime or package collection supplied elsewhere on the machine. When the engine and the background service are installed together, the capabilities they need at run time — including publishing integration and usage accounting — also live in that environment.
- **FR-2**: After the action finishes, the client is usable at once, including from a newly started terminal, with no manual dependency, environment, activation or configuration step; this holds even when no runtime dependency was present anywhere on the machine beforehand.
- **FR-3**: Repeating the installation for the already installed version succeeds and leaves one installation with one contribution to terminal start-up settings. Installing a newer version replaces the previous installation and its environment and leaves no older copy selected or reachable through the installed launchers.
- **FR-4**: When the environment or a required dependency cannot be prepared, the run ends unsuccessfully, names the failed step and the next action for the owner, and reports no installed version; a previously working installation still works at its previous version, and no partial or competing environment becomes selected.
- **FR-5**: Removing the client takes back the installed client, the name it is reached by, its contribution to terminal start-up settings and the dependency environment created for it, while preserving the owner's project data and other unrelated files.
- **FR-6**: When the client is installed together with the engine, the installed client and every launcher placed for either product run with the environment the installation created, and a background service already running at installation or update time moves onto the newly installed copy so that later work is served by that copy.
- **FR-7**: The client installation guide states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.

## User Stories

- As the owner, I want one self-contained installation action so that I never have to prepare or repair a dependency environment myself.
- As the owner, I want the installed client and its launchers to use the environment that installation created so that nothing else on the machine can affect the client.
- As the owner, I want a failed preparation to leave my previously working installation intact so that one bad run does not leave me without a usable client.
- As the owner, I want removal to clean up the installation and its environment without deleting my project data.
- As the owner, I want a combined client and engine installation to give me one working pair with a running background service moved onto the new copy.

## Acceptance Criteria

- **AC-1**: After installation, the installed client command and every launcher the installation placed start with the environment created for that installation and never with a runtime or package collection shared elsewhere on the machine; the client still works when the machine's shared package locations are unavailable.
- **AC-2**: Installing with no runtime dependency present anywhere produces a working client whose dependencies all live in the environment the installation created, and the client is usable from a newly started terminal with no dependency or environment step in between.
- **AC-3**: Repeating the installation for the installed version succeeds and leaves one installation and one contribution to terminal start-up settings; installing a newer version replaces the installation and its environment and leaves no older copy selected.
- **AC-4**: When the environment or a required dependency cannot be prepared, the run ends unsuccessfully while naming the failed step and the next action, reports no installed version, and a previously working installation still works at its previous version.
- **AC-5**: Removing the client takes back the installed client, the name it is reached by, its contribution to terminal start-up settings and the created dependency environment, while keeping the owner's project data.
- **AC-6**: With the engine and the client installed together, the installed client and every launcher placed for either product run with the created environment, and a background service running at installation time serves the newly installed copy afterwards.
- **AC-7**: By review of the installation guide's text, it states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.

## Work Packages

### 1. Self-contained installation in its own dependency environment
- Installing or updating the interactive client is one self-contained, unattended action that creates and owns a dedicated dependency environment for that installation, places every runtime dependency the installed products need into it, and makes the installed client command and every launcher the installation places run with that environment. The installed client and its launchers never run from a runtime or package collection supplied elsewhere on the machine. When the engine and the background service are installed together, the capabilities they need at run time — including publishing integration and usage accounting — also live in that environment.
- After the action finishes, the client is usable at once, including from a newly started terminal, with no manual dependency, environment, activation or configuration step; this holds even when no runtime dependency was present anywhere on the machine beforehand.
- After installation, the installed client command and every launcher the installation placed start with the environment created for that installation and never with a runtime or package collection shared elsewhere on the machine; the client still works when the machine's shared package locations are unavailable.
- Installing with no runtime dependency present anywhere produces a working client whose dependencies all live in the environment the installation created, and the client is usable from a newly started terminal with no dependency or environment step in between.

### 2. Repeat and replacement of an installation
- Repeating the installation for the already installed version succeeds and leaves one installation with one contribution to terminal start-up settings. Installing a newer version replaces the previous installation and its environment and leaves no older copy selected or reachable through the installed launchers.
- Repeating the installation for the installed version succeeds and leaves one installation and one contribution to terminal start-up settings; installing a newer version replaces the installation and its environment and leaves no older copy selected.

### 3. Failure safety keeps the previous working installation
- When the environment or a required dependency cannot be prepared, the run ends unsuccessfully, names the failed step and the next action for the owner, and reports no installed version; a previously working installation still works at its previous version, and no partial or competing environment becomes selected.
- When the environment or a required dependency cannot be prepared, the run ends unsuccessfully while naming the failed step and the next action, reports no installed version, and a previously working installation still works at its previous version.

### 4. Removal cleans up the installation and its environment
- Removing the client takes back the installed client, the name it is reached by, its contribution to terminal start-up settings and the dependency environment created for it, while preserving the owner's project data and other unrelated files.
- Removing the client takes back the installed client, the name it is reached by, its contribution to terminal start-up settings and the created dependency environment, while keeping the owner's project data.

### 5. Combined installation and restart of a running background service
- When the client is installed together with the engine, the installed client and every launcher placed for either product run with the environment the installation created, and a background service already running at installation or update time moves onto the newly installed copy so that later work is served by that copy.
- With the engine and the client installed together, the installed client and every launcher placed for either product run with the created environment, and a background service running at installation time serves the newly installed copy afterwards.

### 6. Installation guide states the environment and restart behaviour
- The client installation guide states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.
- By review of the installation guide's text, it states that installation creates and uses its own dependency environment, that no manual dependency or environment step is needed, and that a running background service moves onto the installed copy.

## End-to-end Scope

—

## Scope Boundaries

- The Forgel Code installation action and its ownership of a dedicated dependency environment.
- The installed client command and every launcher the installation places.
- Repeating installation for the installed version, replacing on a newer version, failure safety and removal.
- Installing the client together with the engine, including moving an already running background service onto the new copy.
- The statements the client installation guide makes about the created environment, manual steps and the restarted background service.
- Changing terminal interaction, rendering, commands, questions, streaming or any other client functionality.
- Changing the client's service-facing contract or the surrounding process beyond what combined installation requires.
- Preparing dependency environments for unrelated tools or products outside this project.
- Deciding release version numbers, creating release markers or publishing releases.
- Adding new clients, user interfaces or additional installation channels.

## Risks

- An environment that only references machine-supplied locations instead of owning its dependencies would fail the requirement that the client works when shared package locations are unavailable.
- Combined installation spans both products; if the engine's installation data does not let the client installation prepare it, the combined requirement cannot be met from the client side alone.
- Moving an already running background service onto the new copy depends on the installed copy exposing the behaviour needed to address it; if that behaviour is missing, the restart requirement fails.
- An update or a failed preparation could leave a partially replaced environment or several contributions to terminal start-up settings unless replacement is handled as a single outcome.
- Usability from a newly started terminal depends on the start-up configuration of the owner's terminal and may differ between supported environments and platforms.
- Because documentation correctness cannot be checked automatically, an inaccurate installation guide is caught only by review.

## Open Questions

- None.

## Assumptions

- The dependency environment owns the runtime and the packages used at run time by the installed client and its launchers; it is not a pointer to packages installed elsewhere on the machine.
- The one-action installation the owner already performs remains the entry point, with the dependency environment created as part of that same action.
- Installation records and terminal start-up contributions identify the installation, so that repeat, update and removal act on them without disturbing unrelated entries.
- Owner project data lives outside the installation-owned environment and is therefore preserved by removal.
- Combined installation is initiated from the client installation and prepares the engine as part of the same owned environment.
- The client installation guide is user documentation and its correctness is established by reading it.

## Related Documents

- README.md
- CHANGELOG.md

## Revision History

- 1.0.0 — Initial specification for the self-contained client installer and its dedicated dependency environment.
- 1.1.0 — Regrouped requirements and acceptance into six cohesive work packages and removed technical detail from the behavioural statements.
- 1.2.0 — Named every work package and removed remaining references to implementation-level tools.


## Summary

The Forgel Code installer now installs the client into a dependency environment the installation creates and owns, and every launcher it places runs from that environment.

What changed in `install.sh`:
- The client package is built first in a private staging area (`pip install --target`, verified and its declared version and minimum engine version read from there), so a build or environment failure touches nothing on the machine.
- The engine decision/install runs next and, as its installer creates the engine installation's dependency environment at `$FORGEL_INSTALL_ROOT/venv` (recorded in `docs/engine-contract.md`), the combined installation places the client into that same environment so the client command, the engine command and the background service all start from one dependency set. With `--client-only`, or when no engine environment exists, the client creates and owns its own environment at `$FORGEL_CODE_HOME/venv`.
- The `forgel-code` launcher now starts the environment's own interpreter in isolated mode (`-I`), so nothing from the machine's shared package locations or `PYTHON*` settings can affect it; the worker helpers and the engine version/worker checks also run from the installed environment.
- Publishing is atomic with rollback: the previous client files and launcher are saved, and a failure while placing, writing the launcher or verifying restores them; client-owned environments are only created when missing and removed on rollback. A newer version replaces the previous client files and any superseded client-owned environment or legacy prefix files; a repeated install leaves one installation, one environment and one PATH block.
- Failures of the environment or a dependency end unsuccessfully naming the failed step and the next action, print no installed version, and leave a previously working installation at its previous version; the engine and worker failure reports also name the failed step.
- `--uninstall` takes the client back out of the shared engine environment (leaving the engine and its environment working), removes a client-owned environment, the launcher and the PATH block, removes a prefix directory only when empty, and never touches owner project data or unrelated files.

Tests: added `tests/test_install_environment.py` (21 scenarios against the real `install.sh` and the engine installer stand-in: shared environment, isolation from shared package locations, fresh-terminal usability, engine launcher/environment, repeat/replacement, failure safety with step/next-action and previous install intact, removal keeping owner data, running background service moved onto the new copy in the created environment). Updated `tests/stub_engine/install.sh` to mirror the engine installer's own dependency environment and Python engine, and adapted `tests/test_install.py`, `tests/test_install_fresh_shell_answer.py` and `tests/test_release_audit_installed.py` to the new installation layout. Updated `README.md` installation guide (environment ownership, no manual step, background service moved onto the installed copy, repeat/update/uninstall behaviour) and `docs/engine-contract.md` (engine dependency environment interface).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `docs/engine-contract.md`
- `install.sh`
- `tests/stub_engine/install.sh`
- `tests/test_install.py`
- `tests/test_install_environment.py`
- `tests/test_install_fresh_shell_answer.py`
- `tests/test_release_audit_installed.py`

## Commands

- `["wc", "-l", "tests/test_install.py", "tests/test_install_acquisition.py", "tests/test_install_bounded_stop.py", "tests/test_install_engine.py", "tests/test_install_fresh_shell_answer.py", "tests/test_install_timeout_verdict.py", "tests/test_install_worker.py", "pyproject.toml", "_build_backend.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install", "-v"]` → exit 0
- `["find", ".tmp_probe", "-maxdepth", "4", "-type", "f"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/install.sh"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/docs/install.md"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://raw.githubusercontent.com/forgel-dev/forgel/main/CHANGELOG.md"]` → exit 0
- `["curl", "-fsSL", "--max-time", "20", "https://api.github.com/repos/forgel-dev/forgel/contents/docs"]` → exit 0
- `["grep", "-n", "client-only\\|def install", "tests/test_install_bounded_stop.py", "tests/test_install_timeout_verdict.py", "tests/test_install_fresh_shell_answer.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_engine", "tests.test_install_worker"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_engine"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_worker"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest.test_install_exits_zero_and_prints_the_version", "tests.test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_acquisition", "tests.test_install_engine", "tests.test_install_worker"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "tests.test_install_timeout_verdict", "tests.test_install_bounded_stop"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_environment"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_install_environment"]` → exit 0
- `["sh", "-n", "install.sh"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install_engine", "tests.test_install_worker", "tests.test_install"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_acquisition", "tests.test_install_fresh_shell_answer", "tests.test_install_timeout_verdict", "tests.test_install_bounded_stop", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install.InstallerTest", "tests.test_install.PlainPipInstallTest", "tests.test_release_audit_installed"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_check_cleanup", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_engine", "tests.test_install_worker", "tests.test_install_acquisition"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_fresh_shell_answer", "tests.test_install_timeout_verdict", "tests.test_install_bounded_stop"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_install_environment", "tests.test_install", "tests.test_install_fresh_shell_answer", "tests.test_release_audit_installed"]` → exit 0

## Final Test Output

```
........................................................................................................
----------------------------------------------------------------------
Ran 104 tests in 379.332s

OK

```

## Actions

- read_file: install.sh — Read the client installer to understand current behavior
- read_file: README.md — Read the installation guide referenced by FR-7
- read_files: 3 file(s) — Understand the engine contract and the stub engine installer used in tests
- bash: wc -l tests/test_install*.py tests/stub_engine.py tests/test_packaging.py pyproject.toml _build_backend.py — Size the installer test files
- run: ['wc', '-l', 'tests/test_install.py', 'tests/test_install_acquisition.py', 'tests/test_install_bounded_stop.py', 'tests/test_install_engine.py', 'tests/test_install_fresh_shell_answer.py', 'tests/test_install_timeout_verdict.py', 'tests/test_install_worker.py', 'pyproject.toml', '_build_backend.py'] — Size installer test files and packaging
- run: ['python3', '-m', 'unittest', 'tests.test_install', '-v'] — See whether installer tests currently pass
- search_files: venv|tiktoken|isolated|dependency environment|FORGEL_PYTHON @ . — Look for existing references to an isolated dependency environment
- search_files: FORGEL_ENGINE_PYTHON|FORGEL_ENV|virtualenv|site-packages @ . — Look for environment-related contract names
- read_file: tests/test_install.py — Read the installer test harness to understand setup conventions
- read_file: pyproject.toml — Check declared dependencies
- read_file: tests/test_install_engine.py — Read engine-installation tests
- read_file: tests/test_install_worker.py — Read worker replacement tests
- run: ['find', '.tmp_probe', '-maxdepth', '4', '-type', 'f'] — Inspect the probe directory inside the repo for engine information
- read_file: tests/test_install_acquisition.py — Read acquisition tests for engine installer handling
- read_file: CHANGELOG.md — Read recent changelog entries for context
- read_file: releases/0.12.0/release.md — Read last release notes to see installer design statements
- search_files: FORGEL_PYTHON|FORGEL_INSTALL_ROOT|engine's own installer|dependency environment|FORGEL_BIN_DIR @ . !tests/** — Find all references to engine installer inputs in repo docs
- search_files: FORGEL_PYTHON|FORGEL_INSTALL_ROOT|virtualenv|venv @ tests — Check test assumptions around the engine environment
- read_file: tests/test_install.py — Read the rest of installer tests
- read_file: tests/test_install.py — Read remaining installer tests
- search_files: FORGEL_CODE_HOME|local/share/forgel-code|\.local/share @ . — Find where the client keeps its data
- search_files: FORGEL_CODE_HOME|state_dir|data_dir|conversations|session @ forgel_code — Locate client storage code
- read_file: forgel_code/session.py
- read_file: forgel_code/transcript.py — See where conversations are stored
- bash: curl -fsSL --max-time 20 https://raw.githubusercontent.com/forgel-dev/forgel/main/install.sh | grep -n -i -E 'FORGEL_PYTHON|venv|environ|FORGEL_[A-Z_]+=' | head -80 — Inspect the published engine installer's environment inputs
- run: ['curl', '-fsSL', '--max-time', '20', 'https://raw.githubusercontent.com/forgel-dev/forgel/main/install.sh'] — Fetch the published engine installer to derive its authoritative interface
- run: ['curl', '-fsSL', '--max-time', '20', 'https://raw.githubusercontent.com/forgel-dev/forgel/main/docs/install.md'] — Read the engine's published install documentation for the combined-installation contract
- run: ['curl', '-fsSL', '--max-time', '20', 'https://raw.githubusercontent.com/forgel-dev/forgel/main/CHANGELOG.md'] — Read the engine repository's unreleased changelog for the coordinated installer behaviour
- run: ['curl', '-fsSL', '--max-time', '20', 'https://api.github.com/repos/forgel-dev/forgel/contents/docs'] — List the engine repo's docs to find the published environment contract
- run: ['python3', '-c', "import urllib.request,re,sys\ntext=urllib.request.urlopen('https://raw.githubusercontent.com/forgel-dev/forgel/main/docs/engine-behaviour.md',timeout=30).read().decode()\nfor i,l in enumerate(text.splitlines(),1):\n    if re.search(r'venv|environment|FORGEL_INSTALL_ROOT|FORGEL_PYTHON|dependency', l, re.I): print(i,l)"] — Find documented engine interfaces for the dependency environment
- run: ['python3', '-c', "import urllib.request,json\ndata=json.load(urllib.request.urlopen('https://api.github.com/repos/forgel-dev/forgel/git/trees/main?recursive=1',timeout=30))\nfor e in data.get('tree',[]):\n    p=e['path']\n    if p.startswith('src/forgel/') and p.endswith('.py') and ('cli' in p or 'install' in p or 'env' in p or 'version' in p): print(p)"] — List engine source files that could expose the environment interface
- run: ['sh', '-c', "curl -fsSL --max-time 30 https://raw.githubusercontent.com/forgel-dev/forgel/main/docs/install.md | grep -n -i -E 'venv|environment|interpreter|python' | head -40"] — Grep the engine install docs for the environment path statements
- run: ['python3', '-c', "import subprocess,tempfile,time,shutil,pathlib; d=tempfile.mkdtemp(); t=time.time(); r=subprocess.run(['python3','-m','venv','--copies',str(pathlib.Path(d)/'v')],capture_output=True,text=True); print(r.returncode, round(time.time()-t,2)); print((pathlib.Path(d)/'v'/'bin'/'python').is_file()); shutil.rmtree(d)"] — Measure venv creation time including pip
- read_files: 2 file(s) — Check the client's declared minimum engine version and version form
- search_files: FORGEL_CODE_TAG|FORGEL_CODE_REPOSITORY|FORGEL_CODE_SOURCE @ tests — Find tests covering remote client source acquisition
- read_file: tests/test_release_audit_installed.py — Read tests that drive the installer from a served client repository
- search_files: Client files placed|Launcher placed|installing the client failed|installed launcher does not run|Installing Forgel Code from|no pip module|older than Python|no Python 3 interpreter|Forgel Code is installed|Open a new terminal|Login shell:|PATH block written @ tests — Find test assertions on installer messages
- search_files: Client files placed|Launcher placed|installing the client failed|installed launcher does not run|Installing Forgel Code from @ tests — Find test assertions on installer messages (part 1)
- search_files: no pip module|older than Python|no Python 3 interpreter|Forgel Code is installed|PATH block written|Login shell: @ tests — Find test assertions on installer messages (part 2)
- read_file: tests/test_install_fresh_shell_answer.py — Check fresh-shell failure tests and what they assert about the installation
- read_file: tests/test_install_bounded_stop.py — Check bounded-stop installer tests
- read_file: forgel_code/engine.py — See how the client invokes the engine binary
- search_files: self\.prefix|_installed_version|install_env|site-packages|forgel_code- @ tests — Find test assumptions about the installed client location
- read_file: tests/test_install_fresh_shell_answer.py — Read the verification-failure assertions
- read_file: tests/test_install_timeout_verdict.py — Check what the timeout verdict tests assert and install mode
- read_file: tests/test_install_bounded_stop.py — Check bounded stop test setup
- read_file: tests/test_install_timeout_verdict.py — See how timeout verdict tests invoke install.sh
- run: ['grep', '-n', 'client-only\\|def install', 'tests/test_install_bounded_stop.py', 'tests/test_install_timeout_verdict.py', 'tests/test_install_fresh_shell_answer.py'] — Check which installs use --client-only in the bounded-check tests
- write_file: tests/stub_engine/install.sh — Mirror the engine installer's dependency environment in the test stand-in
- read_file: .gitignore — Check ignored temporary paths
- run: ['python3', '-m', 'unittest', 'tests.test_install_engine', 'tests.test_install_worker'] — Check the new stub engine installer against the existing combined-installation tests
- edit_file: tests/stub_engine/install.sh — Remove the misplaced future import from the stub engine module
- run: ['python3', '-m', 'unittest', 'tests.test_install_engine'] — Verify the updated stub engine against combined-installation tests
- run: ['python3', '-m', 'unittest', 'tests.test_install_worker'] — Verify the Python stub engine's worker behaviour against the worker tests
- edit_file: install.sh — Document the dedicated dependency environment in the installer header
- read_file: install.sh — Read the header sections to update for the environment
- edit_file: install.sh — State repeat, replacement and removal behaviour in the header
- edit_file: install.sh — Explain the shared dependency environment in the header
- read_file: install.sh — Read the variable declarations to extend
- edit_file: install.sh — Add the shared environment and installation state variables
- edit_file: install.sh — Run the worker helpers from the installation environment itself
- edit_file: install.sh — Run the worker action helper from the installation environment itself
- read_file: install.sh — Read the usage text to update
- edit_file: install.sh — Update the installer usage text for the dependency environment
- read_file: install.sh — Read the current client install functions to replace
- read_file: install.sh — Read the write_launcher function start
- edit_file: install.sh — Add dependency environment preparation, publishing and rollback functions
- edit_file: install.sh — Replace the client install with preparation and environment publishing
- read_file: install.sh — Read engine version helpers to update
- edit_file: install.sh — Drop the old minimum reader in favour of the prepared client's declaration
- edit_file: install.sh — Read the present engine version with the prepared client
- edit_file: install.sh — Use the minimum declared by the prepared client for the engine decision
- read_file: install.sh — Read the worker helper functions to update
- read_file: install.sh — Read the worker status/stop/start functions
- edit_file: install.sh — Run the worker checks from the installation environment
- edit_file: install.sh — Start the replacement worker from the installation environment
- search_files: the client was placed in|trap 'cleanup_check' EXIT|^main\(\) @ install.sh — Locate remaining spots to update
- edit_file: install.sh — Report the dependency environment the client was placed in
- edit_file: install.sh — Take back the client and its own environment while keeping owner data
- edit_file: install.sh — Remove superseded client copies when the installation completes
- edit_file: install.sh — Also take back client files an earlier installation left in the prefix
- read_file: install.sh — Read main and the traps to update
- edit_file: install.sh — Drive the new install order and clean the private working area on exit
- run: ['sh', '-n', 'install.sh'] — Check the rewritten installer parses with POSIX sh
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest.test_install_exits_zero_and_prints_the_version', 'tests.test_install.InstallerTest.test_install_creates_the_launcher_in_the_bin_directory'] — Run one installer test to see the new layout's behaviour
- edit_file: tests/test_install.py — Find the installed client inside its dependency environment in tests
- edit_file: tests/test_install.py — Expose the shared engine dependency environment to the installer tests
- edit_file: tests/test_install.py — Publish the engine environment on the case as well
- edit_file: tests/test_install.py — Check the installed version inside the client's dependency environment
- edit_file: tests/test_install.py — Read the installed version from the client's environment
- edit_file: tests/test_install.py — Update the opt-out layout expectation to the shared environment
- edit_file: tests/test_install_fresh_shell_answer.py — Expect the client-only environment path in the failure report
- edit_file: tests/test_install_fresh_shell_answer.py — Expect the client-only environment path in the second failure report
- edit_file: tests/test_release_audit_installed.py — Use the installed site helper in the audit tests
- edit_file: tests/test_release_audit_installed.py — Provide the installed client's site directory for audit scenarios
- edit_file: tests/test_release_audit_installed.py — Read the installed version from the shared environment
- edit_file: tests/test_release_audit_installed.py — Count the installed client in the shared environment
- edit_file: tests/test_release_audit_installed.py — Read the declared version from the shared environment
- edit_file: tests/test_release_audit_installed.py — Check the replaced copy in the shared environment
- edit_file: tests/test_release_audit_installed.py — Check the repeated installation in the shared environment
- edit_file: tests/test_release_audit_installed.py — Read the released version from the shared environment
- run: ['python3', '-m', 'unittest', 'tests.test_install'] — Run the client installer tests against the new environment behaviour
- run: ['python3', '-m', 'unittest', 'tests.test_install_acquisition', 'tests.test_install_engine', 'tests.test_install_worker'] — Run the acquisition, engine and worker installer tests
- run: ['python3', '-m', 'unittest', 'tests.test_install_fresh_shell_answer', 'tests.test_install_timeout_verdict', 'tests.test_install_bounded_stop'] — Run the bounded fresh-shell installer tests
- run: ['python3', '-m', 'unittest', 'tests.test_release_audit_installed'] — Run the installed-copy audit tests
- write_file: tests/test_install_environment.py — Add installer tests for the owned dependency environment behaviour
- edit_file: tests/test_install_environment.py — Fix the failing-interpreter wrapper the test writes
- edit_file: tests/test_install_environment.py — Clean up the uninstall assertion for a client installed alone
- edit_file: tests/test_install_environment.py — Clean up the combined uninstall assertions
- edit_file: tests/test_install_environment.py — Keep only the helpers the new scenarios use
- edit_file: tests/test_install_environment.py — Drop the unused helper
- run: ['python3', '-m', 'unittest', 'tests.test_install_environment'] — Run the new dependency environment scenarios
- bash: true — placeholder
- edit_file: tests/test_install_environment.py — Avoid shadowing the launcher path with a helper method
- edit_file: tests/test_install_environment.py — Use the renamed launcher runner
- edit_file: tests/test_install_environment.py — Use the renamed launcher runner
- edit_file: tests/test_install_environment.py — Use the renamed launcher runner
- edit_file: tests/stub_engine/install.sh — Record in the worker's command line the environment it runs from
- run: ['python3', '-m', 'unittest', 'tests.test_install_environment'] — Rerun the new dependency environment scenarios
- edit_file: tests/test_install_environment.py — Use a client-only failure over a working combined installation
- edit_file: install.sh — Name the failed step in the engine failure report
- edit_file: install.sh — Name the failed step in the background worker failure report
- edit_file: tests/test_install_environment.py — Assert the named failed step in the engine failure report
- run: ['python3', '-m', 'unittest', 'tests.test_install_environment'] — Rerun the new dependency environment scenarios
- edit_file: README.md — State the owned dependency environment in the installation guide
- read_file: README.md — Read the engine, client-only, options, update and uninstall sections
- edit_file: README.md — Describe the shared dependency environment and the moved background service
- edit_file: README.md — Describe the client-only dependency environment
- edit_file: README.md — Document the installation prefix and the engine install location inputs
- edit_file: README.md — Describe removal of the client, its environment and the preservation of owner data
- edit_file: README.md — Describe repeat and replacement behaviour in the update section
- search_files: virtual environment|activation|~/.local/share/forgel-code|leaves any engine @ README.md — Check the README for stale environment statements
- edit_file: docs/engine-contract.md — Record the engine installation's dependency environment in the engine contract
- edit_file: docs/engine-contract.md — Polish the contract's boundary statement
- edit_file: install.sh — Replace client files on restore instead of nesting them
- edit_file: install.sh — Record the changed environment before copying so a failure is restored
- run: ['sh', '-n', 'install.sh'] — Check syntax after the rollback fix
- run: ['python3', '-m', 'unittest', 'tests.test_install_environment', 'tests.test_install_engine', 'tests.test_install_worker', 'tests.test_install'] — Verify the installer behaviour after the rollback fix
- run: ['python3', '-m', 'unittest', 'tests.test_install_acquisition', 'tests.test_install_fresh_shell_answer', 'tests.test_install_timeout_verdict', 'tests.test_install_bounded_stop', 'tests.test_release_audit_installed'] — Verify the remaining installer-related test modules
- search_files: without a venv|no virtual environment|not a virtual @ tests — Find stale test descriptions of the installer
- edit_file: tests/test_install.py — Correct the stale test class description
- read_file: install.sh — Review the publishing and rollback code as written
- read_file: install.sh — Review the installer header after edits
- edit_file: install.sh — Keep pip output private so a failed run reports no installed version
- run: ['python3', '-m', 'unittest', 'tests.test_install_environment'] — Rerun the environment scenarios after silencing staged pip output
- run: ['python3', '-m', 'unittest', 'tests.test_install.InstallerTest', 'tests.test_install.PlainPipInstallTest', 'tests.test_release_audit_installed'] — Verify installer stdout expectations after the pip output change
- search_files: install\.sh|README|engine-contract @ tests — Check which other tests touch the installer or documentation files
- run: ['python3', '-m', 'unittest', 'tests.test_check_cleanup', 'tests.test_release_audit_session'] — Run the other tests that drive the real installer
- run: ['python3', '-m', 'unittest', 'tests.test_install'] — Final verification of the client installer test module
- read_file: tests/test_install_environment.py — Review the new test file for leftovers
- read_file: README.md — Review the updated installation guide opening
- run: ['python3', '-m', 'unittest', 'tests.test_install_engine', 'tests.test_install_worker', 'tests.test_install_acquisition'] — Final verification of combined-installation and acquisition modules
- run: ['python3', '-m', 'unittest', 'tests.test_install_fresh_shell_answer', 'tests.test_install_timeout_verdict', 'tests.test_install_bounded_stop'] — Final verification of the bounded fresh-shell installer modules
