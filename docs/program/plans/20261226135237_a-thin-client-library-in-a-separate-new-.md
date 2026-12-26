# Plan: A thin client library in a separate new public project repository, with no runtime dependencies beyond the Python standard library and no dependence on the engine's internals; it works only through the published daemon API contract and never calls the engine's command line as an intermediary. The SDK covers: connecting to a local daemon with automatic trusted access from the same machine with no token configured by the user, and connecting to a remote daemon with an explicit address and access token; invoking every operation of the contract and returning a structured result and structured errors; streaming the partial output of a running operation and the daemon's live work event stream in real time, including reconnection and a fresh subscription with a snapshot; owner questions and answers, and request interruption; protocol version checking with a clear incompatibility error. It also delivers packaging and installation of the package, README and documentation, and tests covering every capability, including running against a real daemon.

- Plan: `20261226135237_a-thin-client-library-in-a-separate-new-`
- Project: `forgel-1d2bf685`
- Created: 2026-12-26T14:19:29+00:00
- Tasks: 8

## Notes

Owner decisions on your questions (binding):
{
  "question": "q-f651bc460810",
  "agent": "planner",
  "prompt": "By what signals should the selection agent judge the three ranking criteria — dependency, direct continuation of the previous work, and importance of the affected functionality — when several candidates exist?",
  "multi_select": false,
  "declined": false,
  "choices": [
    {
      "label": "Only what is already recorded (fall back when unrecorded)",
      "description": "The criteria use only the dependencies, continuation and importance information that releases and roadmap entries already carry. A criterion that cannot be evaluated from that recorded information does not decide, and the next criterion in the order decides; if none applies, the existing queue order decides."
    }
  ],
  "text": "",
  "own_text": false
}

For every ambiguity these answers settle, cite the recorded question and the owner's own recorded answer in the plan notes; never present such a resolution as your own assumption. Do not ask these questions again.

All SDK work goes into the existing `sdk` repository (already created in the project graph, currently only a placeholder skeleton), plus one task in `main` for the declared end-to-end scenario, because the project's end-to-end set lives in `tests/e2e/` of `main` and one task touches exactly one repository. Order: the installable package first (everything else ships inside it), then the authorized connection (local automatic and remote token access), then operations with structured results, errors and version checking, then the two streaming channels, then questions/answers/interruption, then documentation (review-only text), and last the real-daemon end-to-end proof.

Recorded owner answers that settle the access model, cited rather than assumed: question q-136e7a969092 (owner chose "Loopback HTTP with an auto-issued local credential") — the SDK obtains the per-user local credential of the engine home automatically on the loopback listener, so the owner configures no token for local use, and the trust boundary stays "current OS user only"; question q-054640e167b9 (owner chose "Only behind a TLS-terminating reverse proxy") — remote access is an explicit https address behind the owner's TLS-terminating reverse proxy with the daemon never terminating TLS itself, so the SDK verifies the peer certificate before sending the token and never sends it over plaintext; question q-a22cce43658b (owner chose "Secret once, metadata afterwards") concerns engine-side token administration and is out of SDK scope. From D-112/D-138 and the owner's constraint that the SDK never calls the engine's command line and never depends on engine internals, the SDK does not start, stop or report on the daemon (life cycle stays a direct engine operation): with no daemon answering, it reports a clear daemon-unavailable failure instead of starting one.

Reversible details decided here: distribution `forgel-sdk` with import package `forgel_sdk`, standard-library-only synchronous client, automatic event-stream reconnection with a bounded wait and a caller-controlled stop where each fresh subscription delivers a fresh snapshot per the contract, and SDK unit tests exercising the contract against a locally served contract-speaking endpoint while the real daemon is proven by the declared end-to-end scenario in `main`. The owner's sizing and the roadmap entries for the later releases (Forgel Code on the SDK, the Telegram bot) are untouched.

## Release review findings

task 7 [completeness]: Task 7 requires the declared real-daemon scenario to prove, through the SDK alone, that 'a client that speaks a protocol version the daemon does not support receives a clear incompatibility error naming the version it carried and the versions the daemon supports' (P2-R6) and to record that error and fail when it is missing (P2-A6). The SDK surface delivered by the earlier tasks gives the caller no way to make the library speak a version other than the one it fixes: task 2 states as a constraint 'The protocol version the library speaks is chosen by the library; the versions the daemon supports come from the daemon and are never guessed', its requirement only has the library state its own versions on requests and check the daemon's version on replies, and no task's requirements (1-5) give the caller a way to state another protocol version. The real daemon of this release supports the version the SDK speaks, so the required outcome cannot be produced against the real daemon with the SDK as the client's only path to it, and task 7 may not extend the SDK surface ('the scenario adapts to that surface instead of defining, extending or changing it'). Correction: the capability that makes this observable must be delivered by the SDK tasks - task 1 or task 2 must let the caller state the protocol version the library sends on its requests (so an unsupported version can be presented to the real daemon) - or the daemon-side documented means by which the real daemon rejects a client version must be named; as the set stands, P2-R6/P2-A6 of task 7 has no delivering task.

## Release review

The release review found the set sufficient. Covered requirements: 15.

