# Task Review: Offer slash-command suggestions in the client

- Task: `20261210103630_offer-slash-command-suggestions-in-the-c`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-10T12:35:05+00:00

## Summary

The attributed change implements the slash-command suggestion surface end to end in the client repository: a new forgel_code/slash.py holds the suggestion state and matching, forgel_code/commands.py exposes the fixed set of forwardable engine commands in stable alphabetical order (free-text entry point excluded), forgel_code/interactive.py opens and narrows the list from the composed text, routes Up/Down to the highlight and never to caret/history while it is open, accepts the highlighted entry on Enter through the same engine request path used for a hand-typed command, keeps the text typed after the command name in the input window, dismisses on Escape without sending, sends nothing when no command matches, and leaves the ordinary arrows/Enter behaviour untouched wherever the list is closed. The screen module carries the list beside the framed input window, tests/test_slash.py covers the new surface, and the README and CHANGELOG additions describe the same behaviour in text. The file set is coherent, no unrelated or generated file is included, no test is removed, and the task's declared test command passes, so the requirements are met.

## Requirements

- FR-1/AC-1: a slash at the start of an empty message opens the list of forwardable engine commands without a further keystroke, free-text entry point excluded: pass — interactive.py sync_suggestions()/suggest.follow() open the list from the composed text; commands.FORWARDED is the offered set and contains no free-text entry point.
- FR-2/AC-2: further characters narrow by command-name prefix, order stable, first entry highlighted: pass — FORWARDED is an alphabetical tuple, so the order is fixed between keystrokes; slash.py follows the text and narrows on each change with the first entry highlighted.
- FR-3: no command the client cannot forward appears, and the free-text entry point never appears: pass — commands.forward() rejects any name outside FORWARDED, and the list is drawn only from FORWARDED.
- FR-4/AC-3: the list is shown beside the input window without disturbing the rest of the screen and leaves nothing behind when it closes: pass — screen.py and Composition.set_suggestions() carry the list within the input area's row budget; sync_suggestions() clears it when the message no longer opens with a slash.
- FR-5/AC-4: Up/Down move the highlight while open, never the caret/history/text, and stop at the ends without wrapping: pass — dispatch() intercepts up/down only when suggest.opened(), calls suggest.move() and returns before any editing or history path.
- FR-6/FR-13/AC-5/AC-12: Enter accepts the highlighted entry, the engine runs it as its own command, and the result equals the same command typed by hand: pass — choose_suggestion() builds the same {'kind': 'command', 'name': ...} intent the resolver yields for a hand-typed command and forwards it through the existing engine path; commands.forward() applies the same project scoping as commands.build().
- FR-7/AC-6: text typed after the matched command name survives accepting and stays in the input window: pass — choose_suggestion() replaces the composer with slash.remainder(message, name) instead of clearing it outright.
- FR-8/AC-7: dismissing keeps the text, sends nothing, and the list returns only after a new slash at the start of a message: pass — the Escape branch dismisses the list, re-syncs the surface, paints and returns without calling accept(); slash.Suggestions keeps the dismissed state so follow() does not reopen it on the same slash.
- FR-9/AC-8: with no list open the arrows keep caret movement over drawn rows, reach the start/end and recall history on one-row messages: pass — the interception is guarded by suggest.opened(), so the pre-existing up/down paths are unchanged when the list is closed.
- FR-10/AC-9: with no list open Enter sends the ordinary or multi-line text to the engine: pass — the Enter branch of the suggestion block runs only while the list is open; otherwise the pre-existing submit path is taken unchanged.
- FR-11/AC-10: a slash that is not the first character opens nothing and the message stays ordinary text: pass — follow() only opens on a message that begins with the slash.
- FR-12/AC-11: text after the slash matching no command shows no entries, sends nothing on Enter and stays in the input window: pass — choose_suggestion() returns without sending when nothing is highlighted, leaving the composer untouched; the 'suggest_none' wording is added in every UI language.
- Change-set hygiene: every needed file present, no unrelated/temporary/generated file, no weakened or deleted test: pass — slash.py, its test module and the touched client modules and docs form the change; no test removal was reported; the worktree is clean.
- Documentation accuracy (review-only): README and CHANGELOG describe the delivered behaviour: pass — Both additions match the implementation: slash opens and narrows the list, arrows move the highlight without wrapping, Enter runs the entry, the remainder stays, Escape dismisses without sending, no match sends nothing, and the rest of the screen is unchanged.

## Blocking

- none

## Test Removals

- none


