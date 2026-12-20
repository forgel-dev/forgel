# Task Review: Deliver the documented versioned daemon API contract and serve every client operation through it

- Task: `20261219004119_deliver-the-documented-versioned-daemon-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-20T05:23:36+00:00

## Summary

The change delivers a standalone documented daemon API contract (docs/daemon-api.md) with a deterministic, environment-neutral endpoint rule (standard socket in the engine home, alternate socket named from a SHA-256 digest of the resolved engine home in the temporary directory), a versioned envelope, structured results and errors, and the base client operations. A new daemon API module and forwarding layer serve every client operation as a structured request handled on the daemon's main loop, keep start/stop/status as direct CLI operations, auto-start a daemon when none is running, reject incompatible or missing protocol versions with a clear structured version-mismatch error, and keep the existing question-and-answer decision input and step-level owner-message interruption working (preemption module and its tests are present, no test was removed). Repository and QA checks pass; no unrelated, temporary, debug or generated files are in the attributed change and no documentation-reading test was added.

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

## Requirements

- FR-1 Contract document defines operations, results, errors, place of questions/answers and interruption, and protocol versioning: pass — docs/daemon-api.md defines the request/result frames, the result envelope, a stable error-code table, the need_stdin/input frames for questions and answers, interruption via pause/resume and the say boundary, and an integer api_version with mismatch handling.
- FR-2 Contract document is standalone and states stable contract and behaviour only: pass — The document is self-contained (endpoint, framing, version, operations, parameters, result fields, errors) and carries no volatile internals such as timings, limits or local paths; the earlier platform-specific address-limit wording was replaced by the stable two-endpoint rule.
- FR-3 Contract states the complete deterministic endpoint rule for standard and alternate cases in environment-neutral terms: pass — Both endpoints and the three-step deterministic resolution rule (standard usable, else alternate, else start a daemon) are stated without platform-specific path, length or limit detail; the digest is defined over the resolved engine home path.
- FR-4 Client following the documented rule connects in every supported configuration and daemon behaviour matches: pass — forwarding.py implements standard/alternate socket derivation exactly as documented (resolved home, SHA-256 first 24 hex chars in the temp directory) and the tests open real daemon endpoints through that rule.
- FR-5 Every client operation is served by the daemon as a structured request returning a structured result or error: pass — The daemon serves the base client operations (say, projects, session, use, history, tasks, active, project-for, questions, answer, status, task, plan, pause, resume) through one validated request frame and answers with a result frame plus structured error codes; rejected requests leave the daemon running.
- FR-6 Operations cover current client interactions with no capability lost and unchanged client-visible outcomes: pass — The contract's operation set covers the client-facing commands, and tests/test_command_forwarding.py compares forwarded outcomes field by field against the recorded pre-change baseline.
- FR-7 Start, stop and status stay direct CLI operations while client operations go through the daemon: pass — forwarding.py keeps the daemon lifecycle commands direct and the daemon lifecycle is explicitly outside the contract; every other client operation is handed to the daemon.
- FR-8 A client operation with no daemon running starts one and completes through it: pass — The documented rule and the forwarding layer start a daemon when neither endpoint accepts a connection, and reuse a running daemon otherwise; covered in tests/test_daemon_api.py.
- FR-9 Incompatible protocol versions are reported clearly: pass — A missing or unsupported api_version is rejected with the structured version_mismatch error naming client_version, supported_versions and an explicit mismatch message; the client also refuses replies whose version it does not support.
- FR-10 Already-existing capabilities keep their behaviour and are served through the structured contract: pass — The question-and-answer decision input, session/project state, task/project/release reads, cancellation, and the step-level owner-message boundary are preserved; the preemption module and tests/test_owner_message_interruption.py are present and unchanged in intent.
- FR-11 No behavioural change beyond request/response shaping; no new streaming, Q&A or interruption feature: pass — The added surfaces are the structured request envelope, input frames for the already-existing proposal decision, and version/error reporting; no new streaming, question flow or interruption feature is introduced, and the command parity baseline is retained.

## Blocking

- none

## Test Removals

- none


