# Release audit 20261214184720470682_deliver-live-uninterrupted-visibility-of-release

- Round: 1
- Verdict: fail
- At: 2026-12-15T13:41:44+00:00

## Summary

All five owner complaints are delivered and proven: the engine journals and streams the real model and runtime actions plus task status and release stage transitions (main, task 5), the client renders that stream live, bounds the startup history, redraws the input frame cleanly on resize, shows the structured colour-coded task list with on-demand detail, and keeps a persistent in-flight action indicator (code, tasks 0-4); the real-terminal gate in main (task 6) exercises every one of them on the installed client against the real engine in an interactive terminal and all six declared e2e commands exit 0. The release is held back because both repositories' unit suites exit non-zero in the audit run: main's newly added X error-handler registration in tests/e2e/terminal_driver.py raises TypeError and breaks a pre-existing environment test, and the client suite fails two tests (the live release-stage proof and an order-dependent slash input check).

## Findings

- [major] [code_defect] main: The new X11 error-handler registration in tests/e2e/terminal_driver.py raises TypeError during the main repository's unit run and breaks a pre-existing environment test. — Register the X error handler in a form the shared loader can always call and keep the existing environment test green.
- [major] [code_defect] code: The client repository's unit suite exits 1 with two failures after this release's client changes: the live release-stage proof and an order-dependent ordinary-input check. — Make the client's running-work display and its ordinary-input path behave the same regardless of test order, and keep the new live activity entries.
