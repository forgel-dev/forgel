# Agent Run: Require a minimum SQLite version at engine start and in the doctor

- Task: `20261225151842_require-a-minimum-sqlite-version-at-engi`
- Status: `done`
- Repository: `main`
- Steps: 67
- Finished: 2026-12-25T15:37:15+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- Exempt diagnostic commands run locally in the invoking process when the library is non-compliant, because the daemon cannot start on that library; on a compliant library their existing forwarding behaviour is unchanged.
- The refusal for a local non-compliant engine is surfaced when the local ledger would actually be opened or the local daemon started, so relaying through a remote or already-running compliant daemon is not blocked by the client's own library.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 67
- Estimated input tokens (all calls): 5507931
- Provider input/output tokens: 6638013 / 63329
- Provider cache hit/miss tokens: 6442624 / 195389
- Estimated prompt at the end: 89211 tokens
- State: not needed

## Specification (`docs/program/specs/20261225151842_require-a-minimum-sqlite-version-at-engi.md`)

# Task Spec: Require a minimum SQLite version at engine start and in the doctor

## Document Information

| Field | Value |
|-------|-------|
| Feature | Require a minimum SQLite version at engine start and in the doctor |
| Project | — |
| Task | `20261225151842_require-a-minimum-sqlite-version-at-engi` |
| Plan | `20261225142331_parallel-work-on-several-projects-in-one` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-25T15:18:42+00:00 |
| Source | Plan `20261225142331_parallel-work-on-several-projects-in-one` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The engine keeps its durable state in a database library running in write-ahead-logging mode. Releases of that library from 3.7.0 through 3.51.2 carry the WAL-reset defect: when two connections in different threads or processes write or checkpoint the same database at the same instant, pages can be overwritten and the database corrupted — this already happened in practice, with an environment shipping 3.46.1 and an index page overwriting the database header. An engine that starts on such a library opens a database it can destroy, and today nothing tells the owner that the library in use is unsafe: the engine just starts and the installation health report says nothing about it.

**Outcome:** An engine running on a database library older than 3.51.3 refuses to start work: it creates, opens and modifies no database, starts no background service, and ends unsuccessfully with a message naming the version found, the required minimum 3.51.3 and the next action the owner can take. The installation health report shows a storage-library check with the version in use, passes it on a compliant library and fails it, with the same message, on an older one — and while failing it opens no database. The installation requirements state the minimum supported version 3.51.3 as a stable requirement of the product. The comparison boundaries are proven by checks independent of the library installed on the machine running them, no substituted reported version is offered as end-to-end evidence, and the real background service still starts and completes its lifecycle on a compliant library.

## Product Intent

Forgel must never open or modify durable state on a database library that can silently corrupt it, and must tell its owner plainly and as early as possible that the runtime is below the minimum supported version and what to do about it; the installation requirements carry that minimum as a stable product requirement so an operator can prepare a compliant machine before running anything.

## User Experience

An owner whose machine has a database library older than 3.51.3 gets a clear refusal instead of a silently corrupted project database: the engine does not start, names the version it found, names the minimum 3.51.3 and says what to do next. The installation health report on the same machine shows the failing storage-library check with the same wording and ends unsuccessfully, without touching a database on the way. On a compliant machine nothing changes: the engine starts as before, the report shows the check passed together with the version it found, and the background service's own lifecycle works unchanged. Reading the installation requirements tells an operator that 3.51.3 is the minimum before installing.

## Roadmap

—

## Goals

- Never create, open or modify a database when the database library in use is older than 3.51.3.
- Report the refusal clearly, naming the version found, the minimum 3.51.3 and the next action, on every path a caller can take.
- Show the storage-library check with the version in use in the installation health report, failing it and ending unsuccessfully on an older library without touching a database.
- State the minimum supported database library version in the installation requirements.
- Prove the comparison boundaries without depending on the library of the machine that runs the checks, never accept a substituted reported version as end-to-end evidence, and keep the existing suite and the background service's lifecycle green on a compliant library.

## Non-Goals

