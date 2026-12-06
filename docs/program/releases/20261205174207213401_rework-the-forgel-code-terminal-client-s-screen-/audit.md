# Release audit 20261205174207213401_rework-the-forgel-code-terminal-client-s-screen-

- Round: 2
- Verdict: fail
- At: 2026-12-06T19:29:54+00:00

## Summary

The owner's screen rework is delivered and proven by the real-terminal e2e: the run exits 0 and shows the first screen with a framed, colour-separated input window, the compact project-scoped work state (and its plain no-project form), immediate echo, stable selection and no reprinted status; the logo-plus-both-versions identity block and the region colours/border are covered by the added e2e steps and their unit tests. Two issues remain before a clean pass. (1) The resume fix delivered by task 10 is proven only in a pty test driven against the stand-in engine (`tests/delivery_engine.py`); the release's real-terminal e2e in `main` (`tests/e2e/run_client_terminal_e2e.py`) was not extended, so its command step still runs in a no-project session and resume inside a selected project is never exercised against the real engine. (2) The main release change set contains substantial engine product and test changes (console, watchdog, model, controller, task-review, locales) that no reviewed task's change set names; task 11's title covers watchdog/controller/model behaviour but its attributed files are limited to tasks.py, daemon.py and release_train.py.

## Findings

- [major] [requirement_gap] main: The real-terminal end-to-end verification never exercises the resume command inside a selected project against the real engine; the only proof runs against the stand-in engine. — Have the real-terminal e2e select a project through the client's own interactive interface, ask to resume, and assert that the session continues for that project with no invalid-request rejection and that it turns red when resume is rejected — judged against the real engine, not a stand-in.
- [major] [process_defect] main: Substantial engine product and test changes in the main release change set are not attributed to any reviewed task. — Task 11's scope names watchdog, release-train, task-review, controller and model behaviour; extend and re-review it so those implementation and test changes are attributed, or create a task that covers and reviews them.
