# Release audit 20261210101346434206_make-the-forgel-code-terminal-client-redraw-clea

- Round: 2
- Verdict: fail
- At: 2026-12-13T01:51:54+00:00

## Summary

The change set delivers the five owner-visible capabilities and the engine/client contracts behind them, and the repaired main unit suite (1420 tests OK) and code unit suite (1020 tests OK) are green, as are run_client_e2e, run_session_e2e, run_self_hosting_e2e and run_control_e2e. It cannot ship as it stands: the release's mandatory real-terminal verification of the installed client (tests/e2e/run_client_terminal_e2e.py) did not reach a green result in this audit — one invocation was killed by the watchdog with exit 137 while the client sat idle and the engine's queued message never advanced, and the recorded rerun output stops after the ordinary-input steps without the paste, single/multi-select question, resize or no-project scenarios and without a final green verdict. Those scenarios are exactly the proof the owner made mandatory (AC-1, AC-2, AC-3..AC-5, AC-7..AC-12), so the central acceptance evidence is unverified. The coverage matrix is corrected accordingly (it also carried stale unit-suite and self-hosting/control claims that contradict this audit's runs).

## Findings

- [critical] [code_defect] code: The client stalls instead of consuming the engine's output, so the release's mandatory real-terminal verification never completes. — The client must keep reading the engine's stream while the owner sits at the prompt, so a queued message is shown and every declared real-terminal scenario runs to completion.
