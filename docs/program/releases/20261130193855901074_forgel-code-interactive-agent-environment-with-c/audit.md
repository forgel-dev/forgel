# Release audit 20261130193855901074_forgel-code-interactive-agent-environment-with-c

- Round: 4
- Verdict: fail
- At: 2026-12-01T23:17:36+00:00

## Summary

The release does not pass: the delivered Forgel Code client is never demonstrated end to end in a real terminal, the client continuation drops earlier actions and change decisions and re-sends the whole dialogue as one command-line request, and several product files are not attributed to any reviewed task.

## Findings

- [critical] [requirement_gap] main: The release's only real-terminal end-to-end gate drives `forgel live`, not the delivered `forgel-code` client, so the client's terminal behaviour is covered only by in-process and pipe-based tests. — Record one bounded real-terminal session of the installed client covering streaming, input during a run, actions, a diff decision, restart continuation and a failure, and make the project's verification fail when one of those behaviours is not observed.
- [major] [code_defect] code: The new continuation code in `forgel_code/interactive.py` serializes only owner text and TEXT answer items, then passes the entire accumulated transcript as a single `say --text` argument, so earlier actions/decisions are omitted and long histories or large pastes are bounded by the operating system argument limit. — The continuation should carry the earlier dialogue, actions and the outcome of each change decision, and a large message or long history should reach the engine unchanged rather than being constrained by a command-line argument.
- [major] [process_defect] main: The main diff changes `src/forgel/console.py`, `src/forgel/release_train.py`, `src/forgel/runtime_ops.py`, `tests/test_console.py` and `tests/test_release_train.py` without any done task listing those files in its change set. — Attribute the live-session command surface to the task that implements it, and route the release-train and runtime-operations changes through a task that covers and reviews them before publication.
