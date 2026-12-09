# Release audit 20261207103830172322_make-the-forgel-code-terminal-client-choose-its-

- Round: 2
- Verdict: fail
- At: 2026-12-09T16:10:49+00:00

## Summary

The release delivers the folder-derived active project, the live work-progress section, the compact/no-reprint work state and the wrapped-row caret navigation, and every unit suite the runtime ran is green (code: 813 tests OK; main: exit 0 three times). The release's own real-terminal gate, however, is red: `env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py` exited 1, failing exactly the inherited-engine-project behaviour and the header statement of that origin — a named owner requirement (FR-2, AC-2, FR-12, AC-5) therefore has no green real-terminal evidence, which blocks publication. The coverage matrix is corrected accordingly: several rows still claimed that run exited 0 and ended green. One further non-blocking finding: the removal of the documented FORGEL_PLAN_ON_FAILURE option, its configuration code and its tests appears in the range but in no task's recorded change set. Runtime suites failed: env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py (exit 1).

## Findings

- [major] [requirement_gap] main: The release's real-terminal gate is red on the inherited-engine-project behaviour and its stated origin, so a named owner requirement is unverified before publication. — The inherited-project behaviour must be demonstrated by a green real-terminal run: the installed client started in a place outside any attached repository shows the engine's current project, states that it was inherited, and the declared gate ends green before the release is published.
- [minor] [process_defect] main: The removal of the documented FORGEL_PLAN_ON_FAILURE option, its configuration code and its tests is present in the range but in no task's recorded change set. — Give the removed milestone-stop option and its tests a task that states and reviews the new behaviour, so the change is attributable to a reviewed task rather than sitting inside the release range.
- [major] [requirement_gap] —: the program e2e command 'env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py' exited 1: ───────────────────────────────────────────────────────────────────────────────────────────────────┘]
PASS continued conversation: earlier output stays in the scrollback [ease: unknown state: ready for the next message project: terminal-e2e-b496d703 (from the startup folder) release: unknown state: 1 more message(s) accepted, waiting for the engine accepted: Show the greeting module as code. you Show the greeting module as code. project: terminal-e2e-b496d703 (from the startup folder) release: unknown state: the agent is working, the answer arrives as it is written]
FAIL client terminal e2e is red: active project: a session started where no attached repository exists shows the project the engine is working on, active project: the screen says the active project was inherited from the engine
