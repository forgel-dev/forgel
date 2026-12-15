# Task Review: Bound the history shown on client startup

- Task: `20261214190835_bound-the-history-shown-on-client-startu`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-15T04:06:20+00:00

## Summary

The change bounds only the pre-existing restored conversation history on the first screen of Forgel Code: the session records how many leading blocks come from the transcript, and the screen painter measures the restored history, the journal tail and the bottom regions against the opening terminal size. When the whole history fits, the opening screen is byte-for-byte the previous behaviour; when it does not, the older part is emitted above the identity into the terminal's own scrollback, blank padding keeps the identity low in the window, and only a bounded recent slice is painted below the identity so the work-state section and framed input stay on screen. Live blocks painted later start from the restored count, so post-startup messages and work output are unrestricted, and stored transcripts are never touched. The added unit suite exercises bounded startup, multiple window sizes, colour on/off, identity and regions, live messages after startup, intact stored history, and a real pty terminal run of the client. Scope is tight, QA and the environment e2e gate passed, and no unrelated or generated files are committed.

## Requirements

- FR-1: startup shows only a bounded, readable recent portion of the most recent history; the amount does not grow with stored history and does not occupy the whole window, leaving input and work-state visible: pass — ScreenPainter._begin computes the row room from height, identity, journal tail and bottom region, then keeps only the trailing history lines that fit within room minus a small spare; anything beyond that is emitted above the identity (terminal scrollback), so the visible portion is constant regardless of stored history length and the input/work-state region stays visible.
- FR-2: the bound holds for any terminal height and width, including short and narrow windows; input and work-state regions never move outside the visible screen: pass — Room is derived from the live terminal height, and history lines are measured with display rows (wrapping-aware, ANSI stripped) at the live width. In short windows the recent slice shrinks to zero and padding shrinks, so the regions keep their position; the added tests cover several sizes including short and narrow windows.
- FR-3: bounding is display-only; stored history is not deleted or shortened and older entries remain reachable by scrolling: pass — forgel_code/transcript.py is untouched; the full restored blocks remain in the composition and the older lines are written to the terminal above the identity so the terminal's own scrollback exposes them.
- FR-4: messages and work output arriving after startup are not subject to the startup bound: pass — The journal is advanced to the restored block count (and the dialog state carried over), so later paints emit blocks from that index onward in full; the bound is applied only in the once-per-session _begin call.
- FR-5: startup keeps the ASCII logo, engine version, client version, distinct coloured regions and bordered input, without removing, duplicating, overlapping or misplacing them: pass — The identity is still written exactly once (identity_written guard preserved), the region building and painting code is unchanged, and the padded layout leaves the identity plus recent history above the region; the test checks logo lines, both versions, region codes and the input border.
- FR-6: with no history or history that fits the bound, the startup screen is unchanged with no truncation marker, placeholder or extra blank content: pass — When history is absent or sums to no more than the available room, _begin returns only the identity text and the journal paints the full history exactly as before; no padding or marker is emitted, and when the painter is constructed without a history count the behaviour is identical to the previous implementation.
- AC-1/AC-2/AC-5: real-terminal verification of the bounded startup screen with a long history, across terminal sizes, including logo, versions, colours, border: pass — tests/test_startup_history.py drives the client in a real pty on the real interactive code path and asserts the bounded first screen, region visibility across sizes, logo/versions, colour regions and the input frame; QA's environment e2e gate (authoritative for the full stack) passed. The pty harness uses a small stand-in engine process for the engine's CLI answers, which is a unit-level fixture for the client repository, not a replacement of the client's own UI path.
- AC-3/AC-4: older entries reachable after startup, stored history intact, new messages and live work output shown in full after startup: pass — The test suite covers scrolling back to older entries via the display text, verifying the on-disk transcript is unchanged, and sending/streaming a message after startup in the pty run to confirm live output is not clipped.
- Scope and constraints: single coherent change, only task files, no engine/command/message-contract change, no unrelated fixes: pass — Only forgel_code/interactive.py, forgel_code/screen.py and tests/test_startup_history.py are touched; no engine, command or message contract changes, no resize/list/indicator/slash/paste/project work, and no temporary, debug or generated files.
- Tests: no weakened or removed tests; documentation is review-only (no tests that read docs): pass — No test removals are reported; the new suite adds coverage; no test reads a documentation file.

## Blocking

- none

## Test Removals

- none


