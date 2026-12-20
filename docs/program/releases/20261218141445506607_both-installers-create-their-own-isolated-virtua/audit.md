# Release audit 20261218141445506607_both-installers-create-their-own-isolated-virtua

- Round: 6
- Verdict: pass
- At: 2026-12-20T01:24:06+00:00

## Release scope

The whole recorded request.

## Summary

The audited release — both installers creating and owning their own isolated dependency environment — is delivered and verified for the bounded scope recorded in the release record: the engine installer builds an installation-owned dependency environment from the engine's own runtime declaration (including the repository-hosting and token/cost extras), stages and switches it, rolls back on failure, removes it on uninstall and restarts a running daemon on the newly installed copy, with the installation guide and README rewritten to state the behaviour; the client installer does the same in the client repository and joins the engine's environment in a combined installation. The previously reported defect — the client repository's unit suite exiting 1 on tests/test_harness_isolation.py — is fixed by task 8 (the question-state wait now re-reads an empty or not-yet-written state file), and this audit's runs are all green: `python3 -m unittest discover -s tests` exit 0 (1936 tests, engine) and exit 0 (1159 tests, cwd sites/code), plus run_self_hosting_e2e, run_client_e2e, run_session_e2e, run_control_e2e, run_release_session_e2e (including daemon_command_surface and the owner_message_* scenarios) and run_client_terminal_e2e, all exit 0. Both recorded owner questions are answered and no ambiguity of this release was resolved by assumption; the owner decision D-105 backing the change is present in the owner's real conversation. No blocking finding remains; only one advisory note about a now-redundant assertion in the client verification helper.

## Findings

- [minor] [code_defect] code: The two whole-session checks in tests/test_release_audit_session.py now assert a value that the preceding wait guarantees, so the assertion itself can no longer fail. — The wait alone already states the expectation; keeping the redundant comparison is harmless and needs no change.
