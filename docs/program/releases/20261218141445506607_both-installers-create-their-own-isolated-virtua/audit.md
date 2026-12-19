# Release audit 20261218141445506607_both-installers-create-their-own-isolated-virtua

- Round: 3
- Verdict: fail
- At: 2026-12-19T06:00:02+00:00

## Release scope

The whole recorded request.

## Summary

The installer work of this release is delivered and documented: install.sh builds a private dependency environment holding the declared runtime dependencies including the repository-hosting and token/cost extras, points the installed launcher and the installed engine at it, stages and rolls it back safely, removes it on uninstall and restarts a running daemon onto the new copy, all covered by review and by tests/test_install.py and tests/install_channel.py, and the documentation is judged by reading with no automated documentation check. The other work in the change set (daemon status/stop, the forwarded single command surface, owner-message step preemption in the daemon, and the missing-credential explanation) has task reviews, acceptance and evidence; the audit's own unit runs are green (main: 1931 tests, exit 0; code: 1135 tests, exit 0), and the declared end-to-end scenarios of run_release_session_e2e.py, run_session_e2e.py, run_control_e2e.py, run_self_hosting_e2e.py and run_client_e2e.py pass with state reset between scenarios. However the declared end-to-end command run_client_terminal_e2e.py exits 1 in this audit: the driver crashes after 'forgel-code use <project> --json' times out at 180 seconds against the running engine, which means the installed client's own operations no longer complete through the delivered engine. That is a release defect and blocks the release. Both recorded owner questions (q-f651bc460810 and q-8399274988fb) are answered and the decisions cited in the release documents match the owner's real conversation, so no ambiguity or attribution finding is raised.

## Findings

- [major] [code_defect] main: The declared end-to-end command run_client_terminal_e2e.py exits 1 because the installed client's 'use <project> --json' call times out against the running engine, so a client operation no longer completes through the delivered command surface. — Check whether a forwarded invocation that runs while the caller waits on the client's captured output leaves the caller waiting — for example because a daemon started for the forwarded command keeps the caller's streams open, or because the operation waits for input that the client never sends — and make the relayed command return its result to the client as it does when no forwarding is involved.
