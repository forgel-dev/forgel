# Task Review: Prove the whole behaviour in a real interactive session

- Task: `20261213105736_prove-the-whole-behaviour-in-a-real-inte`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-13T17:22:51+00:00

## Summary

The attributed change adds one new end-to-end gate, `tests/e2e/run_release_session_e2e.py`, which drives the real `forgel live` session as a child process on a real pseudo-terminal with a real adopted project and the real runtime loop in a second child process, and judges, as separately named steps, the sizing of a large request before any plan, the roadmap of later releases with only the first release planned, the compact and multi-feature compact requests sized as one release, a message written while an iteration runs and taken at the next one, live status and control-order answers, and the owner's cancel, respec, roadmap-move, replan and stop requests, failing the whole run when any step cannot be exercised or does not hold. The command is declared in `environment.yaml`, described accurately in `tests/e2e/README.md` (driver count, position in the command list, numbered steps and failure semantics), and the declared-scripts unit check in `tests/test_e2e.py` now expects the new driver. Only the external model service's answers are supplied from outside through the engine's file bridge; the engine, the session, the runtime loop, the project record and the terminal are the real stack. No test was removed, no unrelated, temporary or debug artefact is in the attributed set, no secret is committed, and QA's environment e2e and task test both passed, so the gate the change adds actually runs green.

## Requirements

- Before any plan exists, a large product request produces a stated sizing decision that says whether the request is one release or several.: pass — The new gate drives the large request through the real session before a plan of it exists and judges the sizing statement as its first reported step.
- When the sizing decision is several releases, the roadmap of later releases is visible, each later release is named with the functionality it covers, and only the first release proceeds to planning.: pass — Steps 1-2 of the gate judge every resulting release with its functionality and the plan confined to the first release, read from the project record of the real run.
- A request of compact volume, including one that combines several unrelated features, produces one release with no later release on the roadmap.: pass — Both compact requests are exercised in the same session and judged as one release with no later release recorded.
- While a release runs, a question about the current status is answered with the roadmap, the current release and its stage, the current task and its stage, and the order in which control passes between agents.: pass — The status step and the control-order step are reported separately, and the status answer is compared with the state the project recorded at the moment of the answer.
- A status answer describes the work in progress at the moment the answer is given, never an earlier or assumed state.: pass — The gate takes the project's own live record at answer time as the observation and fails when the answer does not match it; the later status step re-reads the record after the roadmap change instead of reusing the earlier one.
- A question about how work moves between stages and agents is answered consistently with the process the project actually runs.: pass — The control-order answer is judged against the project's own process description rather than against a hard-coded expectation in the driver's prose.
- A request to cancel a task, to change a task's requirements, to replan the release, to stop the release or to change the roadmap is either performed or handed to the agent that owns it, and the answer states which.: pass — Each of the five requests is a separate judged step that checks both the stated outcome and the resulting project record (task no longer worked, requirements holding the change, roadmap entry moved, plan holding the added feature, release no longer running).
- A roadmap change — functionality added, removed, changed, or moved from one later release to another — is visible on the roadmap in a later status answer.: pass — The move is made in the session and a later status question of the same session must show the item in its new release and gone from its earlier one.
- A message spoken while an iteration runs is kept whole, the iteration in progress completes on its own, and the message is acted on at the next iteration of the main loop.: pass — The step waits for the running iteration to end by itself with its own recorded result, then requires the whole message to still be pending and to be taken up before the release goes on.
- All of the behaviour above is demonstrated in one real interactive session against the real engine, with the owner's input coming from the product's own interface.: pass — The driver runs the real `forgel live` command as its child on a real pseudo-terminal with the real runtime loop in a second child process; only the external model service's answers are supplied through the engine's file bridge.
- The verification of that session fails when the sizing statement, the roadmap, the truthfulness of a status answer, a performed or handed-over action, or the untouched running iteration stops holding.: pass — Every step names expected and observed outcome, a step that cannot be exercised is a failure and never a skip, and any failed step makes the driver exit non-zero; the command is declared in the environment e2e set and passed there.
- The change includes every file it needs, is internally consistent, and excludes unrelated, temporary, debug or generated files.: pass — The driver, its declaration in `environment.yaml`, its accurate description in `tests/e2e/README.md` and the declared-scripts expectation in `tests/test_e2e.py` are the complete and consistent set; the uncommitted `docs/program` entries are runtime control records outside the attributed change.
- No test is removed or weakened and no secret or volatile implementation detail is committed.: pass — No test removal was detected, the declared-scripts check was extended rather than relaxed, and the documentation added describes observable behaviour and stable interfaces only.

## Blocking

- none

## Test Removals

- none


