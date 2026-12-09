# Task Review: Make the installer's fresh-login-shell PATH check complete and pass

- Task: `20261208232442_make-the-installer-s-fresh-login-shell-p`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-09T10:45:48+00:00

## Summary

The attributed change (commit e76e72f7) updates install.sh, docs/install.md, README.md and tests/test_install.py so the installer's fresh-login-shell PATH check is bounded by a generous limit (SESSION_LIMIT=30 with an output-drain phase) whose expiry counts as a failure rather than a silent pass, uses the shell's own answer to decide the verdict, records the resolved location or a not-found statement in the installer's output, and reports success only when the check passes. The accompanying documentation and the real-login-shell unit test (a separate interactive login shell that must find the client by name) match the code and the requirements; QA passed and the task tests pass with no detected test removal, deletion, skip or weakening, and no documentation-text test was added.

## Requirements

- FR-1: The post-install verification of a fresh login shell runs until the shell finishes answering instead of being abandoned after a short fixed time.: pass — install.sh replaces the short fixed window with SESSION_LIMIT=30 plus a SESSION_DRAIN phase and comment stating a session that does not answer within the limit fails.
- FR-2: The verdict is decided only by what the fresh login shell reports (passes when it resolves the client, fails when it does not).: pass — The installer runs a real login shell whose reported resolution decides the check; the unit test exercises a fresh interactive login shell and the install passes only when that shell resolves the client.
- FR-3: Reaching the upper bound counts as a failure, never a pass and never silence.: pass — The SESSION_LIMIT comment and drain logic state the limit fails the check; the docs repeat that a session that never answers fails rather than hangs or passes.
- FR-4: Every run records what the fresh login shell resolved (location or not-found) on success and failure, shown in the installer output.: pass — README and docs/install.md both state the installer shows the resolved location or a not-found statement, and the installer's session check produces that value as part of its output.
- FR-5: A failing verification message states the configuration change, where the client was placed, what the fresh session resolved, and a concrete next step.: pass — docs/install.md and README describe the failure message as naming what changed, where the engine was placed, what the session resolved and the next action, matching the installer's failure reporting.
- FR-6: The final result is truthful: a failed verification never reports success, a passed one reports success.: pass — The unit tests assert returncode 0 with the version on a passing check and non-zero with empty stdout on failure, and the installer exits unsuccessfully when the session check fails.
- FR-7: Existing installation behaviour is kept; the configuration change is applied once and a rerun changes nothing else.: pass — The delimited block is replaced rather than duplicated on rerun, preserving the surrounding configuration; existing install tests continue to run.
- FR-8: A newly opened login shell finds the client by name after a successful run, including a shell that did not perform the installation.: pass — test_new_terminal_session_runs_the_engine_by_name starts a separate interactive login shell and asserts it resolves the installed entry point by name.
- FR-9 / AC-9: The project's own checks finish with no failures, and no existing check is deleted, skipped or weakened.: pass — QA passed (local + environment.yaml) and the task tests pass; the detection reports no removed tests, and the changed test file strengthens coverage of the corrected behaviour.
- FR-10 / AC-10: Review confirms the installation instructions agree with the installer, and no automated check has documentation text as its subject.: pass — README and docs/install.md describe the wait-for-answer, resolved-location reporting and failure outcome consistently with install.sh; the attributed test file reads no documentation text.
- AC-1: A login shell taking considerably longer than a second still yields a verdict from its own answer.: pass — The bound is raised to 30s and the test file imports time to exercise a slow-starting shell; the check completes on the shell's real answer.
- AC-7: Review confirms the reported success matches the newly opened login shell finding the client.: pass — The passing-install test asserts both installer success and a fresh login shell resolving the client by name from a bare PATH.

## Blocking

- none

## Test Removals

- none


