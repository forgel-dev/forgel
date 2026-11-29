# Release plan 0.1.0

- Repository: `main`
- Project: `forgel-1d2bf685`
- Release train: `20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o`
- Request: Make Forgel and Forgel Code install and run as one working pair: give the engine `forgel` its own installer, add a mode of the Forgel Code installer that installs both binaries together (offered by default in the README, idempotent — when the engine is already present it compares versions and installs only a strictly newer one), and introduce a declared minimum supported engine version for Forgel Code, checked at startup, so a missing or too-old engine produces a clear actionable message instead of `engine forgel: executable not found: forgel`.
- Class: minor
- Preset: python
- Version files: none
- Created: 2026-11-24T15:22:48+00:00

## What is included

- Add the engine's one-command installer with pre-install version resolution (`20261124152248_add-the-engine-s-one-command-installer-w`, done)
- Document the engine installer and version contract (`20261124152248_document-the-engine-installer-and-versio`, done)
- Emit a machine-readable engine version (`20261124152248_emit-a-machine-readable-engine-version`, done)
- Release audit: The main repository diff contains changes to `src/forgel/daemon.py` and `tests/t (`20261128085012_release-audit-the-main-repository-diff-c`, cancelled)
- Release audit: The release ships unreviewed changes to the engine's daemon, coding-agent, contr (`20261128234052_release-audit-the-release-ships-unreview`, done)
- Release audit: User-observable behaviour changes are delivered without a reviewed specification (`20261129032428_release-audit-user-observable-behaviour-`, done)
- Release audit: How a task run starts, stops, resumes and is retried, how the engine behaves una (`20261129180758_release-audit-how-a-task-run-starts-stop`, done)

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/0.1.0/release.md`
