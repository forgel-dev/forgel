# Release plan 0.10.0

- Repository: `main`
- Project: `forgel-1d2bf685`
- Release train: `20261215193040356661_give-every-model-using-agent-native-tool-calling`
- Request: Give every model-using agent native tool calling by analogy with the coding agent: each role declares the actions it may take to the model through the provider's native tool-calling capability and executes the structured tool calls it returns, so no agent depends on the model guessing JSON in free text and the controlling agent stops cycling on re-asks; no hard limit or counter of repeated attempts may be introduced that interrupts the development loop.
- Class: minor
- Preset: python
- Version files: none
- Created: 2026-12-17T19:10:09+00:00

## What is included

- Add a shared native tool-calling foundation for engine roles (`20261215193637_add-a-shared-native-tool-calling-foundat`, done)
- Move the chat agent onto native tool calling (`20261215193637_move-the-chat-agent-onto-native-tool-cal`, done)
- Move the controlling agent onto native tool calling (`20261215193637_move-the-controlling-agent-onto-native-t`, done)
- Stop the daemon reliably on an operator interrupt regardless of inherited signal disposition (`20261217171237_stop-the-daemon-reliably-on-an-operator-`, done)
- Activate a selected roadmap entry as the active release (`20261217191009_activate-a-selected-roadmap-entry-as-the`, done)
- Add the next-release selection stage when no release is active (`20261217191009_add-the-next-release-selection-stage-whe`, done)
- Compute the planned version when active work on the release begins (`20261217191009_compute-the-planned-version-when-active-`, done)
- Verify selection, roadmap activation and version timing in declared real-run end-to-end scenarios (`20261217191009_verify-selection-roadmap-activation-and-`, done)

## Artifacts

- Changelog: `CHANGELOG.md`
- Release record: `releases/0.10.0/release.md`
