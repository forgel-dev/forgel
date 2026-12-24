# Release plan 20261223132417867185_all-user-message-handlers-live-inside-the-daemon

- Project: `forgel-1d2bf685`
- Request: User messages handled inside the daemon: step-level preemption and chat-agent routing
- Class: minor
- Status: running
- Created: 2026-12-23T13:50:07+00:00
- Plan: `20261223162001_user-messages-handled-inside-the-daemon-`

## Release scope

The whole recorded request.

## Request

All user-message handlers live inside the daemon: a user message interrupts any agent's background work only after its current step completes (one model call or one tool call, for every agent, not just the coder) without aborting the task, then control passes to the chat agent until it finishes. The chat agent routes the request: answer a question directly, respec a task whose requirements changed (the current task continues afterwards, a queued task stays queued and the coder returns to the current one), replan the release for a change to the current release, and either record an unrelated request on the roadmap while a release has work in progress or start it immediately when there is no current release — covered by unit tests and a real end-to-end run.

Requirements added to this release during the replan:
Keep every existing requirement and task of the current release unchanged. Add one new requirement: remove hard character-based truncation of command output.

- Long command output must reach every role that reads it (QA, the release auditor, the coding agent, failure-context builders and the reviewer) in full or paginated with access to any part of it, including the tail.
- Today long command output (for example a full unit-test run) is cut at a fixed character limit: only the leading characters remain, the tail holding the failure summary is lost, and the full log is discarded, so the audit and QA cannot see why it failed.
- Required behavior: long output is delivered completely (pagination is acceptable as long as no tail is lost); when a command fails, its full output is preserved as an artifact and is available to the reading roles; no hard character truncation exists in command output or observations.
- Tests must verify that the tail of long output reaches the audit, QA and failure context, and must not lock in truncation.
- Documentation must not describe truncation as normal behaviour.
- Inspect and fix every other place where command output or observations are cut by a limit so that the tail is unreachable even page by page.

## Repositories

- `main` — pending, preset python, base 0.17.0, releases 0.18.0

## Tasks

- `20261223135007_preempt-any-agent-s-background-work-only` — Preempt any agent's background work only at a step boundary inside the daemon (main, done)
- `20261223135007_prove-daemon-owned-user-message-handling` — Prove daemon-owned user-message handling and routing in a real end-to-end run (main, done)
- `20261223135007_record-unrelated-requests-on-the-roadmap` — Record unrelated requests on the roadmap whenever a release is current (main, done)
- `20261223135007_replan-the-current-release-for-a-request` — Replan the current release for a request that changes it (main, done)
- `20261223135007_respec-a-task-named-by-a-user-request-wi` — Respec a task named by a user request without disturbing the queue (main, done)
- `20261223135007_route-a-taken-up-message-through-the-cha` — Route a taken-up message through the chat agent with the live work state (main, done)
- `20261223163325_deliver-full-command-output-tail-include` — Deliver full command output, tail included, to every role that reads it (main, done)
- `20261223163325_describe-complete-command-output-in-the-` — Describe complete command output in the project documentation (main, done)
- `20261223163325_prove-in-a-declared-real-end-to-end-scen` — Prove in a declared real end-to-end scenario that long command output reaches the reading roles (main, done)
- `20261223163325_stop-cutting-command-output-by-character` — Stop cutting command output by character limit and keep full output of a failed command (main, done)
- `20261223164610_restore-the-engine-unit-suite-to-green-a` — Restore the engine unit suite to green after this release (main, done)
- `20261223232621_deliver-file-content-observations-whole-` — Deliver file-content observations whole and page-reachable with no character cut (main, done)
- `20261223232621_prove-long-command-output-tail-included-` — Prove long command output, tail included, reaches the release auditor and the reviewer (main, done)
- `20261224142159_a-forwarded-client-operation-never-hangs` — A forwarded client operation never hangs and the daemon-contract end-to-end gate passes in any order (main, done)
- `20261224142159_deliver-every-inspection-observation-com` — Deliver every inspection observation completely or page by page to the read-only roles (main, pending)
- `20261224163420_make-the-declared-real-terminal-client-e` — Make the declared real-terminal client e2e complete and pass for every declared scenario (main, pending)

## Audit

- Rounds: 3
- Verdict: fail
- Report: `docs/program/releases/20261223132417867185_all-user-message-handlers-live-inside-the-daemon/audit.md`
