# Release plan 20261214184720470682_deliver-live-uninterrupted-visibility-of-release

- Project: `forgel-1d2bf685`
- Request: Deliver live, uninterrupted visibility of release work in Forgel Code — the real actions of the models and the runtime at every stage, together with task status changes and release stage transitions, from request submission to release completion — and fix the remaining client defects: stray input-frame artifacts on window resize, unbounded history on start, a task list that dumps full requirements documents instead of a structured colour-coded view with detail shown only for a selected task, and the lack of a live indicator that a request is being processed.
- Class: minor
- Status: running
- Created: 2026-12-14T19:08:36+00:00
- Plan: `20261214184801_deliver-live-uninterrupted-visibility-of`

## Request

Deliver live, uninterrupted visibility of release work in Forgel Code — the real actions of the models and the runtime at every stage, together with task status changes and release stage transitions, from request submission to release completion — and fix the remaining client defects: stray input-frame artifacts on window resize, unbounded history on start, a task list that dumps full requirements documents instead of a structured colour-coded view with detail shown only for a selected task, and the lack of a live indicator that a request is being processed.

## Repositories

- `code` — pending, preset python, base 0.9.0, planned 0.10.0
- `main` — pending, preset python, base 0.7.0, planned 0.8.0

## Tasks

- `20261214190835_bound-the-history-shown-on-client-startu` — Bound the history shown on client startup (code, done)
- `20261214190835_present-the-release-task-list-as-a-struc` — Present the release task list as a structured colour-coded view with a structured detail view (code, done)
- `20261214190835_redraw-the-input-frame-cleanly-on-termin` — Redraw the input frame cleanly on terminal resize (code, done)
- `20261214190835_render-the-live-activity-stream-continuo` — Render the live activity stream continuously in the client (code, pending)
- `20261214190835_show-a-persistent-live-indicator-of-the-` — Show a persistent live indicator of the current action while a request is in flight (code, done)
- `20261214190835_stream-real-model-and-runtime-activity-p` — Stream real model and runtime activity plus state transitions to the client (main, done)
- `20261214190835_verify-live-progress-in-flight-indicator` — Verify live progress, in-flight indicator, resize, bounded startup and task list in a real terminal (main, pending)

## Audit

- Rounds: 1
- Verdict: fail
- Report: `docs/program/releases/20261214184720470682_deliver-live-uninterrupted-visibility-of-release/audit.md`