- Building and installing the database library from sources at a pinned fresh version in the project's own images, with build-time version verification — that is a separate task of the same release and lands before this one.
- One connection per project worker thread, short transactions, busy timeout, migrations before threads start, keeping the service lock with the supervisor and a single checkpointer.
- Per-project worker threads, the supervisor, project routing and the parallel end-to-end scenarios.
- Exercising the refusal against a genuinely older database library end to end — that is later work of the release; this task's declared end-to-end scope covers only the existing background-service lifecycle on a compliant library, and a substituted reported version is never presented as end-to-end evidence.
- Checking anything about the storage library beyond its version — journal settings, feature availability, page size or other behaviour.
- Extending the installer to install or upgrade the database library.
- Stating the storage-library minimum anywhere other than the installation requirements.
- Adding any automated test, guard or assertion that reads a documentation file.
- Rewriting Forgel Code, the SDK, the Telegram bot or the web interface.
- Any change to the documented daemon API semantics — operations, results, error envelopes, protocol versions, live event stream, questions and answers, interruption.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-141: The engine may be changed if that is required to achieve the goal. | Recorded user decision log, D-141. |
| — | D-142: e2e rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and release audit — every scenario has a deterministic verifiable outcome (change the criterion or delete the scenario with justification), and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | Recorded user decision log, D-142. |
| — | D-143: Automated tests that read documentation files are forbidden; correctness of documentation is established by review of the text. | Recorded user decision log, D-143. |

## Functional Requirements

- **FR-1**: WP1-R1: When the database library the engine runs on is older than 3.51.3, the engine refuses to start work: before any database is created, opened or modified, and before the background service is started, the operation ends unsuccessfully, and no database is created, opened or changed.
- **FR-2**: WP1-R2: The refusal names the version found, the required minimum 3.51.3 and the next action the owner can take to obtain a compliant library; it never reports success, never continues in a reduced mode and never starts the background service.
- **FR-3**: WP1-R3: Versions are compared by numeric release components rather than as text: 3.51.2 is refused, 3.51.3 is accepted, and a newer library whose component has more digits (3.51.10, 3.100.0) is accepted; every version older than 3.51.3 is refused, including earlier-series releases that carry a backported fix, because the reported version alone cannot tell them apart.
- **FR-4**: WP1-R4: On a library at or above 3.51.3 the engine behaves exactly as before and no existing behaviour changes; the refusal on an older library reaches the caller on both paths — an operation the engine carries out itself and an operation a client relays to the engine — as a readable failure carrying the message of WP1-R2, never as a silent wait or an unexplained crash.
- **FR-5**: WP2-R1: The installation health report shows a storage-library check: passed, together with the version in use, when the library meets the minimum; failed, with the version found, the minimum 3.51.3 and the next action, when it is older; a failed check counts as an issue and ends the report unsuccessfully.
- **FR-6**: WP2-R2: While the database library is older than the minimum, the installation health report creates, opens and modifies no database, still runs to completion and reports the remaining checks it can perform, and ends unsuccessfully naming the failed check; the engine's own identity report stays available on such a machine because it reads no database and writes nothing.
- **FR-7**: WP3-R1: The installation requirements text of the product states the minimum supported database library version 3.51.3 as a stable requirement, that the engine checks it at start and the installation health report shows it, and what the owner does on a machine below the minimum; correctness of that text is established by review of its wording, and no automated check reads it.
- **FR-8**: WP3-R2: The comparison boundaries — refusal below the minimum and acceptance at or above it — are proven by checks that do not depend on which library the machine running them has, and a substituted reported version is never offered as end-to-end evidence for the refusal; every existing guarantee of the engine keeps passing on a compliant environment with nothing removed, skipped or weakened, and the real background service still starts and completes its own lifecycle on a compliant library.

## User Stories

- As the owner, I want the engine to refuse to start on a database library older than 3.51.3 and tell me what to do, so that no project database is corrupted by the write-ahead-log defect.
- As the owner, I want the installation health report to show the storage-library check with the version in use and fail it with instructions on an older library, so that I see the problem before any work starts.
- As an operator installing Forgel, I want the installation requirements to state the minimum database library version, so that I can prepare a compliant machine.
- As the owner, I want a substituted reported version never to count as proof of the refusal, so that the safety rule is trusted only on real behaviour.

## Acceptance Criteria

