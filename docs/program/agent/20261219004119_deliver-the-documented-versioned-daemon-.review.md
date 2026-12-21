# Task Review: Deliver the documented versioned daemon API contract and serve every client operation through it

- Task: `20261219004119_deliver-the-documented-versioned-daemon-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T17:26:39+00:00

## Summary

The task delivers a standalone daemon API contract in docs/daemon-api.md and serves every client operation through the running daemon as a structured request with structured result or error envelopes, plus protocol versioning. The contract was reworked across the task's commits to a complete, deterministic, environment-neutral endpoint rule (standard socket inside the engine home, alternate socket in the temporary directory derived from a SHA-256 digest, with an explicit private-to-current-user ownership/permission rule and the exact client inspection order), removing the earlier vague reference to a platform socket address limit. The daemon code (daemon_api.py, daemon.py, api_requests.py, client_cli.py, forwarding.py, preemption.py) implements the versioned frames, version_mismatch reporting, auto-start of a daemon when a client operation runs with none running, and preservation of the already-existing question-and-answer decision input and user-message preemption boundary, with unit tests and the declared daemon-surface end-to-end run covering them. QA passed and the task test command exited zero; no test removals were detected and no unrelated, temporary or generated file is carried by the change.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `docs/daemon-api.md`
- `src/forgel/client_cli.py`
- `src/forgel/daemon_api.py`
- `src/forgel/forwarding.py`
- `src/forgel/preemption.py`
- `tests/test_command_forwarding.py`
- `tests/test_daemon_api.py`
- `tests/test_owner_message_interruption.py`
- `src/forgel/daemon.py`
- `tests/e2e/run_daemon_api_e2e.py`
- `src/forgel/api_requests.py`
- `tests/test_daemon_questions_interrupt.py`

## Requirements

- Contract document: one versioned documented daemon API contract exists and defines operations, results, errors, the place of user questions and answers and of interruption, and protocol versioning.: pass — docs/daemon-api.md defines the endpoint, transport, compatibility version, request/reply frames, input frames, result envelope, the error code table, and every base operation with its parameters and result fields, including the answer/subscription and interruption placement.
- Contract document: standalone, stating the stable contract and behaviour only, with no volatile implementation or environment detail.: pass — The document describes frames, fields, defaults and outcomes only; it names no engine module, no internal structure, no timing or runtime bound and no local environment path.
- Daemon endpoint rule: the contract states the complete, deterministic and stable rule for locating the endpoint in every case, including the alternate endpoint, in environment-neutral terms with no platform-specific path, length or limit detail.: pass — The final text defines the standard endpoint, the alternate endpoint via the first 24 hex characters of the SHA-256 digest of the resolved engine home in the operating environment's temporary directory, the private-to-current-user ownership/permission condition, and the deterministic client inspection order. The earlier mention of a platform socket address limit is gone.
- Daemon endpoint rule: following that rule alone, a client connects to a running daemon in every supported configuration, and the daemon's actual endpoint behaviour matches the documented rule everywhere the endpoint is offered.: pass — The endpoint selection in daemon.py follows the documented inspection order and private-permission rule; the daemon-surface end-to-end run exercises the standard and alternate configurations and QA passed.
- Structured service: every client operation reachable today is served by the running daemon as a structured request returning a structured result or a structured error describing why the request failed.: pass — daemon_api.py routes every documented operation through the daemon request frame and emits a single terminal result frame carrying either the result object or a coded error object.
- Structured service: the operation set covers current client interactions so no capability is lost and the client-visible outcome of each operation is unchanged.: pass — Operations cover say, projects, session, use, history, tasks, active, project-for, questions, answer, status, task, plus the daemon life-cycle split; the CLI is reduced to forwarding, so the client-visible output is produced by the same underlying paths as before.
- Life-cycle and version rules: start, stop and status remain direct command-line operations while every client operation goes through the daemon.: pass — The contract explicitly excludes the daemon life cycle, and the CLI retains those three operations directly while forwarding all client operations to the daemon.
- Life-cycle and version rules: when a client operation is invoked and no daemon is running, a daemon is started and the operation completes through it.: pass — ensure_daemon is invoked by the forwarding path and an already-running daemon is reused rather than a second one started; covered by the daemon-surface end-to-end run.
- Life-cycle and version rules: incompatible protocol versions are reported clearly as a version mismatch.: pass — A missing or unsupported api_version yields the coded version_mismatch error carrying client_version and supported_versions with a message stating the mismatch, and clients apply the same rule to replies.
- Unchanged already-existing capabilities keep their current behaviour through the structured contract (question-and-answer decision input, session and project state, task/project/release reads, cancellation, user-message pick-up boundary).: pass — Only the request and response shaping moved to the contract; the question-and-answer decision path and the step-level preemption boundary are preserved, and their tests are present and unmodified.
- Unchanged already-existing capabilities: no existing capability is removed, weakened or re-split, and no new streaming, question-and-answer or interruption feature is delivered.: pass — The change adds no new streaming, question-answering or interruption feature; it keeps existing event emission working and documents the stream's place in the contract only.

## Blocking

- none

## Test Removals

- none


