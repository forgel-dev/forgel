# Release audit 20261124145530795459_make-forgel-and-forgel-code-install-and-run-as-o

- Round: 1
- Verdict: fail
- At: 2026-11-29T17:45:47+00:00

## Summary

The release delivers the requested pair: the engine has its own installer with a read-only resolution mode, the client's default installation installs or keeps/replaces the engine by the strictly-newer rule, the client declares and enforces one minimum engine version at startup, and the documentation presents the combined install. QA and test evidence is present (code suites green, main QA green, documentation judged by review). The audit returns three findings: the main repository diff carries substantial engine product-code changes that no task owns or reviews (documented only), the new engine-source fetch uses a predictable temporary location a local user can redirect, and the documented 'leave the shell profile untouched' option still changes the profile through the engine installer. Under the release policy the process finding does not stop publication; the other findings are minor and non-blocking, and the findings are sent to the channels that fix them.

## Findings

- [major] [process_defect] main: The release ships substantial engine product-code changes (daemon, coding agent, controller, release train, runtime model, model client and their tests) that no task's files_changed lists and no implementation task reviewed; only documentation tasks admit and describe them. — Have one task in the engine repository own and review these behaviour changes, with its own specification and acceptance, rather than only describing them in the changelog and a behaviour document.
- [minor] [code_defect] code: The combined installer downloads and unpacks the engine source into a predictable temporary path created with a best-effort rm -rf and mkdir -p, so another local user can pre-create that path as a symlink and choose where the installer writes and extracts. — Obtain and unpack the source in a private, unpredictable location that another user cannot pre-create or redirect.
- [minor] [requirement_gap] code: The option documented as leaving the user's shell profile untouched still changes it, because the same default run hands the engine to the engine's own installer, which always adds its start-up block and receives no opt-out. — State what the option actually guarantees when the engine is installed in the same run, or make the run leave the startup configuration alone in that case.
