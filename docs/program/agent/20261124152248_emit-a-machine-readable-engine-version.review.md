# Task Review: Emit a machine-readable engine version

- Task: `20261124152248_emit-a-machine-readable-engine-version`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-11-29T18:06:07+00:00

## Summary

The attributed change implements the machine-readable version report cleanly: `src/forgel/engine_version.py` reads the declared version from the release declaration (`[project] version`) with installed package metadata as the fallback for a built distribution, validates it as a three-component comparable version, and exposes it through `forgel version [--json] [--home]` via `src/forgel/entry.py` before any client/legacy dispatch, emitting exactly one JSON object on stdout and, on failure, a non-zero exit with the reason in the same envelope field (`error`) the engine's other program-facing reports use plus a stderr line. The previously duplicated, independently editable `__version__ = "0.1.0"` in `src/forgel/__init__.py` was removed and replaced by a lazy accessor that derives the same value, so `forgel.__version__` (used by `forgel.cli`) and the release declaration cannot drift, which is what FR-2 requires. The path does not construct settings, open the ledger or touch the model, and the new test exercises an empty HOME/cwd to confirm nothing is created. The change touches only the four attributed files, weakens or removes no existing test, and leaves the installer, the client and every existing human-readable output alone (the installer's existing `forgel version --json` consumption is consistent with the envelope produced). One non-blocking observation: when a declaration is present but not three-component, `resolved_version()` falls through to installed metadata rather than failing; the release machinery only writes comparable versions, so this defensible fallback (asserted by `test_only_comparable_versions_are_stated`) does not breach a requirement in any state the release produces.

## Requirements

- FR-1: On request the engine states its own version in a directly machine-readable form.: pass — `forgel version --json` (dispatched in `entry.main` before client/legacy parsing) prints exactly one JSON object via `client_cli.write`/`envelope`; `tests/test_engine_version.py` and the pre-existing installer test parse the JSON field rather than text.
- FR-2: The stated version is the one the release declares, with no second editable statement that can disagree.: pass — The hard-coded `__version__ = "0.1.0"` was deleted from `src/forgel/__init__.py` and replaced by `__getattr__` delegating to `engine_version()`, which takes `[project] version` from `pyproject.toml` (the value the release train writes and the wheel metadata is built from); no other editable copy remains.
- FR-3: The version is expressed so two versions compare component by component.: pass — `COMPARABLE = ^\d+\.\d+\.\d+$` gates every source and `engine_version()` fails otherwise; the test asserts three integer components.
- FR-4: Obtainable with no project, configuration, credential, user data or network, from any working directory, leaving no state behind.: pass — `version_command` never builds `Settings`, loads `.env`, opens the ledger or touches the network; `--home` is accepted and unused. `test_reads_with_nothing_set_up_and_leaves_nothing_behind` runs in an empty temp HOME/cwd and asserts the directory stays empty.
- FR-5: Obtaining the version neither starts model work nor reads or changes project, task or account records.: pass — No model client is built on this path and no ledger/database call is made; only module imports occur, and the empty-environment test confirms no records or files are produced.
- FR-6: When the version cannot be stated, the caller gets a failure carrying its reason in the engine's usual place.: pass — `engine_version()` raises `EngineVersionError`; `version_command` reports it through `envelope(False, "version", ..., reason)` with the reason in the `error` field and returns 1, matching `client_cli.fail`'s convention, and also writes the reason to stderr; covered by `test_failure_is_a_failure_with_its_reason`.
- FR-7: Other program-facing reports and human-readable outputs keep their current behaviour.: pass — Only a new early branch is added for the literal argument `version`; `--json` client commands, legacy CLI commands and `forgel cost` are untouched, and `forgel.__version__` still resolves to the same 0.1.0 value for `forgel.cli`.
- FR-8: No other check or test removed, weakened or relaxed; installer and client behaviour unchanged.: pass — No test was deleted or weakened (the attributed commits only add `tests/test_engine_version.py`); `install.sh`, `src/forgel/client.py` and `src/forgel/client_cli.py` are unmodified, and the pre-existing installer test that consumes this report is consistent.
- AC-1: A program obtains the engine's own version directly and it equals the release declaration.: pass — Verified by review of `engine_version.py` plus `test_reports_the_declared_version`, `test_the_entry_point_reports_the_version` and `test_install.py::test_install_reports_the_version_the_engine_reports`, all comparing against `pyproject.toml`'s declared value.
- AC-2: Obtainable on an unconfigured machine from any working directory with nothing left behind.: pass — Reviewed: no settings/ledger/network access in the path, cwd-independent resolution, and the empty-directory assertion in `test_reads_with_nothing_set_up_and_leaves_nothing_behind`.
- AC-3: All remaining checks pass unchanged.: pass — QA reports pass for the local suite and both environment runs, and the attributed diff removes or relaxes no existing check.
- Code quality: no unrelated, temporary, debug or generated files attributed.: pass — The diff contains only `src/forgel/__init__.py`, `src/forgel/engine_version.py`, `src/forgel/entry.py` and `tests/test_engine_version.py`; runtime bookkeeping files remain uncommitted.
- Code quality: no security problem or committed secret; no unrequested feature.: pass — The new module reads a local TOML file and installed metadata only; no credentials, subprocesses or network access. `--home` acceptance and the comparable-only filter follow the engine's existing report conventions rather than adding a new feature.

## Blocking

- none

## Test Removals

- none


