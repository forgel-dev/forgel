# Release audit 20261210101346434206_make-the-forgel-code-terminal-client-redraw-clea

- Round: 3
- Verdict: fail
- At: 2026-12-13T03:49:43+00:00

## Summary

The engine-side work, the client-side behaviours and both unit suites are green (main 1420 tests OK, code 1024 tests OK), and the client's real-terminal run proves the two project modes (project by folder, by command, no-project unfiltered, no engine inheritance) plus the installed-copy/version identity. But the release's own mandatory real-terminal verification, tests/e2e/run_client_terminal_e2e.py, exits 137 (watchdog: output frozen for 10 minutes in a sleep poll loop, every step failing on an unrecognised 'ready for the next message' state) and prints FAIL for the whole slash-suggestion block and for previously delivered client behaviours (live progress, long-line wrapping and arrow movement, typing echo, command, answer, markdown, code, selection, copy, region colours, identity-block copy). The run therefore never reaches the paste, resize and agent-question scenarios at all. The recorded coverage matrix is stale on this point: it claims the slash real-terminal steps PASS and describes the run as truncated before paste/questions, while the audited run shows those slash steps FAIL and a frozen harness. D-051/FR-16/AC-12 (real-terminal verification covering resize, paste, questions, both project modes and slash entry, failing on regression) is therefore not met, and the release cannot be published on a red mandatory gate.

## Findings

- [critical] [code_defect] main: The release's mandatory real-terminal verification hangs and exits 137 while printing FAIL for the whole slash-suggestion block and for previously delivered client behaviours, so it never reaches the paste, question and resize scenarios. — The installed client must be driven in a real terminal through slash entry (list opens, prefix narrows, arrows move the highlight, Enter runs the command, hand-typing gives the same answer, Escape dismisses, no-match sends nothing), pasting, the question surface and repeated resizes, and the run must end green with every scenario executed.
- [minor] [process_defect] main: The recorded requirement coverage matrix asserts real-terminal PASS results for the slash-suggestion steps that FAIL in the audited run and is silent about the previously green steps that now fail. — Keep the matrix to what the audited run actually shows, and cite only evidence that was observed.
