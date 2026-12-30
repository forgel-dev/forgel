# Release plan 20261227170300647839_make-forgel-code-and-the-engine-report-work-trut

- Project: `forgel-1d2bf685`
- Request: Make Forgel Code and the engine report work truthfully and pick up owner messages between steps: a sent message never disappears, a queued message is taken between individual steps of every agent at every stage, the screen shows a live two-line project/release/task block with real stages beneath the input plus concrete actions, code diffs and release history in the main area, and the chat agent answers any question about the current state accurately and in plain language.
- Class: minor
- Status: released
- Created: 2026-12-27T17:42:41+00:00
- Plan: `20261227170451_make-forgel-code-and-the-engine-report-w`

## Release scope

The whole recorded request.

## Request

Make Forgel Code and the engine report work truthfully and pick up owner messages between steps: a sent message never disappears, a queued message is taken between individual steps of every agent at every stage, the screen shows a live two-line project/release/task block with real stages beneath the input plus concrete actions, code diffs and release history in the main area, and the chat agent answers any question about the current state accurately and in plain language.

## Repositories

- `main` — released, preset python, base 0.23.0, releases 0.24.0
- `code` — released, preset python, base 0.15.0, releases 0.16.0
- `sdk` — released, preset python, base 0.1.0, releases 0.2.0

## Tasks

- `20261227174240_answer-any-question-about-the-current-wo` — Answer any question about the current work state accurately and in plain language (main, done)
- `20261227174240_keep-a-sent-message-visible-until-the-wo` — Keep a sent message visible until the work output for it appears (code, done)
- `20261227174240_prove-live-work-visibility-step-level-pi` — Prove live work visibility, step-level pickup and status answers in a real-terminal end-to-end run (main, done)
- `20261227174240_report-the-concrete-task-stage-release-s` — Report the concrete task stage, release stage with counts, work actions and release history on the live work stream (main, done)
- `20261227174240_show-a-two-line-live-project-release-and` — Show a two-line live project, release and task block below the input window (code, done)
- `20261227174240_show-concrete-work-actions-one-page-diff` — Show concrete work actions, one-page diffs with a truncation marker and release history in the main area (code, done)
- `20261227174240_take-a-queued-owner-message-at-every-sin` — Take a queued owner message at every single step of every agent at every stage (main, done)
- `20261229193413_complete-a-remote-daemon-session-in-forg` — Complete a remote daemon session in Forgel Code and keep the client repository's checks green (code, done)
- `20261229193413_reach-a-local-daemon-addressed-by-a-loca` — Reach a local daemon addressed by a local name without leaving the machine (sdk, done)
- `20261230040927_keep-an-arriving-answer-arriving-while-t` — Keep an arriving answer arriving while the owner types in Forgel Code (code, done)
- `20261230054521_install-forgel-code-from-its-source-snap` — Install Forgel Code from its source snapshot without relying on an external text-search utility (code, done)

## Audit

- Rounds: 5
- Verdict: pass
- Report: `docs/program/releases/20261227170300647839_make-forgel-code-and-the-engine-report-work-trut/audit.md`
