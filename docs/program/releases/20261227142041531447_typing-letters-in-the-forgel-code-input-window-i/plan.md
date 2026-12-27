# Release plan 20261227142041531447_typing-letters-in-the-forgel-code-input-window-i

- Project: `forgel-1d2bf685`
- Request: Typing letters in the Forgel Code input window is laggy again — the delay regressed and returned. Find the root cause and fix it so that a typed character appears in the input window with a delay of no more than 100 milliseconds. The fix must be covered by end-to-end verification in a real terminal that measures the typing latency and fails on regression, so this performance problem cannot come back. Previously delivered real-terminal requirements remain in force.
- Class: minor
- Status: planned
- Created: 2026-12-27T14:32:32+00:00
- Plan: `20261227142142_typing-letters-in-the-forgel-code-input-`

## Release scope

The whole recorded request.

## Request

Typing letters in the Forgel Code input window is laggy again — the delay regressed and returned. Find the root cause and fix it so that a typed character appears in the input window with a delay of no more than 100 milliseconds. The fix must be covered by end-to-end verification in a real terminal that measures the typing latency and fails on regression, so this performance problem cannot come back. Previously delivered real-terminal requirements remain in force.

## Repositories

- `main` — pending, preset python, base 0.22.0
- `code` — pending, preset python, base 0.14.0

## Tasks

- `20261227143232_measure-forgel-code-typing-latency-in-th` — Measure Forgel Code typing latency in the real terminal and fail on regression (main, pending)
- `20261227143232_remove-the-returned-typing-delay-in-the-` — Remove the returned typing delay in the Forgel Code input window (code, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
