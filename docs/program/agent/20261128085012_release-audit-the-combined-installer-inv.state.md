# Session State: Release audit: The combined installer invokes `"$ENGINE_INSTALLER" --source ... --available-ver

- Task: `20261128085012_release-audit-the-combined-installer-inv`
- Session: 6
- Status: in progress

## Goal

Continue the task in the repository. The repository on disk is the source of
truth; re-read files with read_file when needed.

## Requirements

- A default combined installation, run with no options and with nothing pre-installed for the engine, completes successfully and leaves a working client together with an engine at or above the client's declared minimum, without the user locating, installing or naming any engine installer.
- The engine phase obtains the engine from the engine's own installer: it first asks that installer, installing nothing, which version the configured engine source would provide, then asks the same installer to provide exactly that version, using the engine installer's own published configuration rather than options this project invents.
- The engine installer is obtained from the same configured engine source the engine comes from — from a local copy of the engine source when one is configured, and from the configured remote source at the release to be installed otherwise — so no engine installer has to be present beforehand.
- When no engine installer can be obtained from the configured engine source, the run ends unsuccessfully with a message naming the cause and the next user action, and never reports the engine as a missing executable.
- The version of an engine already in place is read from that engine itself; an engine that cannot be run, or a version that cannot be read or ordered, never counts as satisfying the declared minimum.
- The engine left in place after a successful run always satisfies the declared minimum supported engine version: an absent engine is installed when the version the source provides is supported, a present engine at or above the minimum is kept unchanged when the provided version is not strictly newer, and a strictly newer provided version replaces it; a version equal to or older than the one in place is never installed.
- Running the same documented default installation again leaves exactly one client installation and the same engine in place, and requests no engine installation for the version already present.
- A successful run states the engine version left in place and how it was obtained: installed, kept, or replaced together with the version it replaced.
- A failed engine phase makes the whole run unsuccessful, names the declared minimum supported engine version, the engine version found or offered and the next user action — including the route that installs the client alone — and gives no indication that an engine was installed, kept or replaced.
- The route that installs the client alone queries no engine source, requests no engine installation, changes no engine, leaves any engine present exactly as it was, and says so in its output.
- User documentation describes the engine installation route exactly as the engine publishes it and describes how the combined installation delegates to it; no user-facing document names an engine installation route the engine does not provide.

## Acceptance Criteria

- A default combined installation performed with no options and with nothing pre-installed for the engine completes successfully, and the client it leaves carries out an engine-backed operation successfully against the engine it left in place.
- The engine version a run installs equals the version reported for the configured engine source before anything was installed; the reporting step by itself installs nothing, and a run that installs makes exactly one installation request.
- Configuring a local copy of the engine source as the engine source installs both the client and an engine from it, and the installed engine version matches the version reported for that source.
- A run whose configured engine source supplies no engine installer ends unsuccessfully with a message naming the cause and the next user action, and that message does not describe the engine executable as missing.
- With no engine in place and a supported version provided by the configured engine source, that version ends up installed and the client accepts the engine.
- With an engine in place at or above the declared minimum and not older than the provided version, the engine is left unchanged and no engine installation is requested.
- With a provided version strictly newer than the engine in place, that version replaces the present engine; a provided version equal to or older than the one in place never replaces it; and an engine already in place that cannot report an orderable version is replaced by a supported version the source provides.
- A second identical default run requests no engine installation, leaves the same engine version in place, and leaves exactly one client installation.
- Success output names the engine version in place and whether it was installed, kept or replaced, naming the replaced version when one was replaced.
- Each of these ends the run unsuccessfully, reports the declared minimum, the version found or offered and the next user action including the route that installs the client alone, and gives no indication that an engine was installed, kept or replaced: a provided version below the minimum with no suitable engine present; an engine in place below the minimum; a version that cannot be ordered with no supported engine; an unreadable engine source; and a failing engine installation.
- A run that installs the client alone requests no engine query and no engine installation, leaves an engine present beforehand exactly as it was, and states in its output that the engine was left alone.
- Review of the user documentation confirms that the engine installation route is described as the engine publishes it and that no documented engine installation route is one the engine does not provide.

## Constraints

- none

## Assumptions

- none

## Files Changed

- .engine_probe/forgel-0.1.0.zip
- .engine_probe/forgel/forgel/
- install.sh

## Actions

- edit_file: install.sh
- run: ['sh', '-n', 'install.sh']
- run: ['python3', '-m', 'unittest', 'tests.test_install_engine.EngineObtainedTest', '-v']
- recall
- read_file: tests/test_install_engine.py
- read_file: tests/stub_engine_install.py
- search_files: FORGEL_ENGINE @ install.sh
- search_files: ENGINE_INSTALLER|engine_installer @ install.sh
- search_files: FORGEL_STUB_ENGINE|STUB_ENGINE_INSTALL|ENGINE_INSTALLER @ tests/test_install.py
- read_file: tests/test_install.py
- read_file: install.sh
- read_file: tests/test_install.py
- read_file: .engine_probe/forgel/forgel/install.sh
- search_files: MODE=|"\-\-resolve"|--resolve|for argument|case |do$|--install|--uninstall|usage @ .engine_probe/forgel/forgel/install.sh
- search_files: resolve @ .engine_probe/forgel/forgel/install.sh
- search_files: resolve @ . install.sh
- search_files: MODE|argv|sys.argv @ .engine_probe/forgel/forgel/install.sh
- recall
- recall
- read_file: install.sh

## Commands

- `['python3', '-m', 'pip', 'download', 'forgel', '--no-deps', '-d', '.engine_probe', '--disable-pip-version-check']` -> exit 1
- `['python3', '-m', 'pip', 'download', '--no-deps', '-d', '.engine_probe', 'git+https://github.com/forgel-dev/forgel']` -> exit 0
- `['python3', '-m', 'zipfile', '-e', '.engine_probe/forgel-0.1.0.zip', '.engine_probe/forgel']` -> exit 0
- `['python3', '-m', 'unittest', 'discover', '-s', 'tests']` -> exit 1
- `['python3', '-m', 'unittest', 'tests.test_install_engine', '-v']` -> exit 1
- `['python3', '-m', 'unittest', 'tests.test_install_engine.EngineObtainedTest', '-v']` -> exit 1

## Last Test Outcome

failed: python3 -m unittest tests.test_install_engine.EngineObtainedTest -v (exit 1)

## Failing Check

python3 -m unittest tests.test_install_engine.EngineObtainedTest -v

## Recent Observations

- recall: step 314 [read_file]
- recall: step 85 [search_files]
- read_file install.sh: sha256:fd80c8958a9f5f3d

## Next Step

Investigate the failing command `python3 -m unittest tests.test_install_engine.EngineObtainedTest -v` and change the code or the approach; do not repeat it unchanged.
