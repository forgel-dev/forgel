# Task Review: Deliver the documented versioned daemon API contract and serve every client operation through it

- Task: `20261219004119_deliver-the-documented-versioned-daemon-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-21T13:22:35+00:00

## Summary

The attributed change delivers a standalone, versioned daemon API contract (docs/daemon-api.md) and serves every client operation as a structured request/resolution loop over the daemon socket, backed by daemon_api.py (versioning, operation schemas, request validation, structured result and error frames), forwarding.py (endpoint derivation with standard and alternate locations, per-endpoint user-privacy check, auto-start when no daemon answers, structured framing), client_cli.py and daemon.py integration plus preemption.py step-boundary handling. The document's endpoint rule (daemon.sock in the engine home; forgel-<sha256-prefix>.sock in the operating environment's temporary directory; the trust definition based on owner and permissions) matches the implementation exactly, is deterministic and environment-neutral, and contains no platform-specific path, length or limit detail. The contract defines operations, parameters, results, stable error codes, the place of questions/answers and of in-flight interruption, protocol versioning and incompatibility reporting, and the life-cycle exception, so a client author can implement from the text alone. Existing behaviour is preserved rather than re-shaped beyond request/response framing; the owner-message take-up boundary and question/answer tests remain present and pass, no test was removed, and the QA and task test runs are green.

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

## Requirements

- FR-1 Contract document defines operations, results, errors, the place of questions and answers and of interruption, and protocol versioning.: pass — docs/daemon-api.md defines the endpoint, transport, request/result/input frames, the result envelope, the stable error code table, every operation with its parameters and result fields, the need_stdin/answer path, the interrupt operation and the api_version compatibility rules including version_mismatch reporting.
- FR-2 Document is standalone and states stable contract and behaviour only, with no volatile implementation or environment detail.: pass — The text names frames, fields, error codes and version numbers only; it carries no internal structure, timings, runtime bounds, test durations or local environment specifics. Judged by reading the document, not by any automated documentation test (none was added).
- FR-3 Document states the complete, deterministic, environment-neutral rule for locating the endpoint, including the alternate case, with no platform-specific path, length or limit detail.: pass — The rule defines the standard socket inside the engine home and the alternate forgel-<digest>.sock in the operating environment's temporary directory, the digest derivation from the resolved engine home path, the privacy definition, and a numbered deterministic inspection order; the earlier platform socket-address-limit wording is gone and the text speaks of the environment's temporary directory.
- FR-4 Following the documented rule alone connects to a running daemon in every supported configuration; the daemon's endpoint behaviour matches the document.: pass — forwarding.standard_socket_path/alternate_socket_path compute daemon.sock and tempdir/forgel-<sha256[:24]>.sock from the resolved home path, endpoint_trust applies exactly the documented owner-and-permissions test, and socket_path prefers the standard endpoint with the alternate fallback used only when no standard socket exists. The declared daemon-surface e2e endpoint scenario and the repository tests pass.
- FR-5 Every client operation is served by the running daemon as a structured request returning a structured result or an identifying structured error.: pass — daemon_api.py validates version, type, operation, params and context and returns structured result or error frames with stable codes; forwarding serves the operations on the daemon's main thread. The e2e contract_errors and protocol_version scenarios and tests/test_daemon_api.py cover the failure envelopes.
- FR-6 The operation set covers the interactions current clients have, so no client capability is lost and client-visible outcomes are unchanged.: pass — The contract enumerates say, projects, session, use, history, tasks, active, project-for, questions, answer, interrupt, status, task, plan, pause, resume and the stream subscription; tests/test_command_forwarding.py compares forwarded outcomes field-by-field against the recorded baseline and passes.
- FR-7 Start, stop and status stay direct command-line operations while every client operation goes through the daemon.: pass — forwarding.DIRECT_COMMANDS keeps daemon (start/stop/status), version, cost and the long-lived interactive surfaces direct; client commands are forwarded through the daemon loop. Tests and the daemon-lifecycle e2e scenario assert this.
- FR-8 A client operation invoked while no daemon runs starts a daemon and completes through it.: pass — The contract states the rule and the client path starts a daemon when no endpoint accepts a connection, then connects to the endpoint the daemon listens on; covered by tests/test_daemon_api.py and the daemon-surface e2e.
- FR-9 Incompatible protocol versions are reported clearly.: pass — version_mismatch carries client_version and supported_versions and a message stating the daemon and client API versions do not match; the client reports the same when a reply names an unsupported version. Exercised in unit tests and the protocol_version e2e scenario.
- FR-10 Already-existing capabilities keep their behaviour and are served through the structured contract, including the question-and-answer loop and its decision input and the user-message take-up boundary.: pass — The contract carries need_stdin/stdin/stdin_eof for the answer input and an interrupt operation for existing step-level interruption; preemption.py preserves the step-boundary take-up of owner messages. tests/test_owner_message_interruption.py and the question/answer tests remain present and pass.
- FR-11 Preserving those capabilities means no behavioural change, no removal or weakening, and no new streaming, question-and-answer or interruption feature delivered here.: pass — The change moves request and response shaping to the contract and leaves the underlying handlers intact; no test was removed and the QA and task test gates pass. New stream, question-answer and interruption features remain the subject of the sibling tasks that extend this contract.
- AC-1..AC-3 Contract document review checks (completeness, standalone stable text, endpoint rule).: pass — Verified by reading docs/daemon-api.md; no automated check reads the document.
- AC-4..AC-11 Running-product and repository-test checks (endpoint rule, structured results and errors, life cycle, auto-start, version incompatibility, unchanged existing capabilities).: pass — The declared daemon-surface end-to-end run (tests/e2e/run_daemon_api_e2e.py, declared in environment.yaml) and the repository tests pass per the QA verdict and the task test command; no skipped end-to-end check and no weakened test.

## Blocking

- none

## Test Removals

- none


