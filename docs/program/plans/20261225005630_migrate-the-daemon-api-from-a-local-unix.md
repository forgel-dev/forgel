# Plan: Migrate the daemon API from a local Unix socket to a public HTTP REST API so clients — Forgel Code, future Telegram bot, web interface, SDK and third-party clients — can work with the daemon from another machine over the network, not only on the same machine.

1. Public HTTP REST API of the daemon instead of the Unix socket. The same set of operations and the same contract behaviour is preserved: API versioning, structured errors, ordering of operations, request interruption, owner questions and answers, step-level interruption of background work, and the live work-event stream. Existing local commands and the current Forgel Code work through them must not break.
2. Streaming as a real-time channel: output and progress of a running operation, input requests, the operation result and the daemon's work-event stream are delivered to the client in real time as they appear, without polling.
3. No external dependencies: the engine keeps using only the Python standard library, with no third-party runtime libraries; external frameworks such as FastAPI are not used. The daemon core stays synchronous — no rewrite of the engine to an asynchronous model.
4. Two access types:
   - Trusted access from the same machine works without the user configuring a token: local clients get access automatically, on the same trust boundary as the current local socket (only the current OS user).
   - External remote access works through revocable access tokens the owner explicitly creates (create, view, revoke); by default the daemon listens only on the local interface, network access is enabled explicitly, and token transfer over the network happens only over a protected channel (encrypted transport or through a reverse proxy), never exposed in the clear.
5. Local auto-start of the daemon works as before only for the same machine; for a remote address the client reports a clear error when the address or token is not set.

Not in this release: rewriting Forgel Code, the SDK, the Telegram bot and the web interface — those are later releases after the migration.

- Plan: `20261225005630_migrate-the-daemon-api-from-a-local-unix`
- Project: `forgel-1d2bf685`
- Created: 2026-12-25T05:05:38+00:00
- Tasks: 6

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

{
  "question": "q-136e7a969092",
  "agent": "planner",
  "prompt": "Once the daemon API is HTTP, how must trusted access from the same machine keep the 'only the current OS user' boundary (today enforced by a private Unix socket)?",
  "multi_select": false,
  "declined": false,
  "choices": [
    {
      "label": "Loopback HTTP with an auto-issued local credential",
      "description": "One HTTP listener on the loopback interface serves local clients; the engine generates a per-user local credential stored where only the current OS user can read it, and local clients pick it up automatically, so the owner still configures no token."
    }
  ],
  "text": "",
  "own_text": false
}

{
  "question": "q-054640e167b9",
  "agent": "planner",
  "prompt": "How must the protected channel for token transfer over the network be provided?",
  "multi_select": false,
  "declined": false,
  "choices": [
    {
      "label": "Only behind a TLS-terminating reverse proxy",
      "description": "The daemon never terminates TLS; network mode expects a TLS-terminating reverse proxy in front and binds to the loopback interface, refusing any direct remote plaintext request."
    }
  ],
  "text": "",
  "own_text": false
}

{
  "question": "q-a22cce43658b",
  "agent": "planner",
  "prompt": "What must 'view' of an access token show?",
  "multi_select": false,
  "declined": false,
  "choices": [
    {
      "label": "Secret once, metadata afterwards",
      "description": "The full token value is printed only when it is created; afterwards the owner can list tokens with their name, creation time and last use, but the secret cannot be retrieved again."
    }
  ],
  "text": "",
  "own_text": false
}

For every ambiguity these answers settle, cite the recorded question and the owner's own recorded answer in the plan notes; never present such a resolution as your own assumption. Do not ask these questions again.

