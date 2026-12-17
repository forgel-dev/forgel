# Release plan 20261215193040356661_give-every-model-using-agent-native-tool-calling

- Project: `forgel-1d2bf685`
- Request: Native tool calling for the controlling agent and the chat agent on a shared tool-calling foundation
- Class: minor
- Status: running
- Created: 2026-12-15T19:36:37+00:00
- Plan: `20261215193224_native-tool-calling-for-the-controlling-`

## Release scope

Release 1 of 3: Native tool calling for the controlling agent and the chat agent on a shared tool-calling foundation — Add the shared layer every role will use: a per-role declaration of the actions it may take, sent to the model through the provider's native tool-calling API, execution of the structured tool calls it returns, and the existing text/JSON path kept as the fallback for clients without tool support. Move the controlling agent (its decision and read-only inspection tools, including context-page requests) and the chat agent onto it so they stop depending on the model guessing JSON in free text and the controller stops cycling on re-asks. No hard limit or counter of repeated attempts that interrupts the development loop. Unit tests for the shared layer and both roles.
Later releases, in recorded order, out of scope for this release:
- Native tool calling for the planning and requirement roles — Declare and execute native tools for the roles that turn the owner's request into work: the product agent, the planner, the requirement/spec writer and the planner gates that filter review findings and judge specification deviations, plus the question-and-answer handling those roles use. Each role announces its own actions through the provider's tool API and executes the structured calls; the JSON text form stays as the fallback. Tests per role.
- Native tool calling for the audit, review and remaining engine roles, with real verification — Move the auditor, the reviewer (task review), the release train, the prerelease, adoption, repository-init and dependency roles, and the watchdog judge, onto native tool declarations and structured call execution, keeping the JSON fallback. Verify in real runs that no role falls back to emitting tool markup or fixed JSON when native tools are available, and add the end-to-end verification that fails on regression.

## Request

Give every model-using agent native tool calling by analogy with the coding agent: each role declares the actions it may take to the model through the provider's native tool-calling capability and executes the structured tool calls it returns, so no agent depends on the model guessing JSON in free text and the controlling agent stops cycling on re-asks; no hard limit or counter of repeated attempts may be introduced that interrupts the development loop.

## Repositories

- `main` — pending, preset python, base 0.8.0, planned 0.9.0

## Tasks

- `20261215193637_add-a-shared-native-tool-calling-foundat` — Add a shared native tool-calling foundation for engine roles (main, done)
- `20261215193637_move-the-chat-agent-onto-native-tool-cal` — Move the chat agent onto native tool calling (main, done)
- `20261215193637_move-the-controlling-agent-onto-native-t` — Move the controlling agent onto native tool calling (main, done)
- `20261217171237_stop-the-daemon-reliably-on-an-operator-` — Stop the daemon reliably on an operator interrupt regardless of inherited signal disposition (main, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
