# Task Review: Require a minimum SQLite version at engine start and in the doctor

- Task: `20261225151842_require-a-minimum-sqlite-version-at-engi`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-25T15:39:53+00:00

## Summary

The change implements the minimum-SQLite-3.51.3 requirement coherently across every entry path. A new `sqlite_requirement` module compares versions by numeric release components (3.51.2 refused; 3.51.3, 3.51.10 and 3.100.0 accepted), produces one refusal naming the version found, the minimum and the next action, and is enforced at the engine entry point (`entry.main`/`entry.execute`), in the daemon lifecycle (`ensure_daemon`, `run_daemon`, `cmd_daemon`), on the relayed path (`forwarding.forward` turns the ledger refusal into the failure envelope; `DaemonRequestServer` returns a structured failure frame) and as a last line of defence in `Ledger.__init__` and `conversation._connect`, so nothing creates, opens or modifies a database and the background service is never started on an old library. `version` and `doctor` stay runnable and touch no database; `doctor` gained a `sqlite` check that passes with the version in use, fails with the same wording, counts as an issue, ends unsuccessfully and still prints every remaining check it can perform (the ledger section is the only skipped part). `docs/install.md` states the minimum as a stable installation requirement in its Requirements section, judged by review only, with no test reading the document. The new unit tests prove both comparison boundaries in the same run independently of the host library, the relay refusal, the doctor pass/fail behaviour and the no-database guarantee, and the baseline fixture was updated for the new doctor line. All attributed files serve the task, no unrelated, temporary or generated file is included, no test was removed or weakened, and QA plus the declared environment e2e (background service lifecycle on a compliant library) passed; no substituted reported version is offered as end-to-end evidence.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/install.md`
- `src/forgel/cli.py`
- `src/forgel/conversation.py`
- `src/forgel/daemon.py`
- `src/forgel/entry.py`
- `src/forgel/forwarding.py`
- `src/forgel/ledger.py`
- `src/forgel/locales/en.json`
- `src/forgel/locales/ru.json`
- `src/forgel/sqlite_requirement.py`
- `tests/fixtures/daemon_command_baseline.json`
- `tests/test_sqlite_requirement.py`

## Requirements

- **AC-1**: WP1-AC1: On a runtime reported as older than 3.51.3 the operation ends unsuccessfully, no database is created, opened or modified, and the background service is not started. Check: repository test gate.: pass — entry.execute/main refuse before dispatch, ensure_daemon and run_daemon raise before any work or process start, cmd_daemon refuses before settings or ledger, and Ledger.__init__ checks before connecting so no database file is created. Tests assert exit 1 and that ledger.sqlite3 is absent for a projected command, ledger construction and daemon start.
- **AC-2**: WP1-AC2: The refusal names the version found, the minimum 3.51.3 and the next action the owner can take. Check: repository test gate.: pass — sqlite_requirement.refusal_message carries the found version, MINIMUM_VERSION and an explicit install/upgrade instruction; tests assert all three fragments and that the refusal never reports success.
- **AC-3**: WP1-AC3: The comparison boundaries hold: 3.51.2 is refused, 3.51.3 is accepted, and 3.51.10 and 3.100.0 are accepted rather than treated as older than 3.51.3. Check: repository test gate.: pass — parse_version/compare_versions compare padded numeric tuples; tests cover 3.51.2, 3.51.3, 3.51.10, 3.100.0, 3.52.0, older-series releases and uncomparable strings.
- **AC-4**: WP1-AC4: An operation a client relays to the engine on an older library surfaces the refusal message to the caller instead of hanging or failing with an unrelated error. Check: repository test gate.: pass — forwarding.forward catches UnsupportedSqliteError from the connection probe and emits the failure envelope (same message, exit 1, JSON envelope under --json); DaemonRequestServer also answers with a structured error or terminal frame. Tests cover forward, entry.main, and a real running daemon serving a client whose local library reports 3.51.2.
- **AC-5**: WP2-AC1: On a compliant library the installation health report shows the storage-library check as passed together with the version in use and ends successfully when nothing else is wrong. Check: repository test gate.: pass — cmd_doctor reports the sqlite check with the found version and returns 0; tests assert 'OK   sqlite', the version and 'RESULT: OK'; the baseline fixture was updated with the new line.
- **AC-6**: WP2-AC2: On a runtime reported as older than 3.51.3 the report shows the storage-library check as failed with the version found, the minimum 3.51.3 and the next action, ends unsuccessfully, and creates, opens or modifies no database. Check: repository test gate.: pass — version_report yields the failed check with the refusal text, report() records the issue and the command returns 1, and the ledger block is skipped so no database is created (asserted in the tests, including the run through entry.main).
- **AC-7**: WP2-AC3: With the storage-library check failing the report still runs to completion and shows the remaining checks it can perform, instead of aborting. Check: repository test gate.: pass — Only the ledger section is skipped; the control, context window, tokenizer and later checks still print, 'RESULT: ISSUES' names the failed check, and 'version' plus flag-only invocations stay available and are tested on a patched old library.
- **AC-8**: WP3-AC1: The installation requirements state the minimum supported version 3.51.3, what happens at start and in the installation health report below it, and what the owner does then; no automated check reads that document. Check: review of the text.: pass — The Requirements section of docs/install.md states the 3.51.3 minimum, the start refusal before any database is touched or the background service starts, the health-report check with the same message, and the owner's upgrade action; no test, guard or assertion reads documentation files.
- **AC-9**: WP3-AC2: Both the refused and the accepted comparison case are exercised in the same run regardless of the library installed on the machine running the checks, and every existing engine guarantee stays green on a compliant environment with no check removed, skipped or weakened. Check: repository test gate.: pass — test_both_comparison_cases_hold_regardless_of_the_host_library patches the reported version for 3.51.2 and for 3.51.3/3.51.10/3.100.0 within one test; no test removal was detected and QA passed the repository suite (local + environment.yaml).
- **AC-10**: WP3-AC3: The real background service still starts and completes its own lifecycle on a compliant library. Check: the declared end-to-end scenario for the service lifecycle.: pass — The declared environment e2e passed with exit 0, and the added start-path guards only refuse below the minimum, leaving the compliant start path unchanged.
- **AC-11**: WP3-AC4: This task's evidence offers no substituted reported version as end-to-end proof for the refusal; the refused and accepted comparison cases are proven by the machine-independent checks, and the declared end-to-end run of the background service proves the start path is intact on a compliant library. Check: review of the task's evidence.: pass — The declared e2e scope remains the existing background-service lifecycle; patched-version checks exist only as unit tests establishing the comparison boundaries and are not presented as end-to-end refusal evidence.

## Blocking

- none

## Verdict Gate

- Decision: agree
- Reason: The pass verdict is consistent with the recorded evidence: all eleven acceptance criteria are marked met, QA passed, both the task test command and the declared daemon lifecycle e2e completed with exit code 0, and the verdict carries no blocking findings.
- Evidence relied on: {"checks": [{"command": "env FORGEL_E2E_SCENARIOS=daemon_lifecycle python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py", "criterion": "environment e2e", "exit_code": 0, "verdict": "pass"}, {"command": "python3 -m unittest tests.test_sqlite_requirement tests.test_doctor tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "criterion": "task test command", "exit_code": 0, "verdict": "pass"}], "criteria": ["**AC-1**: WP1-AC1: On a runtime reported as older than 3.51.3 the operation ends unsuccessfully, no database is created, opened or modified, and the background service is not started. Check: repository test gate.", "**AC-2**: WP1-AC2: The refusal names the version found, the minimum 3.51.3 and the next action the owner can take. Check: repository test gate.", "**AC-3**: WP1-AC3: The comparison boundaries hold: 3.51.2 is refused, 3.51.3 is accepted, and 3.51.10 and 3.100.0 are accepted rather than treated as older than 3.51.3. Check: repository test gate.", "**AC-4**: WP1-AC4: An operation a client relays to the engine on an older library surfaces the refusal message to the caller instead of hanging or failing with an unrelated error. Check: repository test gate.", "**AC-5**: WP2-AC1: On a compliant library the installation health report shows the storage-library check as passed together with the version in use and ends successfully when nothing else is wrong. Check: repository test gate.", "**AC-6**: WP2-AC2: On a runtime reported as older than 3.51.3 the report shows the storage-library check as failed with the version found, the minimum 3.51.3 and the next action, ends unsuccessfully, and creates, opens or modifies no database. Check: repository test gate.", "**AC-7**: WP2-AC3: With the storage-library check failing the report still runs to completion and shows the remaining checks it can perform, instead of aborting. Check: repository test gate.", "**AC-8**: WP3-AC1: The installation requirements state the minimum supported version 3.51.3, what happens at start and in the installation health report below it, and what the owner does then; no automated check reads that document. Check: review of the text.", "**AC-9**: WP3-AC2: Both the refused and the accepted comparison case are exercised in the same run regardless of the library installed on the machine running the checks, and every existing engine guarantee stays green on a compliant environment with no check removed, skipped or weakened. Check: repository test gate.", "**AC-10**: WP3-AC3: The real background service still starts and completes its own lifecycle on a compliant library. Check: the declared end-to-end scenario for the service lifecycle.", "**AC-11**: WP3-AC4: This task's evidence offers no substituted reported version as end-to-end proof for the refusal; the refused and accepted comparison cases are proven by the machine-independent checks, and the declared end-to-end run of the background service proves the start path is intact on a compliant library. Check: review of the task's evidence."], "qa_status": "pass"}

## Test Removals

- none


