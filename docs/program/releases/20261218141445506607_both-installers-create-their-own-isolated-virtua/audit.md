# Release audit 20261218141445506607_both-installers-create-their-own-isolated-virtua

- Round: 1
- Verdict: fail
- At: 2026-12-18T19:15:49+00:00

## Release scope

The whole recorded request.

## Summary

The audited change set delivers a coherent slice of the release record it was built against (daemon worker status/stop, command forwarding through the daemon loop with direct lifecycle operations, documentation and an end-to-end scenario), but the release cannot pass. The runtime's own unit suite finished with exit 1 (two errors in test_github_flow), which is a release defect. In addition, the release record's recorded request — both installers creating their own isolated virtual environment, installing all runtime dependencies there (including the GitHub integration and token counting), switching engine, client and daemon executables to it, install/update as one self-contained action, and restarting a running daemon on the newly installed copy — is not delivered anywhere in the change set; the plan's coverage matrix marks it 'deferred as a later release on the roadmap' while the release record holds no bounded scope and no roadmap of later releases, so by the audit rules the whole recorded request is the audited scope. Likewise, the user-message handling the release's own goals and acceptance criteria require (a message interrupting any agent's work at a step boundary, the chat agent answering/respeccing/replanning/recording on the roadmap or starting sizing) has no delivering task and does not appear in the coverage matrix at all. The recorded owner answer q-8399274988fb (forwarded commands start a daemon, lifecycle stays direct) is honoured by the delivered work.

## Findings

- [major] [code_defect] main: The runtime's unit suite for this audit finished with exit 1: two tests in test_github_flow error with an unhandled GitHub API 404 when no API credentials are configured. — A GitHub operation attempted without API credentials should be reported as an explained credential failure rather than by propagating the provider's error.
- [critical] [requirement_gap] main: The recorded release request — both installers creating their own isolated dependency environment and switching every installed executable to it — is not delivered by any task; the plan deferred it without a recorded bounded scope or roadmap. — Deliver the installer behaviour the release records: an isolated environment per installation, every runtime dependency inside it, all engine/client/daemon executables and launchers switched to it, one self-contained install/update action, and a running daemon restarted on the newly installed copy.
- [major] [requirement_gap] main: The release's goal and acceptance criteria for handling user messages inside the daemon loop — step-boundary interruption, chat-agent handling and routing — are delivered by no task and are absent from the release's coverage matrix. — Deliver message handling inside the daemon's own loop: a message pauses any agent at the next single step, the chat agent decides what it is and answers, respecs a task, replans the current release, records a roadmap entry or starts sizing and planning, after which the interrupted work resumes.