- **AC-1**: WP1-AC1: On a runtime reported as older than 3.51.3 the operation ends unsuccessfully, no database is created, opened or modified, and the background service is not started. Check: repository test gate.
- **AC-2**: WP1-AC2: The refusal names the version found, the minimum 3.51.3 and the next action the owner can take. Check: repository test gate.
- **AC-3**: WP1-AC3: The comparison boundaries hold: 3.51.2 is refused, 3.51.3 is accepted, and 3.51.10 and 3.100.0 are accepted rather than treated as older than 3.51.3. Check: repository test gate.
- **AC-4**: WP1-AC4: An operation a client relays to the engine on an older library surfaces the refusal message to the caller instead of hanging or failing with an unrelated error. Check: repository test gate.
- **AC-5**: WP2-AC1: On a compliant library the installation health report shows the storage-library check as passed together with the version in use and ends successfully when nothing else is wrong. Check: repository test gate.
- **AC-6**: WP2-AC2: On a runtime reported as older than 3.51.3 the report shows the storage-library check as failed with the version found, the minimum 3.51.3 and the next action, ends unsuccessfully, and creates, opens or modifies no database. Check: repository test gate.
- **AC-7**: WP2-AC3: With the storage-library check failing the report still runs to completion and shows the remaining checks it can perform, instead of aborting. Check: repository test gate.
- **AC-8**: WP3-AC1: The installation requirements state the minimum supported version 3.51.3, what happens at start and in the installation health report below it, and what the owner does then; no automated check reads that document. Check: review of the text.
- **AC-9**: WP3-AC2: Both the refused and the accepted comparison case are exercised in the same run regardless of the library installed on the machine running the checks, and every existing engine guarantee stays green on a compliant environment with no check removed, skipped or weakened. Check: repository test gate.
- **AC-10**: WP3-AC3: The real background service still starts and completes its own lifecycle on a compliant library. Check: the declared end-to-end scenario for the service lifecycle.
- **AC-11**: WP3-AC4: This task's evidence offers no substituted reported version as end-to-end proof for the refusal; the refused and accepted comparison cases are proven by the machine-independent checks, and the declared end-to-end run of the background service proves the start path is intact on a compliant library. Check: review of the task's evidence.

## Work Packages

### 1. Refusal to start work below the minimum library version, and acceptance at or above it
- WP1-R1: When the database library the engine runs on is older than 3.51.3, the engine refuses to start work: before any database is created, opened or modified, and before the background service is started, the operation ends unsuccessfully, and no database is created, opened or changed.
- WP1-R2: The refusal names the version found, the required minimum 3.51.3 and the next action the owner can take to obtain a compliant library; it never reports success, never continues in a reduced mode and never starts the background service.
- WP1-R3: Versions are compared by numeric release components rather than as text: 3.51.2 is refused, 3.51.3 is accepted, and a newer library whose component has more digits (3.51.10, 3.100.0) is accepted; every version older than 3.51.3 is refused, including earlier-series releases that carry a backported fix, because the reported version alone cannot tell them apart.
- WP1-R4: On a library at or above 3.51.3 the engine behaves exactly as before and no existing behaviour changes; the refusal on an older library reaches the caller on both paths — an operation the engine carries out itself and an operation a client relays to the engine — as a readable failure carrying the message of WP1-R2, never as a silent wait or an unexplained crash.
- WP1-AC1: On a runtime reported as older than 3.51.3 the operation ends unsuccessfully, no database is created, opened or modified, and the background service is not started. Check: repository test gate.
- WP1-AC2: The refusal names the version found, the minimum 3.51.3 and the next action the owner can take. Check: repository test gate.
- WP1-AC3: The comparison boundaries hold: 3.51.2 is refused, 3.51.3 is accepted, and 3.51.10 and 3.100.0 are accepted rather than treated as older than 3.51.3. Check: repository test gate.
- WP1-AC4: An operation a client relays to the engine on an older library surfaces the refusal message to the caller instead of hanging or failing with an unrelated error. Check: repository test gate.

### 2. Storage-library check in the installation health report without touching a database
- WP2-R1: The installation health report shows a storage-library check: passed, together with the version in use, when the library meets the minimum; failed, with the version found, the minimum 3.51.3 and the next action, when it is older; a failed check counts as an issue and ends the report unsuccessfully.
- WP2-R2: While the database library is older than the minimum, the installation health report creates, opens and modifies no database, still runs to completion and reports the remaining checks it can perform, and ends unsuccessfully naming the failed check; the engine's own identity report stays available on such a machine because it reads no database and writes nothing.
- WP2-AC1: On a compliant library the installation health report shows the storage-library check as passed together with the version in use and ends successfully when nothing else is wrong. Check: repository test gate.
- WP2-AC2: On a runtime reported as older than 3.51.3 the report shows the storage-library check as failed with the version found, the minimum 3.51.3 and the next action, ends unsuccessfully, and creates, opens or modifies no database. Check: repository test gate.
- WP2-AC3: With the storage-library check failing the report still runs to completion and shows the remaining checks it can perform, instead of aborting. Check: repository test gate.

