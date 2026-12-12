# Release audit 20261210101346434206_make-the-forgel-code-terminal-client-redraw-clea

- Round: 1
- Verdict: fail
- At: 2026-12-12T09:28:53+00:00

## Summary

The five requested client behaviours are largely delivered and the question surface passes in the real terminal, but the release cannot pass. The release's own mandatory real-terminal end-to-end command exited 1: with no project set the session does not show every project's state and messages unfiltered, so FR-10/AC-8 and D-047/D-052 are not verified. The engine repository's unit suite also exited nonzero in two audit runs. Beyond the request, the change set carries an owner-less engine change (acceptance stage removed, `task accept`/`task reject` removed, pause/handover rule changed, watchdog added) that no reviewed task owns, recorded as D-120 without any owner message, and which additionally breaks the Forgel Code client's accept and send-back requests. The supplied coverage matrix is stale: it attributes the real-terminal verification to the question-rendering task and claims a passing gate that the audit run shows red.

## Findings

- [critical] [code_defect] code: The client's unfiltered no-project mode does not work in the real terminal, and the release's mandatory real-terminal verification fails on it. — Show every project's state and every project's messages unfiltered, in arrival order, while stating that no project is set, and keep one project's update from replacing another's.
- [major] [code_defect] main: The engine repository's unit suite exited nonzero in two of the audit's runs. — Find the failing behaviour and correct it, or the failing test's premise when the test is wrong.
- [critical] [code_defect] main: The engine no longer accepts the task accept and task reject actions while the Forgel Code client still sends them, so the owner's accept and send-it-back requests fail. — Keep the client and the engine agreeing on the task decisions the owner can give.
- [major] [process_defect] main: The change set removes the engine's task acceptance stage and its task accept/reject actions, changes the pause/handover rule and adds a watchdog, and none of it is attributed to a reviewed release task. — Keep the release change set limited to the owner's request; anything else must come from an explicit owner decision and a reviewed task.
- [major] [product] main: D-120 ('Review is the last stage'), recorded in PLAN.md during this release, is a binding process/product decision that appears nowhere in the owner's statement or conversation. — A decision that changes the pipeline must come from an explicit owner message or be asked.
