# Release plan 20261221230435498366_product-agent-planner-requirements-writer-the-pl

- Project: `forgel-1d2bf685`
- Request: Product agent, planner, requirements writer, the planner gates that filter review findings and judge specification deviations, and the question-and-answer handling they use declare their stage-allowed actions through the provider's native tool-calling API and execute structured tool calls instead of text markup or guessed JSON, keeping the JSON/text path as a fallback for services without tools; each role covered by its own tests, with no hard limit or retry counter that interrupts the development loop.
- Class: minor
- Status: planned
- Created: 2026-12-21T23:20:50+00:00
- Plan: `20261221230511_product-agent-planner-requirements-write`

## Release scope

The whole recorded request.

## Request

Product agent, planner, requirements writer, the planner gates that filter review findings and judge specification deviations, and the question-and-answer handling they use declare their stage-allowed actions through the provider's native tool-calling API and execute structured tool calls instead of text markup or guessed JSON, keeping the JSON/text path as a fallback for services without tools; each role covered by its own tests, with no hard limit or retry counter that interrupts the development loop.

## Repositories

- `main` — pending, preset python, base 0.15.0

## Tasks

- `20261221232049_extend-the-shared-native-tool-calling-la` — Extend the shared native tool-calling layer to single-shot decision roles (main, pending)
- `20261221232049_give-the-shared-owner-question-mechanism` — Give the shared owner-question mechanism native tool declarations (main, pending)
- `20261221232049_move-the-audit-and-review-verdict-gate-o` — Move the audit and review verdict gate onto native tool calling (main, pending)
- `20261221232049_move-the-planner-gates-onto-native-tool-` — Move the planner gates onto native tool calling (main, pending)
- `20261221232049_move-the-planner-onto-native-tool-callin` — Move the planner onto native tool calling (main, pending)
- `20261221232049_move-the-product-agent-onto-native-tool-` — Move the product agent onto native tool calling (main, pending)
- `20261221232049_move-the-requirements-writer-onto-native` — Move the requirements writer onto native tool calling (main, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