This plan delivers only the roadmap release "Daemon API migration from a local Unix socket to a public HTTP REST API"; the later roadmap release on parallel projects and the future SDK / Forgel Code / Telegram-bot rewrites stay untouched, and both repositories' work happens in `main` (the client repository `code` is not changed). Owner answers recorded for this release settle the access model: by q-136e7a969092 trusted same-machine access is one HTTP listener on the loopback interface with an engine-generated per-user local credential stored where only the current OS user can read and picked up by local clients automatically, so the owner configures no token; by q-054640e167b9 the protected channel is provided only behind a TLS-terminating reverse proxy — the daemon never terminates TLS, network mode binds the loopback interface and refuses any direct plaintext request from a non-local peer; by q-a22cce43658b the token secret is shown only at creation and afterwards only metadata (name, creation time, last use) is listed. The already-recorded answer q-8399274988fb keeps the daemon's own start/stop/status as direct CLI operations and starts a missing daemon for a forwarded command on the same machine, which is the local auto-start this release preserves and which must not apply to a remote address. The answer q-f651bc460810 about selection-agent signals is not engaged by this release. Ordering: the HTTP endpoint and one-shot client operations come first because every later task builds on that transport, the real-time channel second, owner-created remote tokens and explicit network exposure third (they depend on the HTTP endpoint), remote client connection handling and its clear failures fourth (they depend on tokens), the public API contract documentation fifth, and the real declared end-to-end proof last so it exercises the finished stack. Assumptions (all reversible implementation details): the HTTP surface mirrors the existing operation set one-to-one with the existing `api_version` compatibility rule and structured error envelopes preserved; real-time output is streamed over a chunked HTTP response without polling; the engine stays standard-library-only and synchronously threaded.

## Release review findings

task 3 [defect]: The end-to-end list declares the whole daemon API gate instead of the named scenarios the change affects: 'python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py (whole command)', justified by the assumption 'the named scenarios of that gate change across this release; the whole gate is declared instead of named scenarios' and risk 'the whole gate is declared instead of named scenarios'. That command declares named scenarios (daemon_lifecycle, endpoint_rule, contract_errors, live_delivery, questions_and_answers, interrupt_in_flight, protocol_version, and the new ones added later in the release), so the specification must name only the scenarios this client-side remote-addressing change affects (e.g. the endpoint/access-selection and client-connection scenarios) and must never list the whole command.; task 1 [defect]: Task 1 requires and accepts behaviour that cannot exist before task 2 while forbidding dependence on it. Requirement 21 and acceptance 20 state 'The real-time channel works when the daemon is reached from another machine through the proxy that terminates the encrypted transport: an operation's output, input request and outcome and the work-event stream reach the remote client as they appear' (acceptance: 'Reached from another machine through the proxy that terminates the encrypted transport, the real-time channel delivers ... as they appear'), yet the same specification says 'Other tasks of this release — the remote connection and revocable tokens, and the contract documentation — run alongside this one; this task must not depend on their artifacts to satisfy its own requirements' and the plan notes order owner-created tokens and explicit network exposure third, after this task. The task's declared end-to-end scenarios (live_delivery, questions_and_answers, interrupt_in_flight) are local only and contain no remote/proxy scenario, so this acceptance has no deliverable evidence inside the task. It must be re-cut to the local same-machine live channel, with the remote-through-proxy live behaviour left to the task that delivers network exposure and tokens (and its declared scenarios).; task 5 [defect]: The declared end-to-end dependency contradicts the task's own assumption about the TLS proxy certificate. The external dependency entry declares the fixture 'reads the fixture certificate from an `openssl`-generated self-signed certificate (fails clearly if `openssl` is absent rather than skipping)' and its code calls `subprocess.run([openssl, "req", ...])` at run time, while the Assumptions and Risks say 'A TLS-terminating proxy in the run needs certificate material, and generating it at run time would add a third-party tooling dependency; material prepared with the end-to-end assets is assumed' and 'the certificate material it needs belongs to the repository's end-to-end assets'. No task in the set adds that certificate material, and the environment contract declares no shell tool for it, so the declared gate either depends on an undeclared external binary or on an asset no task delivers. The specification must state which task supplies the certificate material, or declare the required external tool, so the declared run has a deterministic, available precondition.

## Release review

