# Release 20261226213425843299_forgel-code-in-its-existing-repository-code-stop

- Project: `forgel-1d2bf685`
- Request: Forgel Code rewritten on the Python SDK for the HTTP REST daemon API
- Class: minor
- Status: partial
- Finalized: 2026-12-27T13:15:25+00:00

## Repositories

| Repository | Preset | Base | Version | Tag | Commit | GitHub release | Detail |
|---|---|---|---|---|---|---|---|
| `code` | python | 0.13.0 | 0.14.0 | v0.14.0 | ff0f346b55ef5c501e448a2d781a8a2c44ad029f | https://github.com/forgel-dev/code/releases/tag/v0.14.0 | — |
| `main` | python | 0.21.0 | 0.22.0 | v0.22.0 | 302be26a17544d406c26ff91f9e673b1ba8f43a9 | — | tag created; push failed: tag push failed: remote: error: Trace: 6ac77b68fe11459a5bc668fd8b9f1d643dcde0c6d85e2238814694de0af07fda        
remote: error: See https://gh.io/lfs for more information.        
remote: error: File docs/program/agent/20261226223742_prove-the-installed-client-on-the-sdk-pa.transcript.jsonl is 136.11 MB; this exceeds GitHub's file size limit of 100.00 MB        
remote: error: GH001: Large files detected. You may want to try Git Large File Storage - https://git-lfs.github.com.        
remote: pre-receive hook declined
To github.com:forgel-dev/forgel.git
 ! [remote rejected]   v0.22.0 -> v0.22.0 (pre-receive hook declined)
error: не удалось отправить некоторые ссылки в «github.com:forgel-dev/forgel.git» |

## Release audit

- Verdict: pass
- Summary: Audited release 20261226213425843299 ("Forgel Code rewritten on the Python SDK for the HTTP REST daemon API", code 0.14.0 / main 0.22.0). No bounded scope was recorded, so the whole recorded owner request (owner message of 2026-12-26, page 108: Forgel Code stops calling the engine CLI as a subprocess and parsing its output, performs every client operation through the Python SDK over the daemon HTTP REST API with unchanged user-visible behaviour, can additionally reach a remote daemon by explicit address and access token, ships the SDK in its installer, the SDK does not pull in the engine and the engine CLI stays the engine's own interface, unit tests and the real-terminal e2e updated to prove the same behaviour) is the scope. Every item of that request is delivered by a reviewed task of this release (tasks 0-6) and is backed by present evidence. The change set under this round is the rework that followed the previous audit: the client's remote connection is now re-dialled after a lost connection and always established anew (code: forgel_code/daemon.py, tests/test_remote_target.py with a real loopback TLS daemon outage and return, certificate gaining the 127.0.0.1 IP subject alternative name), and the real-terminal run now owns and waits for every terminal and display a scenario opened, adds the remote_daemon scenario (real daemon with owner-enabled network access, owner-created access token, real TLS-terminating reverse proxy, installed client on a real terminal; missing address/token, wrong token, revoked token, secret never on screen or in any observation), and judges the engine invocations per scenario (main: tests/e2e/run_client_terminal_e2e.py, tests/e2e/terminal_driver.py, environment.yaml, tests/e2e/README.md, tests/test_client_terminal_remote.py, tests/test_supervisor_routing.py). All commands of this audit exited 0: unit:1 (metaharness, 2682 tests OK), unit:2 (code, 1219 tests OK, 0 skipped), unit:3 (sdk, 136 tests OK); e2e:1, e2e:2, e2e:3, e2e:4, e2e:5 (51 passed), e2e:6 (47 of 47 real-terminal scenarios PASS, question_typed included, remote_daemon PASS, every scenario reported and its displays gone, 717.8s of the 1800s budget), e2e:7 (32 passed) and e2e:8 (14 passed) all green. The previous round's FAILED/PARTIAL claims for output:e2e:6 (question_typed could not start its display) are superseded by this run and are corrected in the coverage below. No requirement is missing from the matrix, no ambiguity of this request is left to a planner assumption (the one ambiguity of this release - whether the client may still run the engine binary - has the recorded owner answer q-24b0d1eda298, followed by the delivered client), and no product decision is contradicted. One non-blocking process observation about a repository ignore rule is reported; nothing blocks publication. Roadmap-only work (the future Telegram bot release) is out of scope and is neither reported nor listed.
- Findings:
- [minor] [process_defect] main: The change set adds the ignore rule `/docs/program/command-output/` to .gitignore, a repository file no task of this release records in its change set. — Keep the rule: it is control-artifact hygiene for the runtime's own kept command output (the same class of process-owned record as the internal alpha version commits), it contradicts no recorded owner decision and breaks nothing, so no task is needed for it.
- Gate decision: agree
- Gate reason: The pass verdict is consistent with the recorded evidence: every required unit and e2e check exited 0 with green summaries, no blocking finding is recorded, and the coverage matrix rests on recorded runs, diffs and task reviews that match this evidence.
- Gate retained findings:
  - [1] The change set adds the ignore rule `/docs/program/command-output/` to .gitignore, a repository file no task of this release records in its change set. — The recorded diff does add the ignore rule to .gitignore in the main repository, and the release record contains no task change set attributing that file; the auditor's recommendation to keep it with no task follows the project rule that an artifact's .gitignore rule is committed, and the finding is non-blocking with action none, so it does not affect publication.
- Gate rejected findings:
- none
- Gate errors named on a re-ask:
- none

## Final versioning

- Versions finalized: True
- Internal alpha versions replaced by the final version:
- `code:forgel_code/__init__.py`: 0.14.0-alpha.7 -> 0.14.0
- `main:pyproject.toml`: 0.22.0-alpha.4 -> 0.22.0
