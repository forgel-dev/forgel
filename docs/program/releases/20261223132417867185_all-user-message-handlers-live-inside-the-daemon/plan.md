# Release plan 20261223132417867185_all-user-message-handlers-live-inside-the-daemon

- Project: `forgel-1d2bf685`
- Request: All user-message handlers live inside the daemon: a user message interrupts any agent's background work only after its current step completes (one model call or one tool call, for every agent, not just the coder) without aborting the task, then control passes to the chat agent until it finishes. The chat agent routes the request: answer a question directly, respec a task whose requirements changed (the current task continues afterwards, a queued task stays queued and the coder returns to the current one), replan the release for a change to the current release, and either record an unrelated request on the roadmap while a release has work in progress or start it immediately when there is no current release — covered by unit tests and a real end-to-end run.
- Class: minor
- Status: planned
- Created: 2026-12-23T13:50:07+00:00
- Plan: `20261223132519_all-user-message-handlers-live-inside-th`

## Release scope

The whole recorded request.

## Request

All user-message handlers live inside the daemon: a user message interrupts any agent's background work only after its current step completes (one model call or one tool call, for every agent, not just the coder) without aborting the task, then control passes to the chat agent until it finishes. The chat agent routes the request: answer a question directly, respec a task whose requirements changed (the current task continues afterwards, a queued task stays queued and the coder returns to the current one), replan the release for a change to the current release, and either record an unrelated request on the roadmap while a release has work in progress or start it immediately when there is no current release — covered by unit tests and a real end-to-end run.

## Repositories

- `main` — pending, preset python, base 0.17.0

## Tasks

- `20261223135007_preempt-any-agent-s-background-work-only` — Preempt any agent's background work only at a step boundary inside the daemon (main, pending)
- `20261223135007_prove-daemon-owned-user-message-handling` — Prove daemon-owned user-message handling and routing in a real end-to-end run (main, pending)
- `20261223135007_record-unrelated-requests-on-the-roadmap` — Record unrelated requests on the roadmap whenever a release is current (main, pending)
- `20261223135007_replan-the-current-release-for-a-request` — Replan the current release for a request that changes it (main, pending)
- `20261223135007_respec-a-task-named-by-a-user-request-wi` — Respec a task named by a user request without disturbing the queue (main, pending)
- `20261223135007_route-a-taken-up-message-through-the-cha` — Route a taken-up message through the chat agent with the live work state (main, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
