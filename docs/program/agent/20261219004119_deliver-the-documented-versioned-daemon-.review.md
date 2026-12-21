# Task Review: Deliver the documented versioned daemon API contract and serve every client operation through it

- Task: `20261219004119_deliver-the-documented-versioned-daemon-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T00:17:01+00:00

## Summary

The attributed change delivers a standalone, versioned daemon API contract (docs/daemon-api.md) together with its implementation (daemon_api.py, forwarding.py, client_cli.py, daemon.py, preemption.py) and unit coverage (test_daemon_api.py, test_command_forwarding.py, test_owner_message_interruption.py). The contract defines the endpoint rule in complete, deterministic, environment-neutral terms (standard socket in the engine home, alternate socket derived from the SHA-256 of the resolved engine-home path in the temporary directory, with the client's connect/start sequence), the frame formats, version 1 compatibility with a clear structured version_mismatch report, the structured error codes, and every base client operation with parameters, result fields and the place of questions/answers, interruption and the event stream. The documented endpoint rule matches the implementation in forwarding.py, every client operation reachable today is served through the structured request/result path, life-cycle operations (start, stop, status) remain direct, and auto-start when no daemon runs is implemented and covered. Existing capabilities (say with progress and proposal decision input, sessions/projects, tasks, questions/answers, cancel, step-boundary uptake of owner messages) are preserved and only reshaped into the contract. Documentation is text with no volatile implementation or environment detail (no platform length limits, no internal structure or timings) and no test that reads the documentation file was added. QA passed with the declared daemon-surface end-to-end run and the repository tests; no test removal or weakened assertion was found.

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

- Contract document defines operations, results, errors, the place of questions and answers and of interruption, and protocol versioning, sufficient to implement a client from the document alone.: pass — docs/daemon-api.md names the endpoint, transport, compatibility version, request/reply/input frames, result envelope, every structured error code, each base operation with its parameters and result fields, the input-frame handling of proposed changes, the request_id-based interruption and the live event stream; it is self-contained and cross-references nothing from engine code.
- The contract states the stable contract and behaviour only, with no volatile implementation or environment detail.: pass — The document describes stable interfaces (filenames, digest derivation, frames, defaults, error codes) and user-visible behaviour; it carries no timings, runtime bounds, internal structure, test durations or platform-specific path/length limits.
- The contract states the exact endpoint-location rule for the standard and alternate case in stable, environment-neutral terms, with no platform-specific path, length or limit detail.: pass — The rule is explicit: standard socket `daemon.sock` in the engine home when directly bindable, otherwise `forgel-<digest>.sock` in the environment's temporary directory with a 24-hex-character SHA-256 prefix of the resolved engine-home path; the client tries the standard endpoint, then the alternate, then starts a daemon. No platform length constant or concrete OS path appears.
- The daemon's actual endpoint behaviour matches the documented rule everywhere the endpoint is offered, and a client following only the rule connects in every supported configuration.: pass — forwarding.standard_socket_path/alternate_socket_path implement exactly the documented derivation (resolved home, sha256 hexdigest[:24] under tempfile.gettempdir()), and the declared daemon-surface e2e run (QA pass) exercises the client built from the contract alone against a real daemon, including the alternate endpoint configuration.
- Every client operation reachable today is served by the running daemon as a structured request returning a structured result or a structured error describing the failure.: pass — daemon_api.py declares the client operations and their typed parameters; forwarding.py validates requests and returns structured result frames with stable error codes (malformed_request, unsupported_operation, invalid_params, operation_failed, internal_error), and rejected requests do not disturb the daemon. Covered by test_daemon_api.py and the declared e2e run.
- The operation set covers current client interactions so no client capability is lost and each operation's client-visible outcome is unchanged.: pass — test_command_forwarding.py compares each forwarded probe's outcome field by field against the recorded direct baseline (tests/fixtures/daemon_command_baseline.json); the JSON envelope and human-readable output are preserved.
- Starting, stopping and checking the daemon status remain direct command-line operations while every client operation goes through the daemon.: pass — forwarding.DIRECT_COMMANDS keeps `daemon`, and the contract explicitly excludes the daemon life cycle; the baseline probes for daemon status/stop confirm they stay direct and never start a daemon, while client operations are forwarded as structured requests.
- A client operation invoked while no daemon is running starts a daemon and completes through it; an already running daemon serves the operation.: pass — Implemented in the connect/ensure path and documented as step 3 of the endpoint rule; covered by the repository tests and the declared daemon-surface e2e run reported as passing by QA.
- An incompatible protocol version is reported to the client as a clear version mismatch instead of an obscure failure.: pass — daemon_api rejects missing or unsupported api_version with code `version_mismatch`, carrying client_version and supported_versions with an explicit mismatch message; the contract documents the same behaviour for replies, and the e2e scenario `protocol_version` exercises it.
- Already-existing capabilities (question-and-answer decision input, session/project state, reading tasks/projects/releases, cancelling work, the boundary at which a user message is taken up) keep their behaviour and are served through the structured contract.: pass — The questions/answer, session/use/projects/tasks/status/task(cancel) operations are contract operations; the say operation keeps the proposal-decision input over stdin frames; preemption.py only reroutes the existing step-boundary message uptake through the structured request server, so no capability is removed, weakened or re-split.
- Preservation means no behavioural change beyond moving request/response shaping into the contract; no new streaming, Q&A or interruption feature is delivered by this task, and existing tests remain unweakened.: pass — The visible attributed work narrows to request/response shaping and serving; event-stream, question and interruption additions present in the shared files come from the release's other tasks and are not this change's contribution. No test was removed, and test_owner_message_interruption.py exercises the unchanged step-boundary behaviour through the contract.

## Blocking

- none

## Test Removals

- none


