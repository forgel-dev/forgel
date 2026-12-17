# Release plan 20261215193040356661_give-every-model-using-agent-native-tool-calling

- Project: `forgel-1d2bf685`
- Request: Give every model-using agent native tool calling by analogy with the coding agent: each role declares the actions it may take to the model through the provider's native tool-calling capability and executes the structured tool calls it returns, so no agent depends on the model guessing JSON in free text and the controlling agent stops cycling on re-asks; no hard limit or counter of repeated attempts may be introduced that interrupts the development loop.
- Class: minor
- Status: released
- Created: 2026-12-17T19:10:09+00:00
- Plan: `20261217190100_give-every-model-using-agent-native-tool`

## Release scope

The whole recorded request.

## Request

Give every model-using agent native tool calling by analogy with the coding agent: each role declares the actions it may take to the model through the provider's native tool-calling capability and executes the structured tool calls it returns, so no agent depends on the model guessing JSON in free text and the controlling agent stops cycling on re-asks; no hard limit or counter of repeated attempts may be introduced that interrupts the development loop.

## Repositories

- `main` — released, preset python, base 0.9.0, releases 0.10.0
- `code` — released, preset python, base 0.11.0, releases 0.12.0

## Tasks

- `20261215193637_add-a-shared-native-tool-calling-foundat` — Add a shared native tool-calling foundation for engine roles (main, done)
- `20261215193637_move-the-chat-agent-onto-native-tool-cal` — Move the chat agent onto native tool calling (main, done)
- `20261215193637_move-the-controlling-agent-onto-native-t` — Move the controlling agent onto native tool calling (main, done)
- `20261217171237_stop-the-daemon-reliably-on-an-operator-` — Stop the daemon reliably on an operator interrupt regardless of inherited signal disposition (main, done)
- `20261217191009_activate-a-selected-roadmap-entry-as-the` — Activate a selected roadmap entry as the active release (main, done)
- `20261217191009_add-the-next-release-selection-stage-whe` — Add the next-release selection stage when no release is active (main, done)
- `20261217191009_compute-the-planned-version-when-active-` — Compute the planned version when active work on the release begins (main, done)
- `20261217191009_verify-selection-roadmap-activation-and-` — Verify selection, roadmap activation and version timing in declared real-run end-to-end scenarios (main, done)
- `20261217215138_keep-live-work-activity-in-the-order-it-` — Keep live work activity in the order it happened (code, done)

## Audit

- Rounds: 4
- Verdict: pass
- Report: `docs/program/releases/20261215193040356661_give-every-model-using-agent-native-tool-calling/audit.md`
