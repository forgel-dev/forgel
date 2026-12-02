# Release plan 0.2.0

- Repository: `main`
- Project: `forgel-1d2bf685`
- Release train: `20261130193855901074_forgel-code-interactive-agent-environment-with-c`
- Request: Forgel Code: interactive agent environment with Claude Code-level functionality — a terminal client over the Forgel engine that behaves like Claude Code rather than a console wrapper around line-based request/response.
- Class: minor
- Preset: python
- Version files: `pyproject.toml`
- Created: 2026-12-01T12:30:13+00:00

## What is included

- Confirm a file change inside the request (`20261130195813_confirm-a-file-change-inside-the-request`, cancelled)
- Gate the experience end to end in a real terminal (`20261130195813_gate-the-experience-end-to-end-in-a-real`, cancelled)
- Report the agent's work while it answers (`20261130195813_report-the-agent-s-work-while-it-answers`, cancelled)
- Gate the client experience end to end in a real terminal (`20261130212016_gate-the-client-experience-end-to-end-in`, cancelled)
- Stream a live interactive session from the engine (`20261130212016_stream-a-live-interactive-session-from-t`, cancelled)
- Offer proposed file changes as diffs and take the decision inside the session (`20261130222642_offer-proposed-file-changes-as-diffs-and`, cancelled)
- Report the agent's actions and tool calls while the session runs (`20261130222642_report-the-agent-s-actions-and-tool-call`, cancelled)
- Stream one interactive session from the engine (`20261130222642_stream-one-interactive-session-from-the-`, cancelled)
- Emit one conversation turn as an ordered stream of events (`20261130233039_emit-one-conversation-turn-as-an-ordered`, cancelled)
- Interrupt a running turn and hold a message delivered meanwhile (`20261130233039_interrupt-a-running-turn-and-hold-a-mess`, cancelled)
- Stream a session request as live events (`20261201000618_stream-a-session-request-as-live-events`, cancelled)
- Confirm proposed file changes inside a session (`20261201003935_confirm-proposed-file-changes-inside-a-s`, cancelled)
- Report agent actions and their results as session events (`20261201003935_report-agent-actions-and-their-results-a`, cancelled)
- Stream a session reply as live events (`20261201003935_stream-a-session-reply-as-live-events`, cancelled)
- Continue a running request on the owner's decision and stop on request (`20261201103656_continue-a-running-request-on-the-owner-`, cancelled)
- Drive an interactive session in the cross-repository end-to-end gate (`20261201103656_drive-an-interactive-session-in-the-cros`, cancelled)
- Report a session request's work as it happens (`20261201103656_report-a-session-request-s-work-as-it-ha`, cancelled)
- Propose a session request's file changes and apply them only after confirmation (`20261201123012_propose-a-session-request-s-file-changes`, done)
- Stream one interactive session's work from the engine as ordered events (`20261201123012_stream-one-interactive-session-s-work-fr`, done)
- Release audit: The owner must be able to rely on the delivered session to stream answers, accep (`20261201185255_release-audit-the-owner-must-be-able-to-`, done)
- Release audit: The owner cannot rely on the delivered client to show a streaming answer, accept (`20261201204857_release-audit-the-owner-cannot-rely-on-t`, done)
- Release audit: With a slow agent the owner sees no text until the entire answer exists and only (`20261201204857_release-audit-with-a-slow-agent-the-owne`, done)
- Release audit: The owner cannot rely on a fresh session to stream an answer while still typing, (`20261201215618_release-audit-the-owner-cannot-rely-on-a`, done)
- Release audit: The owner cannot rely on the installed client to show a streaming answer, accept (`20261201231736_release-audit-the-owner-cannot-rely-on-t`, done)
- Release audit: The owner has no recorded observation that the installed terminal client streams (`20261202010146_release-audit-the-owner-has-no-recorded-`, done)
- Release audit: The release-train and console behaviour of the engine changed without a task tha (`20261202010146_release-audit-the-release-train-and-cons`, done)

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/0.2.0/release.md`
