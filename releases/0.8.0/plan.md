# Release plan 0.8.0

- Repository: `main`
- Project: `forgel-1d2bf685`
- Release train: `20261214184720470682_deliver-live-uninterrupted-visibility-of-release`
- Request: Deliver live, uninterrupted visibility of release work in Forgel Code — the real actions of the models and the runtime at every stage, together with task status changes and release stage transitions, from request submission to release completion — and fix the remaining client defects: stray input-frame artifacts on window resize, unbounded history on start, a task list that dumps full requirements documents instead of a structured colour-coded view with detail shown only for a selected task, and the lack of a live indicator that a request is being processed.
- Class: minor
- Preset: python
- Version files: none
- Created: 2026-12-14T19:08:36+00:00

## What is included

- Stream real model and runtime activity plus state transitions to the client (`20261214190835_stream-real-model-and-runtime-activity-p`, done)
- Verify live progress, in-flight indicator, resize, bounded startup and task list in a real terminal (`20261214190835_verify-live-progress-in-flight-indicator`, done)

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/0.8.0/release.md`
