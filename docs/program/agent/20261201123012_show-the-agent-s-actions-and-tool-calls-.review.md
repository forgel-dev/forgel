# Task Review: Show the agent's actions and tool calls with their results in the session

- Task: `20261201123012_show-the-agent-s-actions-and-tool-calls-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-01T16:24:37+00:00

## Summary

The attributed change delivers the live action display the specification asks for: the request stream is decoded into per-action events (started / final / failed / single-report) in arrival order, each entry is rendered as its own distinct kind of line carrying action, target and outcome, a started entry settles in place under its identifier with no duplicate, unresolved entries are marked as not completed when the request ends with a localized explanation, long targets are shortened with the full text reachable through a documented toggle, session labels are localized in all four supported languages while reported action/target/reason text is shown (redacted) unaltered, and incoming entries append to their turn without touching the dialog, answer, work state or input line or moving the owner's scroll position. Documentation (README section, CHANGELOG entry, engine-contract event section) describes the behaviour as text and is review-only, the non-interactive one-shot behaviour is stated as preserved, and the new tests in tests/test_actions.py with tests/stream_engine.py cover the event classification, ordering, in-place settling, unfinished-action notice, localization, shortening/detail toggle and session integration without weakening or deleting any existing test. QA's gate (repository tests plus environment end-to-end) passed, and the diff is a coherent change set with no unrelated, temporary or generated files.

## Requirements

- FR-1 — every action appears as its own entry while the request is still running, before the request completes: pass — stream.classify turns each action object into an ACTION event; InteractiveSession.on_event feeds it to composition.report_action and paints immediately, during the running request rather than at the end.
- FR-2 — entries appear in the order the actions occurred, none reordered, dropped or merged: pass — Events are consumed in print order and appended to the block's item list; the tests assert draw order for a sequence of actions.
- FR-3 — each entry names the action, states what it acted on and its outcome: pass — Entry data carries name, target and outcome (started/done/failed), and the rendered line shows all three.
- FR-4 — a started action settles into its final outcome in the same entry with no duplicate and no stale started entry: pass — Reports are tied by the action identifier and updated in place; the test checks that a single entry and a single rendered line remain after the final report.
- FR-5 — many actions all show; no actions show no entries and no empty entry area: pass — Entries are created only from reported actions, and no action region is drawn when the block has none.
- FR-6 — a failed or refused action shows a failing outcome with a short reason and the session keeps running: pass — Failing states (failed/refused/denied/blocked/timeout) map to ACTION_FAILED with the reported reason; the session's lifecycle is unchanged after such an entry.
- FR-7 — actions without a final outcome are marked not completed and the session explains what happened and what to do next: pass — finish_actions calls abandon_actions on every request end path and emits the localized actions_unfinished notice telling the owner to resend.
- FR-8 — entries remain in the scrollback attached to their turn, in their original position: pass — Actions are stored as items of the answer block of the turn, and earlier turns' entries are never reset when a new request begins.
- FR-9 — dialog, current answer and input line stay intact while entries arrive, and the owner's scroll position is not moved: pass — Composition keeps separate regions with the existing pinned/scroll handling; action arrivals only touch the conversation content, not the input or work regions, and no forced scroll reset is introduced.
- FR-10 — action entries read as a distinct kind of content from the agent's prose and the owner's message: pass — A dedicated ACTION item kind with its own marker and outcome label distinguishes entries from TEXT/NOTICE content.
- FR-11 — a long target is shortened in the compact entry while the full text stays obtainable: pass — shorten() truncates with an ellipsis inside the entry, while the entry keeps the whole target; Ctrl+O toggles action details to show full target and result, documented in the README.
- FR-12 — session labels for action name and outcome are localized while reported target and result text is unaltered: pass — action_outcome_* and action_unknown/action_target labels exist in en/ru/fr/es and are used for the session's own wording; action, target and reason are taken from the report (only secret material masked, consistent with the rest of the client).
- FR-13 — existing behaviour and the non-interactive, parameter-driven use keep working: pass — The change is confined to the interactive action display; the one-shot commands, their output, exit status and --json form are unchanged, and QA's repository and environment checks pass.
- FR-14 — the user documentation describes the action display as text and is accepted by review alone: pass — README gained a reviewed prose section on the action display, Ctrl+O and non-interference; no test or automated check reads documentation.
- Acceptance — live-terminal criteria (AC-1, AC-3, AC-4, AC-5, AC-6, AC-7, AC-8, AC-9) and review of the run (AC-2) are substantiated by the implementation and its tests: pass — The integration tests drive a real stub engine process emitting interleaved actions, text and failures and assert live ordering, in-place settling, unfinished marking, localization and shortening; the remaining live-terminal observation is the reviewer's reading of the rendered model, which the composition supports.
- Scope — no non-goal is implemented (diffs as confirmable changes, markup rendering, editing/paste, durable transcript, confirmation gate, engine-side change, permission modes and similar): pass — The diff adds only action rendering, the detail toggle, localized labels and the corresponding documentation; nothing from the non-goal list is introduced.
- Hygiene — no unrelated, temporary, debug or generated file is committed and no existing test is weakened or removed: pass — The attributed set is exactly the feature's code, tests, stand-in engine and documentation; the removal report is empty and tests/test_actions.py adds coverage rather than relaxing any existing check.

## Blocking

- none

## Test Removals

- none


