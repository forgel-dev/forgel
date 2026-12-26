# Release 20261226135117613730_a-thin-client-library-in-a-separate-new-public-p

- Project: `forgel-1d2bf685`
- Request: Python SDK for the HTTP REST daemon API in its own new public repository
- Class: minor
- Status: released
- Finalized: 2026-12-26T21:29:34+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `sdk` | python | — | 0.1.0 | v0.1.0 | 6a45c5cbc72445145ba9fdd5fbf24eaa849b97ec | https://github.com/forgel-dev/sdk/releases/tag/v0.1.0 | — |
| `main` | python | 0.20.0 | 0.21.0 | v0.21.0 | 65b99960891e2bca5906d15d6438c004d04cde8c | https://github.com/forgel-dev/forgel/releases/tag/v0.21.0 | — |

## Release audit

- Verdict: pass
- Summary: The audited release is the Python SDK for the HTTP REST daemon API in its own new public repository. Its bounded scope is the owner's SDK release request only; the roadmap records the Forgel Code rewrite on the SDK and the new Telegram bot as later releases, and they were kept out of the findings and the coverage matrix.

The release record lists nine tasks (indices 0-8), all of them done with QA pass and an independent review pass (task 1 is a review-only documentation task, so its QA is skipped by design). Tasks 0, 1, 2, 3, 4, 6 and 7 deliver the SDK in the sdk repository; task 5 delivers the declared real-daemon end-to-end proof and the SDK mount in the engine repository main; task 8, also in main, keeps the engine unit suite green and cleanly exiting. Every file in both repository diffs is accounted for: the sdk files by tasks 0-4, 6, 7, the engine e2e and mount files by task 5, the engine resource-lifetime changes by task 8, and the internal alpha version in pyproject.toml by the process-owned version step.

Delivery against the owner's request: sdk holds a thin, standard-library-only package (sdk) with no engine dependency and no engine command-line intermediary, which connects to a same-machine daemon with no token configured, connects to a remote daemon by explicit https address and owner token over a certificate-verified channel, invokes every operation of the published contract (17 operations; the real-daemon run reports none missing) returning structured results and structured errors, streams a running operation's partial output, streams the daemon's live work-event feed with automatic reconnection to a fresh subscription and a fresh snapshot, reads and answers owner questions (single choice, multi-select, own text, decline, and answer input to a running request), interrupts an in-flight request, and reports a clear protocol-version incompatibility naming both sides. Packaging, README and tests are delivered.

Evidence that the release is green now: the audit's unit runs exited 0 — sdk output:unit:3 (136 tests in 17.148s, OK, 0 failed, 0 skipped, including test_connection, test_operations, test_streaming, test_owner_conversation, test_work_events and test_packaging with the offline-install InstalledPackageTests), engine output:unit:1 (Ran 2647 tests in 1109.877s, OK, 0 failed, 0 skipped) and the sibling code repository output:unit:2 (Ran 1159 tests, OK). All eight declared e2e commands exited 0; the new declared scenario sdk_real_daemon in output:e2e:7 ran twice in reversed order with identical facts, driving the real daemon and a real TLS-terminating proxy through the real SDK repository from a separate client program (engine modules absent, no substitute). Task 8's two guards in tests/test_suite_resources.py ran and passed, and the full engine run ended by itself.

The coverage matrix in the record was stale: its packaging row still claimed a red sdk suite (exit 1, five packaging failures), its documentation row still claimed the README installation section was wrong, and its tests row still claimed both the sdk and the engine unit suites were red. Those were audit round 1 claims. The current runs show the packaging failure fixed (the version is now normalised to PEP 440 by sdk/_version.py and _build_backend.py, a wheel/sdist version test was added, and the install tests were kept and strengthened, not weakened) and the README rewritten with a corrected installation section and first-use steps, re-reviewed with a pass. Task 8 was missing from the matrix entirely. The matrix has been corrected and now carries task 8's acceptance criteria and evidence.

No finding remains: no unresolved owner question or declined answer exists in the recorded questions, no recorded product decision contradicts the owner's real conversation, another decision or the delivered behaviour, and no cross-repository contract, security, migration or evidence defect was found.
- Findings:
- none
- Gate decision: agree
- Gate reason: The pass verdict is consistent with the recorded evidence: every required unit and e2e check exited 0, all nine tasks are done with QA and review passing (task 1 review-only, QA skipped per the documentation rule), and the audit's coverage rows map each owner requirement to acceptance evidence actually present in the record and outputs.
- Gate retained findings:
- none
- Gate rejected findings:
- none
- Gate errors named on a re-ask:
- Return 1 (returned pass): The pass is structurally fine, but the result misstates the release task set and its only finding is contradicted by a recorded task that owns exactly the engine work it calls unattributed.
  - Summary misstates the task set and repo ownership: the release record lists nine tasks (indices 0-8), not eight. Task 8 is `20261226172151_keep-the-engine-unit-suite-green-and-cle`, repo_id `main`, status `done`, qa `pass`, review `pass`. So 'All eight release tasks (indices 0-7)' and 'task 5 ... the only main-repo task' are both wrong.
  - The sole finding (process_defect/minor) is unsupported. It claims the main-repo engine resource-lifetime changes are accounted for by no task, but task 8's recorded `files_changed` are exactly src/forgel/conversation.py, src/forgel/daemon_claim.py, src/forgel/event_stream.py, src/forgel/forwarding.py, src/forgel/ledger.py, src/forgel/storage.py, tests/test_model.py, tests/test_storage_sessions.py, tests/test_suite_resources.py, tests/test_watchdog.py, and its review summary (status pass) describes exactly those changes (conversation store owns and closes its store, storage tracks and closes connections including ended threads, write-log maintainer ends with the last store, event-stream sender and HTTP accept loop woken and joined on close, in-flight sockets closed). Its acceptance criteria already require bounded open files/connections, no surviving background work and the run ending by itself, with tests/test_suite_resources.py guarding both properties.
  - The finding's proposed action would create duplicate work: its `action: new_task` and the proposed request/acceptance repeat task 8's already-delivered and passed requirements and acceptance criteria. Remove the finding, or replace it only if you can name specific changed files outside task 8's recorded change set and the evidence for that.
  - The coverage matrix omits task 8 entirely: no row covers its requirement/acceptance criteria (full engine unit suite green, bounded open files and connections with no growth, process exits by itself after the last test, nothing removed/skipped/weakened, checks that fail on regression), and the 'Tests covering every capability ... including running against a real daemon' row lists tasks [0,2,3,4,6,7,5] without task 8. Add that task's acceptance criteria with the recorded evidence you already cite elsewhere (output:unit:1 exit 0, 'Ran 2647 tests ... OK', 0 failed/0 skipped; task 8 QA pass and review pass; tests/test_suite_resources.py in its recorded test output).

## Final versioning

- Versions finalized: True
- Internal alpha versions replaced by the final version:
- `main:pyproject.toml`: 0.21.0-alpha.2 -> 0.21.0
- `sdk:sdk/__init__.py`: 0.1.0-alpha.9 -> 0.1.0