### 3. Stated minimum in the installation requirements and machine-independent proof with the start path kept intact
- WP3-R1: The installation requirements text of the product states the minimum supported database library version 3.51.3 as a stable requirement, that the engine checks it at start and the installation health report shows it, and what the owner does on a machine below the minimum; correctness of that text is established by review of its wording, and no automated check reads it.
- WP3-R2: The comparison boundaries — refusal below the minimum and acceptance at or above it — are proven by checks that do not depend on which library the machine running them has, and a substituted reported version is never offered as end-to-end evidence for the refusal; every existing guarantee of the engine keeps passing on a compliant environment with nothing removed, skipped or weakened, and the real background service still starts and completes its own lifecycle on a compliant library.
- WP3-AC1: The installation requirements state the minimum supported version 3.51.3, what happens at start and in the installation health report below it, and what the owner does then; no automated check reads that document. Check: review of the text.
- WP3-AC2: Both the refused and the accepted comparison case are exercised in the same run regardless of the library installed on the machine running the checks, and every existing engine guarantee stays green on a compliant environment with no check removed, skipped or weakened. Check: repository test gate.
- WP3-AC3: The real background service still starts and completes its own lifecycle on a compliant library. Check: the declared end-to-end scenario for the service lifecycle.
- WP3-AC4: This task's evidence offers no substituted reported version as end-to-end proof for the refusal; the refused and accepted comparison cases are proven by the machine-independent checks, and the declared end-to-end run of the background service proves the start path is intact on a compliant library. Check: review of the task's evidence.

## End-to-end Scope

—

## Scope Boundaries

- A start-time refusal of the engine when the database library it runs on is older than 3.51.3, taking effect before any database is created, opened or modified and before the background service starts.
- The wording of that refusal: the version found, the required minimum 3.51.3 and the next action the owner can take.
- Comparing versions by numeric release components, so 3.51.2 is refused while 3.51.3, 3.51.10 and 3.100.0 are accepted.
- The same refusal reaching a caller that relays its operation to the engine, as a readable failure rather than a silent wait or an unexplained crash.
- A storage-library check in the installation health report that passes with the version in use on a compliant library and fails on an older one, counting as an issue and ending the report unsuccessfully.
- The installation health report creating, opening and modifying no database while the library is older, and still reporting the other checks it can perform.
- The engine's own identity report staying available on an older library, because it reads no database and writes nothing.
- The minimum supported database library version 3.51.3 stated in the installation requirements, judged by review of the text.
- Checks that prove the refusal and the acceptance at comparison level independently of the library installed on the machine running them.
- The existing declared end-to-end run of the background service, which still starts and completes its lifecycle on a compliant library after the start path changes.
- Building and installing the database library from sources at a pinned fresh version in the project's own images, with build-time version verification — that is a separate task of the same release and lands before this one.
- One connection per project worker thread, short transactions, busy timeout, migrations before threads start, keeping the service lock with the supervisor and a single checkpointer.
- Per-project worker threads, the supervisor, project routing and the parallel end-to-end scenarios.
- Exercising the refusal against a genuinely older database library end to end — that is later work of the release; this task's declared end-to-end scope covers only the existing background-service lifecycle on a compliant library, and a substituted reported version is never presented as end-to-end evidence.
- Checking anything about the storage library beyond its version — journal settings, feature availability, page size or other behaviour.
- Extending the installer to install or upgrade the database library.
- Stating the storage-library minimum anywhere other than the installation requirements.
- Adding any automated test, guard or assertion that reads a documentation file.
- Rewriting Forgel Code, the SDK, the Telegram bot or the web interface.
- Any change to the documented daemon API semantics — operations, results, error envelopes, protocol versions, live event stream, questions and answers, interruption.

## Risks

- If the project's check environment does not yet carry a compliant library, the start refusal makes every unit run and every end-to-end run of the project fail on that environment.
- Comparing versions as text instead of by numeric components would refuse 3.51.10 or accept 3.51.2 while looking correct on the common case.
- The check must cover every path that would open a database — starting the background service, database-backed operations and the path a client relays through the engine; a missed path still opens a database on an unsafe library.
- The installation health report opens a database today; if the check does not take effect before that open, the report itself touches a database that could be corrupted.
- The runtime may use an older library than the one installed on the machine, so a check that inspects the machine rather than the library the engine actually uses would pass while the engine is unsafe.
- Checks that substitute only one entry point can give false assurance while another entry point still starts on an old library.
- The project's check environment carries a compliant library, so the refusal on an older library can never appear in this task's declared end-to-end run; this task therefore proves the boundaries at comparison level and runs the existing service-lifecycle scenario, and must not present a substituted reported version as end-to-end evidence.
- Changes to the start path or the installation health report can regress existing behaviour; existing guarantees must be kept rather than weakened, and the declared service-lifecycle scenario is the check that catches a broken start path on a compliant library.

