# Release plan 20261226135117613730_a-thin-client-library-in-a-separate-new-public-p

- Project: `forgel-1d2bf685`
- Request: A thin client library in a separate new public project repository, with no runtime dependencies beyond the Python standard library and no dependence on the engine's internals; it works only through the published daemon API contract and never calls the engine's command line as an intermediary. The SDK covers: connecting to a local daemon with automatic trusted access from the same machine with no token configured by the user, and connecting to a remote daemon with an explicit address and access token; invoking every operation of the contract and returning a structured result and structured errors; streaming the partial output of a running operation and the daemon's live work event stream in real time, including reconnection and a fresh subscription with a snapshot; owner questions and answers, and request interruption; protocol version checking with a clear incompatibility error. It also delivers packaging and installation of the package, README and documentation, and tests covering every capability, including running against a real daemon.
- Class: minor
- Status: planned
- Created: 2026-12-26T14:19:29+00:00
- Plan: `20261226135237_a-thin-client-library-in-a-separate-new-`

## Release scope

The whole recorded request.

## Request

A thin client library in a separate new public project repository, with no runtime dependencies beyond the Python standard library and no dependence on the engine's internals; it works only through the published daemon API contract and never calls the engine's command line as an intermediary. The SDK covers: connecting to a local daemon with automatic trusted access from the same machine with no token configured by the user, and connecting to a remote daemon with an explicit address and access token; invoking every operation of the contract and returning a structured result and structured errors; streaming the partial output of a running operation and the daemon's live work event stream in real time, including reconnection and a fresh subscription with a snapshot; owner questions and answers, and request interruption; protocol version checking with a clear incompatibility error. It also delivers packaging and installation of the package, README and documentation, and tests covering every capability, including running against a real daemon.

## Repositories

- `sdk` — pending, preset python
- `main` — pending, preset python, base 0.20.0

## Tasks

- `20261226141929_carry-owner-questions-answers-and-reques` — Carry owner questions, answers and request interruption over the SDK (sdk, pending)
- `20261226141929_document-the-sdk-s-installation-and-ever` — Document the SDK's installation and every capability (sdk, pending)
- `20261226141929_establish-an-authorized-connection-to-a-` — Establish an authorized connection to a local or a remote daemon (sdk, pending)
- `20261226141929_invoke-every-contract-operation-with-str` — Invoke every contract operation with structured results, structured errors and version checking (sdk, pending)
- `20261226141929_make-the-sdk-an-installable-dependency-f` — Make the SDK an installable, dependency-free Python package (sdk, pending)
- `20261226141929_prove-the-sdk-against-a-real-daemon-in-a` — Prove the SDK against a real daemon in a declared end-to-end scenario (main, pending)
- `20261226141929_stream-a-running-operation-s-output-and-` — Stream a running operation's output and progress as it is produced (sdk, pending)
- `20261226141929_stream-the-daemon-s-live-work-event-feed` — Stream the daemon's live work-event feed with reconnection and a fresh snapshot (sdk, pending)

## Audit

- Rounds: 0
- Verdict: not run
- Report: `—`
