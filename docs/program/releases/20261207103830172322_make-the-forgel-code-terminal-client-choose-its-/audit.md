# Release audit 20261207103830172322_make-the-forgel-code-terminal-client-choose-its-

- Round: 3
- Verdict: pass
- At: 2026-12-09T18:39:26+00:00

## Summary

The change set delivers the four owner behaviours. The client resolves its active project from the startup folder or inherits the engine's current project, including while a release is running, states the origin on screen and says plainly when no project is active; it shows live, updating progress of the running task and release stage in a compact two-row section that leaves the terminal's scrollback, selection and idle behaviour intact; and Up/Down walk the drawn rows of a long wrapped message, with Down reaching the end and Up the beginning. The runtime's fresh audit runs are green: the unit suites exit 0 (the main suite's recorded run reports 1219 tests OK and the code suite 813 tests OK), and every declared program e2e exits 0, including env PYTHONPATH=src python tests/e2e/run_client_terminal_e2e.py, which now ends with PASS client terminal e2e is green; the inherited-project step that was red in the previous round was fixed by tasks 14 and 15. The coverage matrix is corrected where it still recorded that red run. Two minor, non-blocking findings remain: the code repository's terminal-give-back and finishing-request change is not attributed to any reviewed task, and the engine progress report hardcodes English so the newly added Russian strings are unreachable.

## Findings

- [minor] [process_defect] code: The release diff changes forgel_code/terminal.py and tests/test_live_work.py, but no task's recorded change set names either file. — Give this behaviour a reviewed task (the live-work/session task) so the terminal-give-back guard and the finishing-request hand-over are specified, reviewed and evidenced.
- [minor] [code_defect] main: src/forgel/progress.py hardcodes LANG = en, so the Russian progress strings added in the same change are never used. — Have the progress report follow the same language as the rest of the session's reports.
