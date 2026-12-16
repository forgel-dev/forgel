# Task Review: Remove the old interactive Forgel client started without a command

- Task: `20261216115814_remove-the-old-interactive-forgel-client`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-16T12:24:22+00:00

## Summary

The change removes the implicit default that turned a bare `forgel` into the console: `cli.main` now prints a short no-operation message plus the list of operations and returns exit code 2, without touching any explicitly parameterized operation. The operation list is derived from the client command sets, the cost/version entry points and the CLI parser's subcommand choices, so it names only offered operations. The English and Russian locale entries and the setup hint were updated to point at a `forgel` operation or Forgel Code, and the user-facing documentation (README, PLAN.md, docs/install.md, docs/deploy.md) now presents the parameterized surface as the engine entry point and attributes interactive work to Forgel Code, with no remaining description of a bare `forgel` launch as an interactive client. A new test module covers the no-request launch (unit-level plus a real pseudo-terminal run), the absence of any launch path into the console, and unrecognised-operation and invalid-parameter failures, and the QA gate (local + environment.yaml) plus the task test command pass with no weakened or removed checks.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `PLAN.md`
- `README.md`
- `docs/deploy.md`
- `docs/install.md`
- `src/forgel/cli.py`
- `src/forgel/console.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `tests/test_cli_entry.py`

## Requirements

- FR-1 / AC-1, AC-2: a launch with no request shows a description of the offered operations and finishes by itself, unsuccessfully, without presenting a prompt or waiting for input: pass — `describe_operations` prints the no-operation message and the operation list to stdout and `main` returns 2; the test `test_a_launch_with_no_request_lists_operations_and_fails` asserts a non-zero exit and the message, and `test_a_no_request_launch_finishes_in_a_real_terminal` launches the engine in a real pseudo-terminal and confirms it exits on its own with no `forgel>` prompt.
- FR-3 / AC-3: the shown description names only operations the engine actually offers and contains no retired interactive entry: pass — `_operation_names` unions `cost`, `version`, the client command sets and the parser's subcommand choices, all of which are reachable operations; the console remains available only as an explicit operation. The test asserting the exact set re-derives the expectation with the same logic as the implementation, so it is a weak cross-check, but the companion test pins concrete operations (say, status, plan, live, questions, version) and the message text names no interactive entry.
- FR-4 / AC-4: every explicitly parameterized operation keeps its name, inputs and observable outcome: pass — The diff only changes the empty-argument branch of `cli.main`; argument parsing, dispatch and output paths are untouched, and the repository test gate covering these operations passes unchanged.
- FR-5 / AC-5: the free-text entry operation still accepts text and returns the same recorded result: pass — `say` lives in the client dispatcher and is not modified; the gate passes.
- FR-6 / AC-6: an unrecognised operation or invalid parameter reports an error and ends unsuccessfully without an interactive session: pass — argparse still rejects both, and the new tests assert non-zero exit, the `invalid choice` report on stderr, empty stdout, and that the console runner is never called.
- FR-7 / AC-7: no launch path may begin a retired interactive session, and checks of that behaviour are removed or updated without weakening others: pass — The only implicit path (bare `forgel` mapped to `chat`) is gone; `chat` itself remains an explicit operation, which is consistent with the recorded non-goals. `test_no_launch_path_starts_the_console` asserts both `cli.main` and `entry.main` never invoke the console. No existing test was removed or skipped in the attributed change.
- FR-8 / AC-8 (review-only): user-facing documentation presents the parameterized operation surface as the entry point, no longer describes a no-request launch as an interactive client, and attributes the interactive experience to Forgel Code: pass — README replaces the 'One Client' section with 'Engine Entry Point', states that a launch with no operation lists operations and exits unsuccessfully, and names Forgel Code as the interactive terminal client; docs/install.md and docs/deploy.md now point at `forgel version` / Forgel Code; PLAN.md records the new no-operation behaviour. No automated check reads these files.
- Mine: no unrelated feature, temporary, debug or generated file in the change set: pass — The commit touches only the CLI entry behaviour, its locale strings, the console module docstring, three documentation files, PLAN.md and one new test module; all of them belong to this change.

## Blocking

- none

## Test Removals

- none