## Repositories

- none

## Backlog

1. `20261226141929_make-the-sdk-an-installable-dependency-f` Make the SDK an installable, dependency-free Python package
   - repo: sdk
   - spec: `docs/program/specs/20261226141929_make-the-sdk-an-installable-dependency-f.md`
   - summary: The sdk repository yields a real installable Python package: a distribution whose only runtime requirement is the Python standard library, installable offline into an isolated environment without network access or dependency resolution, importable afterwards, and able to report its own version. This is the carrier of every other SDK capability and delivers the packaging and installation the owner asked for.

2. `20261226141929_establish-an-authorized-connection-to-a-` Establish an authorized connection to a local or a remote daemon
   - repo: sdk
   - spec: `docs/program/specs/20261226141929_establish-an-authorized-connection-to-a-.md`
   - summary: The SDK connects to a same-machine daemon automatically with no token configured by the owner — finding the engine home's per-user local credential, refusing an endpoint or credential that is not private to the current user or that names a non-loopback address, confirming the listener answers as that daemon before the credential is sent, and failing with a clear daemon-unavailable error when nothing answers or the answer is not the daemon — and connects to a remote daemon given an explicit https address and access token, refusing a malformed address or a missing address or token before any connection and sending the token only over a certificate-verified channel. The SDK never starts, stops or reconfigures a daemon.

3. `20261226141929_invoke-every-contract-operation-with-str` Invoke every contract operation with structured results, structured errors and version checking
   - repo: sdk
   - spec: `docs/program/specs/20261226141929_invoke-every-contract-operation-with-str.md`
   - summary: Every operation of the published daemon API contract is callable through the SDK and returns a structured result carrying the contract's common and operation-specific fields, while every failure is raised as a structured error carrying the daemon's stable error code — refusal, unsupported operation, invalid parameters, operation failure, interrupted, forbidden, internal error and the access refusals — so a caller never parses free text. Every request states the contract version the library speaks, every reply's version is checked, and a version the library does not support produces one clear incompatibility error naming the client version and the versions the daemon supports.

4. `20261226141929_stream-a-running-operation-s-output-and-` Stream a running operation's output and progress as it is produced
   - repo: sdk
   - spec: `docs/program/specs/20261226141929_stream-a-running-operation-s-output-and-.md`
   - summary: A long-running operation exposes its output and progress pieces to the caller as the daemon produces them, before the operation ends, followed by its single terminal result; the caller reads them incrementally and can stop reading without corrupting the connection state. This gives the client and scripts real-time partial output instead of one final reply.

5. `20261226141929_stream-the-daemon-s-live-work-event-feed` Stream the daemon's live work-event feed with reconnection and a fresh snapshot
   - repo: sdk
   - spec: `docs/program/specs/20261226141929_stream-the-daemon-s-live-work-event-feed.md`
   - summary: The SDK opens the daemon's live work-event stream, optionally scoped to one project, delivers the subscription acknowledgement, the initial state snapshot of each project in scope and subsequent events as they happen, and after a dropped connection reopens a fresh subscription that delivers a fresh snapshot before further events, continuing until the caller stops it. A refused subscription surfaces as a structured error instead of a silent empty stream.

6. `20261226141929_carry-owner-questions-answers-and-reques` Carry owner questions, answers and request interruption over the SDK
   - repo: sdk
   - spec: `docs/program/specs/20261226141929_carry-owner-questions-answers-and-reques.md`
   - summary: The SDK reads the pending owner questions — for one project, or all projects when none is set — answers them with a chosen option, a multi-select set, the owner's own text or a decline, delivers answer input to a running request that asks for it, and interrupts an in-flight request by the identifier the caller supplied, reporting the interrupted outcome together with the answer text already delivered.

7. `20261226141929_document-the-sdk-s-installation-and-ever` Document the SDK's installation and every capability
   - repo: sdk
   - spec: `docs/program/specs/20261226141929_document-the-sdk-s-installation-and-ever.md`
   - summary: The repository README and documentation describe installing the package and using the SDK: same-machine automatic access and remote address-and-token access, every operation with its structured result and structured error, streaming of operation output and of the live work-event feed including reconnection, owner questions and answers, request interruption, and protocol version compatibility. Documentation is text and is accepted by review only.

8. `20261226141929_prove-the-sdk-against-a-real-daemon-in-a` Prove the SDK against a real daemon in a declared end-to-end scenario
   - repo: main
   - spec: `docs/program/specs/20261226141929_prove-the-sdk-against-a-real-daemon-in-a.md`
   - summary: A declared end-to-end scenario in the engine repository's end-to-end set drives a real daemon — including a real TLS-terminating reverse proxy for remote access — through the SDK from a process in which the SDK is the only engine-facing client. It proves automatic same-machine access with no owner-configured token, remote access by address and token together with the refusal of a missing or wrong one, every base client operation returning a structured result and structured errors, real-time partial output of a running operation, the live work-event feed with a reconnect that opens a fresh subscription and delivers a fresh snapshot, owner questions and answers, request interruption, and a clear incompatibility error for an unsupported protocol version. The scenario starts from fully reset state and fails on any regression.