## Open Questions

- None.

## Assumptions

- "Engine start" means any engine process that would perform work backed by its databases — starting the background service or carrying out an operation; the identity report and the installation health report stay runnable so a non-compliant machine can be diagnosed.
- The service-lifecycle scenario of the declared daemon end-to-end set is the one whose start path this change alters, because it starts the real background service and stops it again; it is therefore the scenario this task runs on a compliant library.
- The refusal on a genuinely older database library is exercised outside this task: this task's declared end-to-end scope contains only the existing service-lifecycle scenario, and the comparison-level checks never present a substituted reported version as end-to-end evidence.
- The minimum is stated in the installation requirements text, which already carries the other installation prerequisites; no other document is required to repeat it.
- Earlier-series releases carrying a backported fix stay refused, following the recorded minimum 3.51.3; accepting them later would be a new product decision.
- The installation health report already shows a failed check as an issue and ends unsuccessfully, so the storage-library check follows that same reporting shape.
- The project's images already ship a compliant library by the time this task is verified, because that change is ordered earlier in the same release.

## Related Documents

- docs/install.md
- docs/daemon-api.md
- FORGEL.md
- AGENTS.md

## Revision History

- 1.0 — initial specification: refusal at engine start and a storage-library check in the installation health report for the minimum database library version 3.51.3, the stated installation requirement, and checks independent of the host library.
- 1.1 — split the requirements and acceptance into three cohesive work packages with integer indices, and removed implementation detail from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2 — gave every work package a title alongside its integer id.
- 1.3 — removed the claim that the refusal cannot be exercised end to end and recorded that the refusal is proven against a genuinely older database library present in the declared end-to-end stack, never through a substituted reported version.
- 1.4 — restored the explicit work-package grouping with integer indices and one acceptance criterion added for the end-to-end ownership of the refusal, and removed the remaining implementation wording from assumptions, constraints, goals, risks and user stories.
- 1.5 — narrowed this task's declared end-to-end scope to the existing declared daemon end-to-end command with the existing service-lifecycle scenario, which is the start path this change actually touches on a compliant library; removed the refusal scenario from the declaration, the assumptions and the ownership statements, and reworded scope, non-goals, outcome, requirement WP3-R2, acceptance WP3-AC4, constraints, goals, user stories, external dependencies and risks so the refusal's real older-library end-to-end exercise and its single name belong elsewhere in the release only while every other requirement, assumption, risk and acceptance criterion stays unchanged.
- 1.6 — emitted the work packages as their own field with JSON integer indices so each package carries at most four acceptance criteria and every requirement and acceptance index appears exactly once, and removed the remaining tooling and environment wording from constraints, risks, assumptions and goals.
- 1.7 — gave every work package its title field.


## Summary

Implemented the SQLite minimum-version requirement and fixed the two review defects from the previous attempt.

This retry changed the guard placement:
- `src/forgel/entry.py` (`main`) no longer refuses a relayed invocation on the invoking client process's own SQLite library before the daemon path is examined. Exempt diagnostics (`version`, `doctor`) run locally on a non-compliant machine; flag-only invocations (`--help`, `--version`) are not refused because they touch no database.
- `src/forgel/entry.py` (`execute`) now applies the refusal only to non-exempt, non-flag commands, so `forgel --help` and `forgel --version` end successfully on an old library instead of failing with the SQLite refusal.
- `src/forgel/forwarding.py` (`forward`) removed the client-side early refusal and instead catches the refusal raised only when the local engine path actually attempts to open the ledger, so a client with an old local library can still relay to a remote daemon or an already-running compliant daemon, while a truly local non-compliant engine still returns the readable refusal envelope.

The rest of the task from the earlier attempt remains: shared numeric version comparison and refusal wording in `src/forgel/sqlite_requirement.py`, guards in `Ledger`, conversation connections, daemon start/loop and daemon request execution, the storage-library check in `forgel doctor` that skips opening the ledger while failing, and the installation requirements text in `docs/install.md` stating the 3.51.3 minimum and behaviour.

Tests added in `tests/test_sqlite_requirement.py` cover comparison boundaries, refusal wording, no-database guarantees, the identity report, flag-only invocations on an old library, a remote relay path reached before any local refusal, an already-running compliant daemon serving a client whose reported local library is old, and the doctor check on compliant and old libraries. The recorded command baseline fixture was updated for the new doctor check line.

