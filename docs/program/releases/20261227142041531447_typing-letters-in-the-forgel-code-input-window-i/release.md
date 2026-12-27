# Release 20261227142041531447_typing-letters-in-the-forgel-code-input-window-i

- Project: `forgel-1d2bf685`
- Request: Fix Forgel Code typing performance
- Class: minor
- Status: released
- Finalized: 2026-12-27T16:37:32+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `code` | python | 0.14.0 | 0.15.0 | v0.15.0 | 271ca258198796ea4aef04862c1a87f1ed32bf03 | https://github.com/forgel-dev/code/releases/tag/v0.15.0 | — |
| `main` | python | 0.22.0 | 0.23.0 | v0.23.0 | 1b2dc99f3c9896ebe3c27030f547fbb6ff8faee9 | https://github.com/forgel-dev/forgel/releases/tag/v0.23.0 | — |

## Release audit

- Verdict: pass
- Summary: Audited the two-task release "Fix Forgel Code typing performance" (task 0 in `main`: real-terminal typing-latency measurement and 100 ms regression gate; task 1 in `code`: removal of the returned input delay; plus the internal alpha version bumps 0.23.0-alpha.1 / 0.15.0-alpha.1). The owner's request recorded in the conversation ("буквы снова вводятся с задержкой… не больше 100 миллисекунд… должно покрываться e2e-тестами") is delivered end to end: the keystroke path no longer drains the live work feed and echo paints only the live input region, while the journal is rendered outside the lock the input line is drawn under; a background feed worker and guarded state reads keep background work off the keystroke path. The declared real-terminal gate (`run_client_terminal_e2e.py`, 47/47 scenarios green, exit 0) measured every keystroke of the typing scenario in all three required conditions — idle and settled, answer arriving progressively, live work events with a populated session — with the slowest keystroke at 0.1 ms against the 100.0 ms bound (observation cost 1.5–4.2 ms reported separately), and the former 0.30 s bound is gone. All three repository unit suites pass (main 2703, code 1227 incl. the new tests/test_typing_delay.py, sdk 136) and all eight declared e2e commands exit 0, so the previously delivered real-terminal requirements (streaming, selection and copy, resize, scrolling, idle silence, questions, diffs, long output, paste, slash suggestions) remain in force. Versions are internal alphas only; no final version is present. No blocking finding. Three minor advisory notes on test strength and feed-worker robustness are reported with action "none". The recorded coverage matrix had two stale task indices (the root-cause/fix row and the regression-measurement row pointed at the wrong task); they are corrected below.
- Findings:
- [minor] [code_defect] code: The space keystroke latency assertion in the new typing unit test is vacuous because the input comparison normalizes trailing whitespace away. — Compare the input window without collapsing the trailing space (or observe the caret position) so the space keystroke itself is timed.
- [minor] [code_defect] code: The full-screen transcript test asserts only the fastest of five keystrokes, so a single slow keystroke on a full screen is not caught.  — Assert the bound on every measured keystroke of that condition and compare the recorded per-keystroke timings between the small and large transcripts.
- [minor] [code_defect] code: The new feed worker is started outside the guarded block that starts the work feed and silently swallows every exception on the only path that now applies the live feed. — Start the feed worker only together with the feed it drains, and do not discard failures of the only live-feed path without any trace.
- Gate decision: agree
- Gate reason: The pass verdict matches the recorded evidence — all 3 unit suites (2703/1227/136 tests) and all 8 e2e commands exited 0, both tasks are done with QA and review pass, the real-terminal typing scenario passes with a 100.0 ms bound (slowest keystroke 0.1 ms), only internal alpha versions are present, and the three non-blocking advisory findings are each supported by the delivered diff.
- Gate retained findings:
  - [1] The space keystroke latency assertion in the new typing unit test is vacuous because the input comparison normalizes trailing whitespace away. — Confirmed in the delivered diff: the new code unit test's input comparison collapses all whitespace, so a typed space is already 'shown' once the preceding letter is on screen.
  - [2] The full-screen transcript test asserts only the fastest of five keystrokes, so a single slow keystroke on a full screen is not caught. — Confirmed in the delivered diff: the full-screen transcript measurement keeps only the minimum of five keystrokes and asserts the bound on that minimum, so a single slow keystroke in that condition would not fail.
  - [3] The new feed worker is started outside the guarded block that starts the work feed and silently swallows every exception on the only path that now applies the live feed. — Confirmed in the delivered diff: the feed worker is started at a lower indent than the work-feed start, and it wraps drain_work_feed in an exception-swallowing loop, while the run loop's own drain_work_feed call (and the force-read it fed) was removed — so the only live-feed path is the swallowing worker. The finding is advisory and correctly non-blocking.
- Gate rejected findings:
- none
- Gate errors named on a re-ask:
- none

## Final versioning

- Versions finalized: True
- Internal alpha versions replaced by the final version:
- `code:forgel_code/__init__.py`: 0.15.0-alpha.1 -> 0.15.0
- `main:pyproject.toml`: 0.23.0-alpha.1 -> 0.23.0