The release review found defects in the set:
- task 3 [defect]: The end-to-end list declares the whole daemon API gate instead of the named scenarios the change affects: 'python3 -m forgel.test_wrapper --adapter forgel-e2e -- env PYTHONPATH=src python tests/e2e/run_daemon_api_e2e.py (whole command)', justified by the assumption 'the named scenarios of that gate change across this release; the whole gate is declared instead of named scenarios' and risk 'the whole gate is declared instead of named scenarios'. That command declares named scenarios (daemon_lifecycle, endpoint_rule, contract_errors, live_delivery, questions_and_answers, interrupt_in_flight, protocol_version, and the new ones added later in the release), so the specification must name only the scenarios this client-side remote-addressing change affects (e.g. the endpoint/access-selection and client-connection scenarios) and must never list the whole command.
- task 1 [defect]: Task 1 requires and accepts behaviour that cannot exist before task 2 while forbidding dependence on it. Requirement 21 and acceptance 20 state 'The real-time channel works when the daemon is reached from another machine through the proxy that terminates the encrypted transport: an operation's output, input request and outcome and the work-event stream reach the remote client as they appear' (acceptance: 'Reached from another machine through the proxy that terminates the encrypted transport, the real-time channel delivers ... as they appear'), yet the same specification says 'Other tasks of this release — the remote connection and revocable tokens, and the contract documentation — run alongside this one; this task must not depend on their artifacts to satisfy its own requirements' and the plan notes order owner-created tokens and explicit network exposure third, after this task. The task's declared end-to-end scenarios (live_delivery, questions_and_answers, interrupt_in_flight) are local only and contain no remote/proxy scenario, so this acceptance has no deliverable evidence inside the task. It must be re-cut to the local same-machine live channel, with the remote-through-proxy live behaviour left to the task that delivers network exposure and tokens (and its declared scenarios).
- task 5 [defect]: The declared end-to-end dependency contradicts the task's own assumption about the TLS proxy certificate. The external dependency entry declares the fixture 'reads the fixture certificate from an `openssl`-generated self-signed certificate (fails clearly if `openssl` is absent rather than skipping)' and its code calls `subprocess.run([openssl, "req", ...])` at run time, while the Assumptions and Risks say 'A TLS-terminating proxy in the run needs certificate material, and generating it at run time would add a third-party tooling dependency; material prepared with the end-to-end assets is assumed' and 'the certificate material it needs belongs to the repository's end-to-end assets'. No task in the set adds that certificate material, and the environment contract declares no shell tool for it, so the declared gate either depends on an undeclared external binary or on an asset no task delivers. The specification must state which task supplies the certificate material, or declare the required external tool, so the declared run has a deterministic, available precondition.

## Repositories

- none

## Backlog

1. `20261225050538_serve-daemon-client-operations-over-http` Serve daemon client operations over HTTP on the loopback interface with automatic local access
   - repo: main
   - spec: `docs/program/specs/20261225050538_serve-daemon-client-operations-over-http.md`
   - summary: Replace the local Unix-socket endpoint of the daemon API by an HTTP REST endpoint bound to the loopback interface, serving every existing client operation with the same contract behaviour (protocol versioning, structured error envelopes, operation ordering, request parameters and results) and keeping the daemon core synchronous and standard-library-only. Trusted same-machine access must work with no owner configuration: the engine issues a per-user local credential stored where only the current OS user can read it, local clients pick it up automatically, and existing local engine commands, their forwarding into the daemon and the current Forgel Code work keep behaving as before, including local auto-start of a daemon when none is running. This is the transport foundation every other task of the release builds on.

   - blocked: the respec correction failed: the requirements writer failed on model call 100: model request failed after 1 attempt(s): HTTP 400; research: search_files:tests, search_files:, read_file:environment/Dockerfile, read_file:environment.yaml
2. `20261225050538_deliver-the-interactive-work-channel-ove` Deliver the interactive work channel over HTTP in real time
   - repo: main
   - spec: `docs/program/specs/20261225050538_deliver-the-interactive-work-channel-ove.md`
   - summary: Make the HTTP endpoint a real-time channel: the output and progress of a running operation, the requests for owner input (agent questions with their options and multi-select/free-text shape), the operation result and the daemon's live work-event stream are delivered to the connected client as they appear, without polling. Owner answers, request interruption by identifier and step-level interruption of background work work over this channel with the same observable semantics they have today, and a long-running operation is never cut short by a transport timeout. This preserves the interactive behaviour clients depend on while moving it off the socket.

   - blocked: the respec correction failed: the requirements writer failed on model call 100: model request failed after 1 attempt(s): HTTP 400; research: search_files:tests, search_files:, read_file:environment/Dockerfile, read_file:environment.yaml