Verified with the task test command: 21 tests passed, including `tests.test_sqlite_requirement`, `tests.test_doctor`, and the command-forwarding direct-baseline comparison; related `tests.test_cli_entry`, `tests.test_engine_version` and `tests.test_daemon_lifecycle` also passed (33 tests).

## Files Changed

This task's own work only; work another task recorded is not part of it.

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

## Commands

- `["python3", "-c", "import sqlite3; print(sqlite3.sqlite_version)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_doctor"]` → exit 0
- `["python3", "-c", "import sqlite3, tempfile, os, argparse, io; from contextlib import redirect_stdout; from unittest.mock import patch; from forgel.cli import cmd_doctor; t=tempfile.mkdtemp(); env={'FORGEL_MODEL_MODE':'off','FORGEL_MODEL_API_KEY':''}; o=io.StringIO();\nimport contextlib\nwith patch.dict(os.environ, env, clear=False), redirect_stdout(o):\n    code=cmd_doctor(argparse.Namespace(home=t))\nprint(repr(o.getvalue())); print('code', code)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sqlite_requirement", "tests.test_doctor"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_command_forwarding.CommandForwardingTest.test_every_operation_matches_the_recorded_direct_baseline"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli_entry", "tests.test_engine_version", "tests.test_daemon_lifecycle"]` → exit 0
- `["python3", "-m", "py_compile", "src/forgel/sqlite_requirement.py", "src/forgel/entry.py", "src/forgel/forwarding.py", "src/forgel/ledger.py", "src/forgel/conversation.py", "src/forgel/cli.py", "src/forgel/daemon.py", "tests/test_sqlite_requirement.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sqlite_requirement", "tests.test_doctor", "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline"]` → exit 0
- `["python3", "-c", "import sqlite3; print(sqlite3.sqlite_version)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sqlite_requirement"]` → exit 1
- `["python3", "-c", "from forgel import forwarding, cli, client; print(forwarding.should_forward(['status','--home','/tmp/x'])); print(forwarding.should_forward(['projects','--json','--home','/tmp/x'])); print(forwarding.should_forward(['doctor','--home','/tmp/x'])); print(forwarding.DIRECT_COMMANDS); print(client.CLIENT_COMMANDS)"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sqlite_requirement"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sqlite_requirement", "tests.test_doctor", "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_cli_entry", "tests.test_engine_version", "tests.test_daemon_lifecycle"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_sqlite_requirement", "tests.test_doctor", "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline"]` → exit 0

## Final Test Output

