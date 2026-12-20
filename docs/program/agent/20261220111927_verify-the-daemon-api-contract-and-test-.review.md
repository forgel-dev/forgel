# Task Review: Verify the daemon API contract and test-progress reporting in a real end-to-end run

- Task: `20261220111927_verify-the-daemon-api-contract-and-test-`
- Project: `forgel-1d2bf685`
- Verdict: **PASS**
- Finished: 2026-12-20T13:42:48+00:00

## Summary

The attributed change adds one declared end-to-end driver (tests/e2e/run_daemon_api_e2e.py) registered in environment.yaml (e2e and e2e_scenarios) and in src/forgel/test_wrapper.py PROJECT_E2E_SCRIPTS, with a README section and unit tests. The driver starts, checks and stops a real local daemon only through the daemon's direct life-cycle operations, and every client action is a newline-JSON frame sent over the daemon socket by a client that imports nothing from the engine for its protocol work; engine modules are used only as fixture setup. The real daemon keeps its real storage and services, and only the genuinely external model provider is answered by a deterministic stand-in external to the product. The seven named scenarios cover the documented operations and their results, a contract-invalid argument with the defined error and normal service afterwards, ordered live delivery of progress and reply before completion via subscription, agent questions with options, several questions as a list, multi-select and free text with the recorded answer, interruption of an in-flight request with subsequent normal service, the protocol version readable through the contract and a clear incompatibility statement for an unsupported version, and structured progress reaching the watchdog during the run with a red result when progress is missing. Each scenario uses a fresh engine home and the set is replayed in another order for order independence. No documentation-reading test, product stub, Telegram dependency or deleted/weakened test appears in the attributed diff, and QA plus the task test command both pass.

## Reviewed Change

The task's own work only, from the files and commits attributed to it; work
other tasks recorded before it or between its commits is not part of it.

- `environment.yaml`
- `src/forgel/test_wrapper.py`
- `tests/e2e/README.md`
- `tests/e2e/run_daemon_api_e2e.py`
- `tests/test_daemon_api_e2e.py`
- `tests/test_e2e.py`
- `tests/test_project_test_environment.py`
- `tests/test_test_progress.py`

## Requirements

- AC-1: The declared end-to-end run starts, checks the status of and stops the daemon using only the daemon's own direct life-cycle operations, and performs every client action of its scenarios through the documented contract.: pass — daemon_lifecycle uses the direct start/status/stop operations; all client actions go through the contract client over the socket.
- AC-2: The scenario set completes against the real local daemon with its real storage and services, with the client interacting only through the documented contract.: pass — Real daemon process with real engine home, ledger and projects; the contract client speaks only documented frames.
- AC-3: The run exercises each documented client operation named in the requirements and obtains the documented result for each of them.: pass — Scenarios assert documented results for message send, stream, live progress, questions and answers, interruption, project select/inspect and task/release state.
- AC-4: An operation invoked with a contract-invalid argument yields the contract-defined error, and the daemon then serves subsequent operations normally.: pass — contract_errors scenario checks the documented error code and that later operations succeed.
- AC-5: The run fails when any confirmed operation stops returning its documented result or its documented error.: pass — Assertions raise and the driver exits non-zero on any mismatch.
- AC-6: During the run the connected client receives live work progress and the reply while work is still in progress, before the producing operation completes.: pass — live_delivery records receipt of progress and reply frames while the request is still in flight.
- AC-7: Received events appear in the order the daemon produced them and arrive by subscription without the client asking repeatedly.: pass — Subscription stream is read continuously and frames are sequence-stamped and checked for ordering against the working connection.
- AC-8: The run shows an agent question arriving with its options, several questions as a list, a multi-select question answered with several choices and a free-text answer, and shows the daemon continuing with the recorded answer matching what the client supplied.: pass — questions_and_answers covers single choice, list, multi-select, free text and the recorded answer after continuation.
- AC-9: The run shows an in-flight request interrupted through the contract, reported as interrupted, and the daemon serving later operations normally.: pass — interrupt_in_flight interrupts, checks the interrupted reporting, and exercises later operations.
- AC-10: A client naming a protocol version the daemon does not support receives a clear incompatibility statement, and the daemon stays usable afterwards.: pass — protocol_version names an unsupported version and asserts the clear incompatibility response and continued usability.
- AC-11: The daemon's protocol version is readable through the contract and a client compares it with its own before work begins.: pass — The contract client reads the daemon's version through the contract and compares it with its supported version before proceeding.
- AC-12: Structured progress events are produced for every scenario the verification executes, carrying per-test start, completion, status and duration.: pass — Each scenario reports through the shared scenario progress path, which emits start/finish with status and duration.
- AC-13: The watchdog observes the structured progress events while the run is still in progress, not only after it has finished.: pass — progress_reaches_watchdog drives a nested run through the wrapper and the watchdog observes events before the run completes.
- AC-14: A run without structured progress events is not accepted as a successful verification, and losing the progress reporting during the run fails it.: pass — The watchdog scenario asserts failure for a run producing no events and for one losing them mid-run.
- AC-15: Every scenario has a deterministic, reliably verifiable outcome, and any scenario removed because its outcome cannot be verified reliably is recorded together with its justification.: pass — Outcomes are asserted on deterministic, synchronised signals; no scenario was removed, so no removal record is due.
- AC-16: Running a single scenario on its own yields the same outcome as running the whole set, showing full state reset between scenarios or groups at a proportionate cost.: pass — Each scenario gets a fresh engine home and the driver replays the set in another order, with a reset-share bound keeping the cost proportionate.
- AC-17: The run fails whenever a verified contract behaviour or the progress reporting regresses.: pass — Every verified behaviour and the progress reporting path are asserted, and any divergence fails the run.
- AC-18: The new entry and its named scenarios are declared in the engine's end-to-end scenario set, and the release audit's full run executes them together with the rest of that set.: pass — environment.yaml gains the e2e command and the seven named scenarios; test_wrapper registers the script for the project e2e set.
- AC-19: Review of the delivered verification confirms that the API documentation is judged by reading its text and that no automated check reading documentation text is offered as evidence.: pass — Review of the driver, README section and tests finds no check that reads documentation files; the README states documentation correctness is judged by review.
- AC-20: The run completes with no built-in Telegram bot present and depends on no Telegram behaviour.: pass — The driver references no Telegram component or behaviour; the scenarios are independent of it.

## Blocking

- none

## Test Removals

- none


