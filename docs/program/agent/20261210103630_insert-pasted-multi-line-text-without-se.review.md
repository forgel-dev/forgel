# Task Review: Insert pasted multi-line text without sending it

- Task: `20261210103630_insert-pasted-multi-line-text-without-se`
- Project: `forgel-1d2bf685`
- Verdict: **FAIL**
- Finished: 2026-12-10T12:46:57+00:00

## Summary

The change adds bracketed-paste enabling (DECSET 2004), whole-block decoding, CR/CRLF normalisation and a heuristic that turns line-break keys into content when a single read carries more than one of them, plus a new test module and a CHANGELOG entry. Bracketed-paste terminals are handled correctly: a marked block becomes one paste key inserted at the caret, and nothing is sent. The requirement, however, is explicit that the no-send rule must also hold in terminals that give no separate paste signal: FR-2 says a paste transmits nothing whatever number of line breaks it contains, FR-8 repeats it for terminals passing pasted breaks as ordinary keystrokes, and AC-4 requires such a paste to fill the input without sending. The implemented heuristic only fires when two or more line-break keys arrive in one read, so the ordinary two-line paste (exactly one pasted line break) is still sent as a message on those terminals, and a large paste split across reads is sent line by line. The CHANGELOG claim that a paste 'transmits nothing ... whatever number of line breaks it carries and however the terminal hands it over' therefore does not match the delivered behaviour. The automated evidence is also a keyboard stub that feeds characters directly rather than a real terminal session for the clipboard path, which is weaker than the acceptance wording; the primary block is the functional gap.

## Requirements

- FR-1: a paste enters the input window at the current position as ordinary content, with every line present: pass — The decoder already produced one paste key carrying the whole block; pasted_text() normalises CR/CRLF to LF and dispatch inserts it at the caret.
- FR-2: a paste never sends, asks or answers, whatever number of line breaks it contains: fail — is_pasted_block() only converts line breaks into content when one read carries more than one of them (sum(...) > 1). A two-line paste arrives as a single Enter key, which dispatch still treats as the owner's send, so the pasted text is transmitted without the owner sending it.
- FR-3: a paste is complete, including a single very long line and a large block of many long lines: fail — For a terminal that does not mark pastes, a large block spans several reads; each read containing one line break is treated as typing, so parts of the block are sent as separate messages rather than all arriving in the input window. Bracketed-paste terminals are fine because the pending buffer holds the block until the end marker.
- FR-4: pasted content is ordinary input afterwards and can be read, corrected and extended: pass — After insertion the content is a normal Composer value; no lock-out or read-only state is introduced.
- FR-5: the owner's send delivers the input content as one message and empties the window: pass — Enter handling in dispatch is unchanged; pasted text becomes the composed message and is sent once.
- FR-6: a send with an empty input window sends nothing and produces no answer: pass — No change to the empty-input path; a single Enter on an empty composer remains a no-op.
- FR-7: previously working input behaviour (typing, moving between and inside lines) is preserved: pass — Arrows, editing and line movement code paths are untouched; the only new behaviour is the line-break reclassification. Note that two Enter keys arriving inside one read now insert two line breaks instead of sending, a narrow behaviour change for repeated fast Enter.
- FR-8: the no-send rule holds in terminals that pass pasted line breaks as ordinary keystrokes: fail — The heuristic requires at least two line-break keys in one read, so the single-break paste that a two-line clipboard produces is still read as a send. The code comment ('a person cannot press two of them between two reads') documents the very case that is left uncovered.
- FR-9: pasted content goes out as exactly one message with its line breaks kept inside it: fail — Holds for bracketed-paste delivery; for a non-marking terminal the first line break sends the first line alone, so a block leaves as several messages.
- FR-10: screen regions, framed input, working-state section, live progress, selection/copy and typing responsiveness stay as delivered: pass — PASTE_ON/PASTE_OFF are the only new escape sequences written; they do not repaint, clear or reflow existing output, and leave() gives the mode back.
- AC-1: in a real terminal, a several-line paste leaves every line visible and sends nothing: pass — With bracketed paste enabled the whole block arrives as one paste key and is inserted; verified through the new session tests (keyboard fed by the test, screen rendered by the Display double).
- AC-4: a paste whose line breaks arrive as ordinary keystrokes fills the input without sending: fail — Only a burst with two or more line breaks is treated as a paste; a pasted two-line block carries exactly one and is sent.
- AC-6: the owner's send after a multi-line paste delivers exactly the pasted text as one message and empties the window: pass — Follows from FR-5 and FR-1 for bracketed delivery; the test suite asserts the engine's recorded input text.
- AC-7: a send with an empty input window sends nothing: pass — Unchanged path, covered by the session tests.
- AC-8: hand typing followed by send, line movement and in-line editing behave exactly as before: pass — No edit-path changes; only a rapid double Enter within one read changes meaning, noted under FR-7.
- AC-9: delivered screen, frame, working-state, progress, selection/copy and responsiveness unchanged in a real terminal: pass — No rendering code is touched, and the two new escape sequences are invisible state toggles.
- AC-10: in a real terminal the client again sends nothing on a pasted line break: fail — The accidental send is still reachable for a paste whose block carries a single line break on a terminal without paste marking, i.e. the regression the criterion is meant to make visible.
- Delivery of the only changelog/behaviour claim: 'transmits nothing ... whatever number of line breaks it carries and however the terminal hands it over': fail — The CHANGELOG entry overstates the delivered behaviour; the two-line, non-marking case does send.
- No unrelated, temporary, debug or generated files; no weakened or deleted tests: pass — The attributed set is CHANGELOG.md, interactive.py, keys.py, terminal.py and a new tests/test_paste.py; no test removal is recorded and no stray file is present.

## Blocking

- is_pasted_block() only reclassifies line breaks as content when a single read carries more than one, so a two-line paste (one line break) on a terminal without bracketed paste is still transmitted as a message, violating FR-2, FR-8, FR-9, AC-4 and AC-10 and contradicting the CHANGELOG claim.
- A large pasted block split across several reads on such a terminal is sent line by line instead of arriving complete in the input window (FR-3, AC-3).

## Test Removals

- none