```
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.00018, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library", "type": "test_start"}
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_an_uncomparable_version_is_refused (0.000s)
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library
FORGEL_TEST_EVENT {"duration": 0.000483, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action", "type": "test_start"}
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_both_comparison_cases_hold_regardless_of_the_host_library (0.000s)
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action
FORGEL_TEST_EVENT {"duration": 4.4e-05, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components", "type": "test_start"}
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_the_refusal_names_the_version_the_minimum_and_the_action (0.000s)
running tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components
FORGEL_TEST_EVENT {"duration": 0.000157, "status": "passed", "test": "tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use", "type": "test_start"}
passed tests.test_sqlite_requirement.ComparisonBoundaryTest.test_versions_compare_by_numeric_release_components (0.000s)
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use (0.026s)
FORGEL_TEST_EVENT {"duration": 0.025595, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_a_compliant_library_passes_with_the_version_in_use", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database", "type": "test_start"}
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database (0.017s)
FORGEL_TEST_EVENT {"duration": 0.016822, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_an_old_library_fails_the_report_without_touching_a_database", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass", "type": "test_start"}
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass (0.047s)
FORGEL_TEST_EVENT {"duration": 0.046844, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_newer_versions_with_more_digits_pass", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library", "type": "test_start"}
running tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library
passed tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023297, "status": "passed", "test": "tests.test_sqlite_requirement.DoctorStorageLibraryCheckTest.test_the_report_runs_locally_on_an_old_library", "type": "test_finish"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out", "type": "test_start"}
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out (0.013s)
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists
FORGEL_TEST_EVENT {"duration": 0.013096, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_a_compliant_library_carries_the_operation_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists", "type": "test_start"}
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000441, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_an_old_library_refuses_work_before_any_database_exists", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_flag_only_invocations_stay_available_on_an_old_library", "type": "test_start"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_flag_only_invocations_stay_available_on_an_old_library
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_flag_only_invocations_stay_available_on_an_old_library (0.017s)
FORGEL_TEST_EVENT {"duration": 0.01657, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_flag_only_invocations_stay_available_on_an_old_library", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs", "type": "test_start"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008115, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_starting_the_background_service_is_refused_before_it_runs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library", "type": "test_start"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library (0.001s)
FORGEL_TEST_EVENT {"duration": 0.00083, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_identity_report_stays_available_on_an_old_library", "type": "test_finish"}
running tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database", "type": "test_start"}
passed tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000404, "status": "passed", "test": "tests.test_sqlite_requirement.EngineStartRefusalTest.test_the_ledger_refuses_to_create_or_open_a_database", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal", "type": "test_start"}
running tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal
passed tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal (0.001s)
running tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal
FORGEL_TEST_EVENT {"duration": 0.001369, "status": "passed", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_a_relayed_operation_surfaces_the_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal", "type": "test_start"}
passed tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal (0.015s)
running tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_remote_daemon_is_reached_before_any_local_refusal
FORGEL_TEST_EVENT {"duration": 0.015414, "status": "passed", "test": "tests.test_sqlite_requirement.RelayedOperationRefusalTest.test_the_invoking_command_surface_surfaces_the_same_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_remote_daemon_is_reached_before_any_local_refusal", "type": "test_start"}
passed tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_remote_daemon_is_reached_before_any_local_refusal (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012385, "status": "passed", "test": "tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_remote_daemon_is_reached_before_any_local_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_running_daemon_serves_a_client_with_an_old_local_library", "type": "test_start"}
running tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_running_daemon_serves_a_client_with_an_old_local_library
passed tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_running_daemon_serves_a_client_with_an_old_local_library (0.305s)
FORGEL_TEST_EVENT {"duration": 0.304947, "status": "passed", "test": "tests.test_sqlite_requirement.RelayingClientLibraryTest.test_a_running_daemon_serves_a_client_with_an_old_local_library", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation (0.144s)
FORGEL_TEST_EVENT {"duration": 0.143939, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_reports_a_configured_installation", "type": "test_finish"}
running tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_start"}
passed tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings (0.020s)
FORGEL_TEST_EVENT {"duration": 0.020279, "status": "passed", "test": "tests.test_doctor.DoctorTest.test_doctor_warns_without_model_and_ignores_former_bot_settings", "type": "test_finish"}
running tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_start"}
passed tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline (27.546s)
FORGEL_TEST_EVENT {"duration": 27.545594, "status": "passed", "test": "tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline", "type": "test_finish"}

----------------------------------------------------------------------
Ran 21 tests in 28.199s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 21, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: src/forgel/entry.py — Inspect the guard placement in entry.py for the flagged defects
- read_file: src/forgel/forwarding.py — Inspect the relay guard in forwarding.py
- search_files: sqlite_requirement @ src/forgel — Locate all SQLite guard sites
- search_files: ^def (forward|should_forward|execute|serve_loop) @ src/forgel/forwarding.py — Locate forward entry function
- read_file: src/forgel/sqlite_requirement.py — Review the shared helper
- read_file: src/forgel/forwarding.py — Inspect server-side execution guard
- read_file: src/forgel/forwarding.py — Inspect should_forward and dispatch logic
- read_file: src/forgel/forwarding.py — Inspect forward function guard
- search_files: entry\.execute|entry\.main|from \. import entry|import entry @ src/forgel — Find all callers of entry.execute
- search_files: EXEMPT_COMMANDS|refuse\(|UnsupportedSqliteError|sqlite_requirement @ tests/test_sqlite_requirement.py — Review current tests for expected behavior
- read_file: src/forgel/ledger.py — Check where Ledger guard runs relative to opening a database
- read_file: tests/test_sqlite_requirement.py — Review the current test suite for the guard behaviour
- read_file: src/forgel/forwarding.py — See how the daemon executes requests and uses entry.execute
- read_file: tests/test_sqlite_requirement.py — Read the rest of the sqlite requirement tests
- read_file: src/forgel/cli.py — Review the daemon command guard
- read_file: src/forgel/cli.py — Review the doctor storage-library check
- search_files: --version|version= @ src/forgel/cli.py — Check how the CLI handles --version and --help
- search_files: def _prepare_environment|def _verify_remote_daemon|def _verify_daemon @ src/forgel/forwarding.py — Confirm these helpers open no local database
- search_files: ^def main\(|^def maybe_dispatch @ src/forgel — Check dispatch for --help/--version
- read_file: src/forgel/forwarding.py — Check environment preparation touches no database
- read_file: src/forgel/cli.py — Check cli.main flag handling
- read_file: src/forgel/client.py — Check client dispatch handles flags
- search_files: settings_from_env|RemoteEndpoint|_verify_remote_daemon|FORGEL_REMOTE @ tests — Find existing remote forwarding tests to follow their mocking pattern
- search_files: def test_.*already|running daemon|recorded @ tests/test_command_forwarding.py — Find existing test patterns for an already-running daemon
- search_files: remote|REMOTE @ tests/test_command_forwarding.py — Check remote forwarding test patterns
- search_files: def forward|forwarding\.forward|_OperationChannel|RemoteEndpoint @ tests/test_daemon_remote_access.py — Find how tests relay through a remote daemon
- search_files: ADDRESS_VARIABLE|TOKEN_VARIABLE|def settings_from_env|class RemoteEndpoint @ src/forgel/remote_client.py — Learn remote client settings shape for a test
- search_files: FORGEL_REMOTE_ADDRESS|ADDRESS_VARIABLE|remote daemon @ tests — Find tests exercising forwarding to a remote daemon
- search_files: def test_|subprocess|Popen|ensure_daemon|run_daemon @ tests/test_daemon_lifecycle.py — See how tests run a real background daemon
- read_file: src/forgel/forwarding.py — Inspect relay exchange to design a focused test
- search_files: LocalEndpoint|_OperationChannel|daemon_http|run_server|DaemonRequestServer @ tests — Find lightweight daemon relay test harness
- read_file: tests/test_command_forwarding.py — Understand the in-process DaemonRequestServer test harness
- read_file: tests/test_daemon_lifecycle.py — See subprocess daemon helper for a real compliant daemon test
- read_file: src/forgel/remote_client.py — Check RemoteEndpoint fields for a test double
- edit_file: src/forgel/entry.py — Let relaying inspect the daemon path first and keep flag-only invocations available
- edit_file: src/forgel/forwarding.py — Refuse only when the local engine path actually opens a local database
- run: ['python3', '-c', 'import sqlite3; print(sqlite3.sqlite_version)'] — Confirm the host library is compliant for the real daemon test
- bash: grep -n "test_an_old_library\|test_the_invoking\|class Relayed\|class EngineStart\|class Doctor" -n tests/test_sqlite_requirement.py — Locate insertion points in the test file
- edit_file: tests/test_sqlite_requirement.py — Import the helpers needed for the new client-path tests
- edit_file: tests/test_sqlite_requirement.py — Cover flag-only invocations that read no database
- edit_file: tests/test_sqlite_requirement.py — Prove a relaying client with an older local library still reaches a remote or running compliant daemon
- run: ['python3', '-m', 'unittest', 'tests.test_sqlite_requirement'] — Run the SQLite requirement tests including the new client-path cases
- search_files: doctor @ tests/test_command_forwarding.py — Check whether doctor is a forwarded operation in the baseline
- search_files: def _operation_names|DIRECT_COMMANDS|doctor @ src/forgel/cli.py — Find how operation names are listed and whether doctor is forwarded
- search_files: doctor @ tests/fixtures/daemon_command_baseline.json — Check baseline entries for doctor
- run: ['python3', '-c', "from forgel import forwarding, cli, client; print(forwarding.should_forward(['status','--home','/tmp/x'])); print(forwarding.should_forward(['projects','--json','--home','/tmp/x'])); print(forwarding.should_forward(['doctor','--home','/tmp/x'])); print(forwarding.DIRECT_COMMANDS); print(client.CLIENT_COMMANDS)"] — Check which commands are forwarded to the daemon
- edit_file: src/forgel/entry.py — Run the exempt diagnostics locally on an old library while keeping relayed commands on the daemon path
- edit_file: tests/test_sqlite_requirement.py — Use a forwarded operation for the remote relay test
- edit_file: tests/test_sqlite_requirement.py — Use an operation that succeeds without a selected project
- run: ['python3', '-m', 'unittest', 'tests.test_sqlite_requirement'] — Re-run the SQLite requirement tests after fixes
- run: ['python3', '-m', 'unittest', 'tests.test_sqlite_requirement', 'tests.test_doctor', 'tests.test_command_forwarding.ForwardingEntryTest.test_every_operation_matches_the_recorded_direct_baseline'] — Run the task test command after the fixes
- run: ['python3', '-m', 'unittest', 'tests.test_cli_entry', 'tests.test_engine_version', 'tests.test_daemon_lifecycle'] — Check related entry and daemon lifecycle behaviour is intact
