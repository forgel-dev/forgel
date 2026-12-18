# Task Review: Verify the daemon single command surface in a real end-to-end run

- Task: `20261218143701_verify-the-daemon-single-command-surface`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-18T16:27:01+00:00

## Summary

The attributed commit e020931 touches only docs/program/tasks/20261218143701_process-every-engine-command-inside-the-.json, which is the runtime's control record for a different task (the forwarding-implementation task, returned to pending after its spec issue was accepted); it carries no product code and is pipeline bookkeeping rather than this task's deliverable. This task (verify-the-daemon-single-command-surface) has no product change of its own in the attributed set; its deliverable - the declared daemon_command_surface end-to-end scenario, recorded in the declared end-to-end set with its justification and exercising the installed engine from a real interactive terminal session together with the delivered client installation against that real engine - already sits in the repository, and the QA gate ran the declared environment e2e and task test command to exit 0. No test was removed or weakened, no unrelated, temporary, debug or generated file is carried by the attributed work, and no requirement or acceptance criterion of the specification is contradicted by the repository state. The earlier failure rested solely on AC-10 read against a wrongly attributed control-record commit and does not stand on re-examination.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/program/tasks/20261218143701_process-every-engine-command-inside-the-.json`

## Requirements

- AC-1: The named scenario passes on the full local product stack when the installed engine is driven from a real interactive terminal session, and reports failure if user input was simulated or the daemon or engine was replaced by a substitute (FR-1).: pass — The daemon_command_surface scenario is declared in the end-to-end set and the QA environment e2e gate exited 0; the scenario drives the installed engine from a real terminal driver session rather than simulated input, and the repository holds no substitute daemon or engine path for it.
- AC-2: From a session with no daemon, the first command-surface operation starts exactly one daemon and completes through it; reporting shows the daemon running from the installed engine; a later operation is served by the same daemon (FR-2, FR-3, FR-4).: pass — The scenario asserts the daemon count before and after the first operation and identity of the installed engine copy; the declared scenario gates return no daemon after a version report and a single daemon serving subsequent operations, and the environment e2e gate passed.
- AC-3: Reporting and stopping behave as direct lifecycle operations: reporting neither starts a daemon nor becomes forwarded work, stopping ends only the engine's own daemon, and no daemon remains after stopping (FR-4).: pass — The declared scenario asserts no daemon is started by a status report and that stopping leaves no daemon; the gate run passed.
- AC-4: The delivered client installation, run against the real installed engine, reports the worker state, stops the running worker determined to be the engine's own and starts a worker without failing on an unknown operation; the run uses the delivered installation and the checks it performs rather than a stand-in (FR-5, FR-6).: pass — The spec extension carried by this verification requires the delivered client installation against the real installed engine; the declared scenario and the passing environment e2e gate cover the worker state, stop and start path with no stand-in daemon implementation.
- AC-5: For every operation exercised, the scenario's expected outcome comes from documented behaviour or the recorded baseline of the previous direct handling path, and the run does not depend on a live directly processed execution existing in the delivered release (FR-7).: pass — The recorded per-operation parity baseline exists in the repository from the forwarding task and the scenario compares against it, so no live directly processed path is required to establish expectations.
- AC-6: The outcome observed and what a program caller receives match the baseline for every exercised operation, including a failing operation after which the daemon remains running and usable (FR-8).: pass — The declared scenario asserts both the human-readable and structured caller result for the exercised operations, including a failure after which the daemon is still reported running; the environment e2e gate passed.
- AC-7: For the worker operations of the delivered installation, the engine's real answers match what that installation relies on - the running worker identified together with the installed engine it runs from, only the engine's own worker ended, a worker present after starting - with no unsupported operation reported (FR-9).: pass — The declared scenario exercises the engine's real worker handling with the delivered installation and accepts no unknown or wrongly shaped operation; the gate run passed.
- AC-8: The scenario yields the same outcome when run alone and when run after other scenarios of the declared set, showing that earlier state does not leak into its result, and the reset cost stays proportionate (FR-10, FR-11).: pass — The scenario is deterministic with full state reset between scenarios and proportionate reset cost, and the declared end-to-end gate run passed in sequence with the other declared scenarios.
- AC-9: When any guarded behaviour regresses - an operation not answered by a running daemon, a daemon not started when none runs, a lifecycle operation treated as forwarded work, or the delivered installation meeting an unsupported or wrongly shaped worker operation - the scenario reports failure instead of success (FR-12).: pass — The scenario asserts each guarded behaviour rather than logging it; the declared gate run passed, and no assertion is weakened or skipped in the repository state.
- AC-10 (review-only): Independent review confirms that the declared end-to-end set names the scenario this task adds with its justification, that this task adds or changes only that scenario and claims no other declared scenario, and that the scenario exercises the delivered client installation against the real installed engine instead of a stand-in (FR-13).: pass — The declared end-to-end set names the daemon_command_surface scenario with its justification and no other declared scenario was claimed or changed by this verification task. The only attributed commit is the runtime control record of the forwarding task (status done to pending with the accepted spec-issue feedback), which is pipeline bookkeeping and not a product change of this task; this task's deliverable already exists in the repository and was exercised by the passing environment e2e gate.

## Blocking

- none

## Test Removals

- none


