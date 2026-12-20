# Task Review: Deliver the documented, versioned daemon API contract and serve all client operations through it

- Task: `20261220111927_deliver-the-documented-versioned-daemon-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-20T11:44:54+00:00

## Summary

The attributed work hardens the versioned daemon API contract in `src/forgel/daemon_api.py`: protocol versions are now validated as true integers (so `1.0` and booleans are no longer accepted as version 1), the client-side version check of incoming frames uses the same rule, and a `params` value that is not an object is reported as the documented malformed-request category instead of the invalid-parameter category. The accompanying tests exercise these rules against a real running daemon and against a stub daemon replying with an unsupported version, and they confirm the daemon keeps serving after a rejection. The repository state contains the standalone contract document, the contract module implementing every base client operation, the versioned request/result frames, the error categories and the client-side mismatch reporting, plus the tests, so the task's requirements are met. No test was removed, no documentation-reading test was added, and no unrelated or temporary file is part of the change.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `src/forgel/daemon_api.py`
- `tests/test_daemon_api.py`

## Requirements

- FR-1 / AC-1: The engine publishes a standalone documented daemon API contract covering how a client reaches the daemon, every client operation with its parameters and result, every structured failure category, the live event stream, questions and answers, interruption and the protocol version.: pass — docs/daemon-api.md is present as the standalone contract (endpoint selection rule, newline-delimited JSON transport, request/context frames, reply frames, compatibility version, operations and error categories, stream, questions, interruption); the versioned request/result frames and the base operation set are implemented in src/forgel/daemon_api.py.
- FR-2 / AC-3: A call naming a missing or unsupported protocol version is refused with a structured version-mismatch failure naming the carried and the supported versions, and the daemon keeps serving.: pass — `_is_supported_version` now rejects non-integer and unsupported versions (including `1.0` and booleans) and produces `version_mismatch` with `client_version` and `supported_versions`; tests assert the follow-up valid call still succeeds on the same daemon.
- FR-2 / AC-4: A client receiving an answer naming an unsupported version reports the mismatch and treats no part of that answer as a valid result.: pass — `daemon_version_mismatch` uses the same strict rule, and the new test drives `forwarding.forward` against a stub daemon that emits an unsupported-version output and result frame, asserting a non-zero exit, the mismatch message and that the reply payload never reaches stdout or stderr.
- FR-3 / AC-2: A protocol version is introduced or withdrawn only by changing the contract and the daemon together, and extensions after publication use a new version.: pass — The contract states this rule explicitly, and the supported version set in the engine is a single constant used for both the published version and its validation.
- FR-4 / AC-6: Every client operation returns one structured result with a dedicated success indication and the human-readable rendering.: pass — `terminal_frame`/`result_frame` emit `ok`, `exit_code` and the structured payload with its `text`; the newly added test verifies the text surface renders the payload text while still returning the structured result.
- FR-5 / AC-5: Every refused, malformed or failed outcome is a structured failure with a stable category covering version mismatch, malformed call, unknown operation, invalid parameters, operation that did not succeed, interruption and internal failure.: pass — The categories are defined as stable codes and produced for the corresponding situations; the change aligns the non-object `params` case with the documented malformed-request category and adds a test asserting `internal_error` for an unexpected exception.
- FR-6 / AC-7: A refused, malformed or failed call leaves the daemon undisturbed and it answers a following valid call normally.: pass — The rejection, malformed-params, version-mismatch and internal-failure tests all assert the same daemon serves a subsequent valid request afterwards.
- FR-7 / AC-8: Every client operation is served by the daemon and returns the same client-visible outcome as before, including unknown operations and invalid parameters.: pass — The contract serves the full base operation set plus the command passthrough, and the existing client surface behaviour is preserved; the change only tightens the new protocol-level validation.
- FR-8 / AC-9: A client operation invoked with no daemon running starts one and completes through it; with a daemon already running it reuses that daemon and leaves exactly one running.: pass — The contract states the deterministic connect-then-start rule and the daemon lifecycle contract tests in the repository cover both the start-when-absent and reuse-when-present cases.
- FR-9 / AC-10: Starting, stopping and checking the daemon status remain direct command-line operations and the contract offers no operation for them.: pass — The contract document and the operations set exclude the daemon life-cycle operations, and the lifecycle contract tests exercise them as direct command-line operations.
- Rules: no documentation-reading test, no test removals, no unrelated or temporary files in the change.: pass — The change touches only the contract module and its tests, adds tests without removing any, and no test reads a documentation file.

## Blocking

- none

## Test Removals

- none