3. `20261225050538_add-revocable-remote-access-tokens-and-o` Add revocable remote access tokens and opt-in network exposure behind a TLS-terminating reverse proxy
   - repo: main
   - spec: `docs/program/specs/20261225050538_add-revocable-remote-access-tokens-and-o.md`
   - summary: Give the owner an explicit way to create, list and revoke remote access tokens: the full token value is shown only when it is created, and afterwards tokens are listed with metadata (name, creation time, last use) only, with revocation taking effect immediately. By default the daemon keeps listening only on the loopback interface; network access is enabled explicitly by the owner, and in that mode the daemon still binds loopback and expects a TLS-terminating reverse proxy in front, refusing any direct plaintext request from a non-local peer rather than terminating TLS itself. A request carrying a valid token — and only such a request — is served; a missing, unknown or revoked token gets a clear structured refusal.

   - blocked: the respec correction failed: the requirements writer failed on model call 100: model request failed after 1 attempt(s): HTTP 400; research: search_files:tests, search_files:, read_file:environment/Dockerfile, read_file:environment.yaml
4. `20261225050538_make-clients-connect-to-a-remote-daemon-` Make clients connect to a remote daemon with an explicit address and token and fail clearly when one is missing
   - repo: main
   - spec: `docs/program/specs/20261225050538_make-clients-connect-to-a-remote-daemon-.md`
   - summary: Extend how a client addresses the daemon so a remote address and an access token can be given explicitly and used to reach a daemon over the network, while local use on the same machine stays unchanged with automatic local access and local auto-start. Local auto-start applies only to the same machine: for a remote address the client never starts a daemon, and when the remote address or the token is not set it reports a clear, actionable error instead of silently falling back or hanging. Existing local callers see no change in behaviour.

   - blocked: the respec correction failed: the requirements writer failed on model call 100: model request failed after 1 attempt(s): HTTP 400; research: search_files:tests, search_files:, read_file:environment/Dockerfile, read_file:environment.yaml
5. `20261225050538_document-the-http-rest-daemon-api-contra` Document the HTTP REST daemon API contract, its access model and remote setup
   - repo: main
   - spec: `docs/program/specs/20261225050538_document-the-http-rest-daemon-api-contra.md`
   - summary: Update the public daemon API contract and related user documentation from the local socket to the HTTP REST form: the HTTP endpoint and transport, versioning, request and response shapes, structured errors, streaming of running operations and the work-event stream, owner questions and answers, interruption, the two access types (automatic local credential and owner-created revocable tokens with secret shown once), the loopback-only default, and remote access through a TLS-terminating reverse proxy with the clear failure when an address or token is missing. Documentation stays behaviour- and contract-oriented, with no volatile implementation detail and no automated test reading it.

   - blocked: the respec correction failed: the requirements writer failed on model call 100: model request failed after 1 attempt(s): HTTP 400; research: search_files:tests, search_files:, read_file:environment/Dockerfile, read_file:environment.yaml
6. `20261225050538_prove-the-http-daemon-api-local-remote-a` Prove the HTTP daemon API local, remote and revoked-token behaviour in a declared end-to-end run
   - repo: main
   - spec: `docs/program/specs/20261225050538_prove-the-http-daemon-api-local-remote-a.md`
   - summary: Add a declared real end-to-end scenario that drives the finished stack: a local client reaches the daemon over HTTP with automatic local access and no configured token, runs an operation and receives its streamed output, question prompt, answer, interruption and result plus the live work-event stream in real time; a remote client framed as arriving through a TLS-terminating reverse proxy authenticates with an owner-created token and receives the same service; a revoked or missing token and a direct non-local plaintext attempt are refused with clear structured errors; and a remote address with no address or token set yields the documented clear error without starting a local daemon. The scenario resets state between cases, proves the real behaviour rather than a stub, and fails whenever any of these properties regresses.

   - blocked: the respec correction failed: the requirements writer failed on model call 100: model request failed after 1 attempt(s): HTTP 400; research: search_files:tests, search_files:, read_file:environment/Dockerfile, read_file:environment.yaml
