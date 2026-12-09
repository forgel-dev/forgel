# Task Review: Release audit: the unit suite command 'python3 -m unittest discover -s tests' exited 1: l-code\

- Task: `20261209140432_release-audit-the-unit-suite-command-pyt`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-09T14:54:35+00:00

## Summary

The attributed change reworks the installer's reachability check so the judging session is the kind of session the user's terminal actually starts (shell chosen from SHELL, then the invoking process tree, then the account login shell), and the start-up file is chosen together with that session kind. The installer now records the start-up file it wrote inside the block it adds, the probe reports that marker back, and the check fails with 'cannot tell' evidence when the session never read the block, so no verdict is produced by a session that ignores the installation. Reachable installs still pass and report the installed version on stdout (helper output is captured, not emitted), and unreachable installs fail, report no version, and name the setting changed, the block added and what the new session resolved. The real-terminal client verification files are untouched, and the QA gate plus the task test command pass with no test removals. The visible test changes align the isolation helper and the free-text spec import with the suite being green; nothing weakened is observable and no unrelated files are committed.

## Requirements

- When a check judges whether a freshly installed command can be reached by its name from a newly started terminal session, the session it uses starts the way the user's own new session starts and reads the same start-up settings such a session reads (AC-1).: pass — session_shell/session_layout pick shell, session kind and start-up file together; the session is started with the matching -i/-l flags and the profile that the kind reads.
- A session that does not read the start-up settings the installation wrote never decides a reachability verdict, for or against an installation (AC-2).: pass — The block writes forgel_installer_startup=<profile>; the probe reports it and session() fails with a 'cannot judge ... resolves nothing' message when it is missing, so no false pass or false fail is produced.
- When the installation makes the installed command reachable by its name in a newly started session, the check passes and the installed version is reported (AC-3).: pass — The reachable path is unchanged; the descriptor is captured into a variable so only the version line reaches stdout.
- When the installation leaves the installed command unreachable by its name in a newly started session, the installation ends unsuccessfully, reports no version, and names the start-up setting it changed, the block it added there and what the new session resolved (AC-4).: pass — session_context embeds the exact block and the start-up file path, and the failure message includes what the session resolved; rollback then exit 1 leaves no version reported.
- The project's own automated checks complete with no failures and no errors (AC-5).: pass — The environment gate and the task test command both pass.
- No check that existed before this change is removed, skipped, weakened or made unconditional (AC-6).: pass — No test removals were detected; the test changes adapt the private session helper to the new probe and keep the assertions.
- The real-terminal verification of the installed client keeps covering every behaviour it covers today, with none removed, weakened or replaced by a stand-in session (AC-7).: pass — No real-terminal client verification file or its named-behaviour declarations are touched by the attributed change.

## Blocking

- none

## Test Removals

- none


