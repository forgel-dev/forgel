# Release plan 0.18.0

- Repository: `main`
- Project: `forgel-1d2bf685`
- Release train: `20261223132417867185_all-user-message-handlers-live-inside-the-daemon`
- Request: User messages handled inside the daemon: step-level preemption and chat-agent routing
- Class: minor
- Preset: python
- Version files: none
- Created: 2026-12-23T13:50:07+00:00

## What is included

- Preempt any agent's background work only at a step boundary inside the daemon (`20261223135007_preempt-any-agent-s-background-work-only`, done)
- Prove daemon-owned user-message handling and routing in a real end-to-end run (`20261223135007_prove-daemon-owned-user-message-handling`, done)
- Record unrelated requests on the roadmap whenever a release is current (`20261223135007_record-unrelated-requests-on-the-roadmap`, done)
- Replan the current release for a request that changes it (`20261223135007_replan-the-current-release-for-a-request`, done)
- Respec a task named by a user request without disturbing the queue (`20261223135007_respec-a-task-named-by-a-user-request-wi`, done)
- Route a taken-up message through the chat agent with the live work state (`20261223135007_route-a-taken-up-message-through-the-cha`, done)
- Deliver full command output, tail included, to every role that reads it (`20261223163325_deliver-full-command-output-tail-include`, done)
- Describe complete command output in the project documentation (`20261223163325_describe-complete-command-output-in-the-`, done)
- Prove in a declared real end-to-end scenario that long command output reaches the reading roles (`20261223163325_prove-in-a-declared-real-end-to-end-scen`, done)
- Stop cutting command output by character limit and keep full output of a failed command (`20261223163325_stop-cutting-command-output-by-character`, done)
- Restore the engine unit suite to green after this release (`20261223164610_restore-the-engine-unit-suite-to-green-a`, done)
- Deliver file-content observations whole and page-reachable with no character cut (`20261223232621_deliver-file-content-observations-whole-`, done)
- Prove long command output, tail included, reaches the release auditor and the reviewer (`20261223232621_prove-long-command-output-tail-included-`, done)
- A forwarded client operation never hangs and the daemon-contract end-to-end gate passes in any order (`20261224142159_a-forwarded-client-operation-never-hangs`, done)
- Deliver every inspection observation completely or page by page to the read-only roles (`20261224142159_deliver-every-inspection-observation-com`, done)
- Make the declared real-terminal client e2e complete and pass for every declared scenario (`20261224163420_make-the-declared-real-terminal-client-e`, done)

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/0.18.0/release.md`
