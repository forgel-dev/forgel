# Release audit 20261218141445506607_both-installers-create-their-own-isolated-virtua

- Round: 2
- Verdict: fail
- At: 2026-12-18T22:09:10+00:00

## Release scope

The whole recorded request.

## Summary

The audited release is the installer release (self-contained engine and client installers with a dedicated dependency environment). Its scope is delivered and verified: task 6 makes install.sh build and own an isolated environment inside the installed version tree, install every runtime dependency there (including the github and tokens extras), point the installed launcher at that environment, verify the interpreter reports that prefix, roll back launcher and environment on failure, switch the environment atomically on update, remove it on uninstall, and the docs and README state the contract; the audit's e2e run (which drives the delivered client installation against the real installed engine) and the installer unit tests are green and the client repository's unit suite is green. The change set also carries reviewed work belonging to other releases (tasks 0-5: daemon worker status/stop, daemon-owned command forwarding and its documentation, the clear GitHub missing-credential explanation, and owner-message handling inside the daemon); that work is attributed to reviewed tasks, is not reported as missing from this release, and the later roadmap release (daemon API contract and legacy Telegram bot removal) is out of scope. The release fails the audit on one blocking defect: the audit's unit run of the main repository exits nonzero (Ran 1931 tests, FAILED, failures=2, errors=4) because the GitHub credential-absence tests added by task 4 are not hermetic and reach the real hosting API instead of exercising the missing-credential path; a nonzero unit exit is a release defect and leaves the repository gate unverified. Recorded owner questions relevant here are answered (q-8399274988fb settles forwarding and direct lifecycle behaviour) and the installer request matches the owner's real conversation.

## Findings

- [major] [code_defect] main: The audit's unit run of the repository exits nonzero: six GitHub credential tests added by task 4 are not hermetic and reach the real hosting API instead of exercising the missing-credential path. — The credential-absence tests should depend only on the test's own fixture state, never on credentials or configuration present in the machine that runs them.
- [minor] [code_defect] main: The module docstring of src/forgel/release.py still states that without an API token the tag is created and pushed, which contradicts the delivered behaviour and the README. — Bring the module's own description in line with the behaviour it implements.
