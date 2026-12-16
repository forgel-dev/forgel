# Task Review: Restart a running daemon after the combined client install or update

- Task: `20261216115814_restart-a-running-daemon-after-the-combi`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-16T21:05:29+00:00

## Summary

The attributed change implements the combined-installation worker replacement in install.sh: after the engine and client are placed it inspects the engine's own daemon worker through the client's engine module, reports to the reader only once the whole run has settled, ends a worker that was running (through the engine's own stop action, with a bounded wait) and ensures a replacement from the installed engine copy, leaving no worker when none ran and touching nothing on a client-only or --client-only run. Status/stop/ensure are the recorded engine-side contract in docs/engine-contract.md, the README, CHANGELOG and installer header describe the behavior and outcome wording accurately, and the added tests (tests/test_install_worker.py, tests/test_install.py, tests/test_install_engine.py) plus the engine stand-in cover the acceptance cases against the real installer script. No test removals, no documentation-reading checks, no unrelated or generated files were committed, and the uncommitted client-session files in the worktree are escalated work of another task, not part of this diff. QA and the task test command both pass; no defect was found in the inspected change.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `CHANGELOG.md`
- `README.md`
- `docs/engine-contract.md`
- `install.sh`
- `tests/stub_engine/install.sh`
- `tests/test_install.py`
- `tests/test_install_engine.py`
- `tests/test_install_worker.py`

## Requirements

- AC-1: With a worker running from an older engine copy and the run placing a strictly newer engine, the run succeeds, the previously running worker is gone, exactly one worker runs, and it reports the newly installed engine version. Judged by the repository's test gate.: pass — install.sh stops the running worker through the installed engine's daemon interface and ensures one worker from the installed engine copy, printing the worker outcome with the settled engine version; tests/test_install_worker.py and tests/test_install_engine.py cover this scenario against the real installer script.
- AC-2: With no engine installed but a worker still running from an earlier engine copy, the run that installs the engine leaves a worker started from the installed engine copy and removes the earlier one. Judged by the repository's test gate.: pass — The worker step runs on the combined path after the engine is installed, stops the stale worker identified by the freshly installed engine and ensures a replacement from the installed copy.
- AC-3: With the engine kept at its existing version and a worker already running, the run that changes only the client leaves a new worker on the same installed engine copy and the previous worker is gone. Judged by the repository's test gate.: pass — The worker replacement is not gated on the engine decision outcome; a kept engine still triggers stop plus ensure on the combined path, and the README and CHANGELOG state this explicitly.
- AC-4: With a running worker that ignores a polite stop request, the run still ends successfully with the old process gone and one worker on the installed engine copy within the run's bounded time. Judged by the repository's test gate.: pass — The installer applies a bounded stop limit and delegates the forced end to the engine's own stop action, which the recorded contract states asks then forces; tests exercise the forced-stop path through the engine stand-in.
- AC-5: With a running worker that cannot be ended at all, the run exits as a failure, names the cause and the next action, and states no success. Judged by the repository's test gate.: pass — Worker failure paths exit non-zero with the engine's cause printed and the collected success statements are only emitted after the worker step succeeds.
- AC-6: When no worker was running before the run, the run succeeds and no worker runs after it. Judged by the repository's test gate.: pass — A status answer reporting no running worker short-circuits to the 'no worker was running' outcome without invoking the ensure action.
- AC-7: An installation run that changes only the client, with a worker running, leaves that worker and the installed engine unchanged. Judged by the repository's test gate.: pass — The --client-only route bypasses the engine and worker handling entirely, and the README documents that a running worker stays untouched on that route.
- AC-8: Two identical combined runs with a worker running both succeed, no duplicate worker remains after either, and exactly one worker on the installed engine version runs after both. Judged by the repository's test gate.: pass — Each combined run stops the worker it found and then ensures a single worker, whose action leaves one running when one already runs, so a repeated run cannot leave a duplicate.
- AC-9: A successful combined run states the worker outcome for both cases — a running worker replaced on the installed engine version, and no worker running — together with the installed engine version. Judged by the repository's test gate.: pass — The worker outcome and the settled engine version are collected and printed together only at the end of a successful run, for both the replaced and the none-running case.
- AC-10: When a worker was running and the engine placed by the run cannot replace it, the run fails with a clear cause and next action and states no success. Judged by the repository's test gate.: pass — A rejected or failed stop/ensure from the installed engine turns into a non-zero exit carrying the cause and next action, and the run's success statements are suppressed.
- AC-11: Existing installation scenarios — absent engine, strictly newer engine, kept engine, and refusal below the supported minimum — keep their exit outcomes and their reported engine statements, and no existing assertion is removed or weakened. Judged by the repository's test gate.: pass — The engine decision logic and its messages are untouched; only surrounding comment wording changed, no test was removed or weakened, and the reported engine statements are still emitted on success.
- AC-12: Review confirms the installation affects only the worker the installed engine identifies as its own, changes no unrelated process or engine data, and needs no manual step from the owner. Judged by review.: pass — The installer never signals a process itself; identity, stopping and starting are delegated to the engine's daemon interface, and it writes no engine state. README and the installer output require no manual step from the owner.

## Blocking

- none

## Test Removals

- none


