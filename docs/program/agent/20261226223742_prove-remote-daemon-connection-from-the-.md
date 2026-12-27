# Agent Run: Prove remote-daemon connection from the real terminal client end-to-end

- Task: `20261226223742_prove-remote-daemon-connection-from-the-`
- Status: `done`
- Repository: `main`
- Steps: 148
- Finished: 2026-12-27T06:51:12+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The installed client's explicit remote address and access token are supplied through its documented environment settings FORGEL_CODE_REMOTE and FORGEL_CODE_TOKEN (the client's own default form for its --remote and --token options), which keeps the token secret out of process arguments.
- The scenario reuses the repository's existing TLS certificate fixture and the real TLS-terminating reverse proxy of the daemon API gate as its protected-channel entry point.
- The remote daemon's recorded state proving work performed there is its project conversation entry for the typed message plus its ledger event for the completed agent call.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 148
- Estimated input tokens (all calls): 30497327
- Provider input/output tokens: 39966576 / 132302
- Provider cache hit/miss tokens: 39671936 / 294640
- Estimated prompt at the end: 304797 tokens
- State: not needed

## Specification (`docs/program/specs/20261226223742_prove-remote-daemon-connection-from-the-.md`)

# Task Spec: Prove remote-daemon connection from the real terminal client end-to-end

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove remote-daemon connection from the real terminal client end-to-end |
| Project | — |
| Task | `20261226223742_prove-remote-daemon-connection-from-the-` |
| Plan | `20261226213635_forgel-code-in-its-existing-repository-c` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T22:37:42+00:00 |
| Source | Plan `20261226213635_forgel-code-in-its-existing-repository-c` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code can address a daemon on another machine through an explicit protected address and access token, and the engine already carries the remote-access rules — owner-created revocable tokens, an explicitly enabled network access, a protected-channel entry point placed in front of the daemon, clear refusal of a missing, wrong or revoked token, and no local auto-start for a remote target. What is missing is proof at the surface the owner actually uses: the installed client in a real terminal. The engine's remote proof lives at the level of the daemon contract and the client library, and the declared real-terminal run knows only the same-machine path. Without a real-terminal scenario the product's central claim for remote use — the same work performed on the addressed daemon, and clear failure when the remote target is incomplete or refused — is unverified where the owner experiences it.

**Outcome:** The project's declared real-terminal end-to-end set contains a named scenario of its own that starts the installed client on a real terminal with an explicit remote address and access token, reaches a real running daemon through a real protected-channel entry point placed in front of it, and proves in the real terminal that the work is performed by that daemon while no local daemon is started and no local engine work serves the session (the engine's own version report for the startup identity excepted, which the startup identity shows together with the client version). The same scenario proves that a remote target missing its address or its token fails clearly in the terminal naming the missing piece and performs nothing, and that a wrong or a revoked token is refused clearly with no work performed. Every step starts from freshly reset state and has a deterministic, verifiable outcome; a step that cannot be exercised makes the scenario red rather than skipped or passed.

## Product Intent

Forgel Code is a real interactive terminal client over the daemon contract and can also address a daemon on another machine through an explicit protected address with the owner's access token. End-to-end verification is the real user experience on the full product stack, so the remote capability must be proven where the owner uses it — the installed client on a real terminal — and not only at the level of the daemon contract or of a single component.

## User Experience

In a terminal, the owner starts the installed client with the remote address and access token, types a message and sees the answer produced by the daemon on the other machine arrive in the same terminal interface, with the work recorded there and no daemon started on the owner's own machine. When the address or the token is missing, or the token is wrong or has been revoked, the client says plainly what is wrong and performs nothing; the owner does not have to look into the daemon's internals to understand the refusal.

## Roadmap

—

## Goals

- Prove in the real terminal that the installed client reaches a daemon addressed remotely and that the addressed daemon performs the work, with no local daemon started and no local engine work serving the session.
- Show the startup identity of that remote session with the logo, the client's version and the engine version taken from the engine's own version report, that report being the only direct use of the installed engine.
- Declare that proof as a named scenario of the real-terminal end-to-end run so it runs as part of the project's gate and on its own.
- Prove in the real terminal that an incomplete remote target and a wrong or revoked token fail clearly and perform nothing.
- Keep the scenario deterministic, order-independent and fully reported through the project's single progress reporting.

## Non-Goals

- Changing the client's own behaviour, its remote settings or its terminal interface; that belongs to the client repository's tasks of this release.
- Changing the daemon contract, the remote access rules, the token administration or the protected-channel model of the engine.
- Re-proving in this scenario the client behaviours already declared by the other real-terminal scenarios (slash commands, questions, interruption, resize, task decisions, long input) on the direct same-machine path.
- Re-proving at the daemon contract level the remote access, refusal and remote-target rules already declared by the declared daemon-contract end-to-end run.
- Updating the older scripted check that asserts the direct command surface between the client and the engine; this release assigns that update to another engine task.
- Creating new repositories, a client library, a Telegram bot or a web interface.
- Adding encrypted transport termination to the daemon itself or changing how the protected channel is provided.
- Any automated check that reads a documentation file.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client may run the engine binary for the engine's direct life-cycle operations (starting a local daemon when none is running, stopping it and reporting its state) and read the engine's own version report for the startup block; every client operation goes through the daemon HTTP API, and nothing else uses the engine command line. For a remote target no local daemon is started and the version report for the startup identity stays permitted. | Recorded owner question q-24b0d1eda298 and the owner's own recorded answer: "Engine binary stays for life-cycle and version only" |
| — | Network access is only behind a TLS-terminating reverse proxy: the daemon itself never terminates an encrypted connection and expects a TLS-terminating reverse proxy in front of it, reached by an explicit protected address and an access token. | Recorded owner question q-054640e167b9 and the owner's own recorded answer: network access only behind a TLS-terminating reverse proxy |
| — | Real-terminal end-to-end verification covers the main usage scenarios of the product and is mandatory. | D-019 — owner message, 2026-12-02 |
| — | Verification on stubs or simulated input does not count; the real client's terminal handling must be exercised. | D-020 — owner message, 2026-12-02 |
| — | Real-terminal end-to-end verification remains mandatory and must fail on a regression. | D-051 — recorded decision |
| — | Real-terminal end-to-end verification is mandatory and does not accept stub or simulated input as evidence. | D-071 — recorded decision |
| — | Every end-to-end scenario has a deterministic, verifiable outcome (change the criterion or remove the scenario with justification) and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | D-122 — owner message on the binding end-to-end rules |
| — | The end-to-end rules bind plans, specifications, acceptance criteria, implementation, QA, review and release audit. | D-142 — recorded restatement of D-122 |

## Functional Requirements

- **FR-1**: The project's declared real-terminal end-to-end gate includes one named scenario that runs the installed client on a real terminal against a daemon addressed remotely; the scenario can be exercised on its own and as part of the whole declared set.
- **FR-2**: The scenario starts from freshly reset state of its own, so running it alone, inside the whole set, or in another order gives the same outcome, and nothing it leaves behind changes the outcome of another scenario.
- **FR-3**: Every step of the scenario has a deterministic, verifiable outcome that does not depend on elapsed time or machine speed, and a step that cannot be exercised is reported as a named failure instead of being skipped or counted as passed.
- **FR-4**: The scenario reports its start and its finished outcome while the run is still proceeding, through the same single progress reporting every other declared scenario of the run uses.
- **FR-5**: The scenario addresses a real running daemon of this engine whose network access the owner has explicitly enabled and for which the owner has created an access token; the client's connection travels through a real protected-channel entry point in front of the daemon, and the daemon itself terminates no encrypted connection.
- **FR-6**: The installed client is started on a real terminal with the explicit remote address and access token, draws its session prompt and its startup identity there — the logo, the client's own version and the engine version named by the engine's own version report — and the message the owner types in that terminal is sent from it.
- **FR-7**: The work is performed by the remotely addressed daemon: the answer that daemon produced is shown on the terminal while it is produced, and the daemon's own recorded state shows the work as performed there. Nothing local serves the session: no local daemon is started, no engine life-cycle operation (starting a daemon, stopping it, reporting its state) is performed for it, no local access record is used or required, and no client operation is carried out through the engine's command line; the engine's own version report for the startup identity is the only direct use of the installed engine that remains permitted for a remote target.
- **FR-8**: The access token's secret appears nowhere on the terminal screen and nowhere in the run's recorded observations, while the entry point's own observations show the connection established over the verified protected channel and forwarded to the daemon.
- **FR-9**: A remote target given an address but no access token fails in the terminal with a clear error naming the missing token, and a remote target given an access token but no address fails in the terminal with a clear error naming the missing address.
- **FR-10**: With either incomplete remote target the client sends no request to the daemon, performs no work, starts no local daemon and performs no engine life-cycle operation, creates no local access record, does not carry any client operation through the engine command line, and does not fall back to the local daemon.
- **FR-11**: A request carrying a wrong access token is refused by the daemon and the client states that refusal clearly in the terminal, with no work performed.
- **FR-12**: After the owner revokes the token that had been served successfully, a later attempt from the terminal carrying that token is refused clearly by the daemon, performs no work, and the daemon keeps serving afterwards.
- **FR-13**: After the refused attempts no local daemon has been started, no engine life-cycle operation has been performed, no local access record was created or used, and the daemon's recorded state holds no new work from them; the engine's own version report for the startup identity remains the only direct use of the installed engine.
- **FR-14**: The documentation describing the real-terminal run names this scenario and states what it proves.

## User Stories

- As the owner I want to run Forgel Code from my own terminal against a daemon on another machine behind its protected endpoint, so that I see the work performed there in the same terminal interface I use every day.
- As the owner I want a plain statement when I forgot the remote address or the access token, or when my token no longer works, so that I know what to fix and nothing is started on my machine.
- As a reviewer I want the real-terminal run to fail when remote access, its refusals or the absence of a local start regress, so that the remote capability stays true in the shipped product.

## Acceptance Criteria

- **AC-1**: The declared real-terminal scenario set names the remote-daemon scenario, the scenario can be selected on its own and as part of the whole set, and the project's expectations about that set remain satisfied.
- **AC-2**: Running the scenario alone, inside the whole set and in another order yields the same outcome, and its outcome does not depend on elapsed time or machine speed.
- **AC-3**: A step that cannot be exercised turns the scenario red with the broken behaviour named, nothing is skipped or reported as passed, and the scenario's start and finished outcome appear while the run proceeds.
- **AC-4**: In the real terminal the installed client started with the explicit remote address and access token opens its session, shows its prompt and its startup identity with the logo, the client's own version and the engine version named by the engine's own version report, and sends the message the owner typed.
- **AC-5**: In the real terminal the answer shown is the one the remotely addressed daemon produced, the daemon's recorded state shows the work performed there, and the observed evidence shows the connection passing through the protected-channel entry point while the daemon terminates no encrypted connection itself.
- **AC-6**: No local daemon is started while the remote session runs, no engine life-cycle operation (starting a daemon, stopping it, reporting its state) is performed for it, no local access record is used or required, no client operation is carried out through the engine's command line, and no work is recorded locally for that session; the engine's own version report for the startup identity is the only direct use of the installed engine and the startup identity shows the engine version it names together with the client's version.
- **AC-7**: The access token's secret appears nowhere on the terminal screen and nowhere in the run's recorded observations.
- **AC-8**: With an address and no token the terminal states a clear error naming the missing token, and with a token and no address it states a clear error naming the missing address.
- **AC-9**: In both incomplete remote targets no request reaches the daemon, no work is performed, no local daemon is started and no engine life-cycle operation is performed, no local access record is created, no client operation goes through the engine's command line and no local daemon is fallen back to.
- **AC-10**: A wrong access token is refused by the daemon and the client states that refusal clearly in the terminal, with no work performed.
- **AC-11**: After the owner revokes the token that had been served, a later attempt from the terminal with that token is refused clearly, performs no work, and the daemon keeps serving.
- **AC-12**: After the refused attempts no local daemon has been started, no engine life-cycle operation has been performed, no local access record was created, and the daemon's recorded state holds no new work from them, the engine's own version report for the startup identity being the only direct use of the installed engine.
- **AC-13**: The documentation describing the real-terminal run states this scenario and what it proves; its correctness is established by reading the text.

## Work Packages

### 1. Declared real-terminal scenario with fresh reset, determinism and reported progress
- The project's declared real-terminal end-to-end gate includes one named scenario that runs the installed client on a real terminal against a daemon addressed remotely; the scenario can be exercised on its own and as part of the whole declared set.
- The scenario starts from freshly reset state of its own, so running it alone, inside the whole set, or in another order gives the same outcome, and nothing it leaves behind changes the outcome of another scenario.
- Every step of the scenario has a deterministic, verifiable outcome that does not depend on elapsed time or machine speed, and a step that cannot be exercised is reported as a named failure instead of being skipped or counted as passed.
- The scenario reports its start and its finished outcome while the run is still proceeding, through the same single progress reporting every other declared scenario of the run uses.
- The declared real-terminal scenario set names the remote-daemon scenario, the scenario can be selected on its own and as part of the whole set, and the project's expectations about that set remain satisfied.
- Running the scenario alone, inside the whole set and in another order yields the same outcome, and its outcome does not depend on elapsed time or machine speed.
- A step that cannot be exercised turns the scenario red with the broken behaviour named, nothing is skipped or reported as passed, and the scenario's start and finished outcome appear while the run proceeds.

### 2. Remote session over the protected channel performs the work, shows its startup identity, and nothing local serves it
- The scenario addresses a real running daemon of this engine whose network access the owner has explicitly enabled and for which the owner has created an access token; the client's connection travels through a real protected-channel entry point in front of the daemon, and the daemon itself terminates no encrypted connection.
- The installed client is started on a real terminal with the explicit remote address and access token, draws its session prompt and its startup identity there — the logo, the client's own version and the engine version named by the engine's own version report — and the message the owner types in that terminal is sent from it.
- The work is performed by the remotely addressed daemon: the answer that daemon produced is shown on the terminal while it is produced, and the daemon's own recorded state shows the work as performed there. Nothing local serves the session: no local daemon is started, no engine life-cycle operation (starting a daemon, stopping it, reporting its state) is performed for it, no local access record is used or required, and no client operation is carried out through the engine's command line; the engine's own version report for the startup identity is the only direct use of the installed engine that remains permitted for a remote target.
- The access token's secret appears nowhere on the terminal screen and nowhere in the run's recorded observations, while the entry point's own observations show the connection established over the verified protected channel and forwarded to the daemon.
- In the real terminal the installed client started with the explicit remote address and access token opens its session, shows its prompt and its startup identity with the logo, the client's own version and the engine version named by the engine's own version report, and sends the message the owner typed.
- In the real terminal the answer shown is the one the remotely addressed daemon produced, the daemon's recorded state shows the work performed there, and the observed evidence shows the connection passing through the protected-channel entry point while the daemon terminates no encrypted connection itself.
- No local daemon is started while the remote session runs, no engine life-cycle operation (starting a daemon, stopping it, reporting its state) is performed for it, no local access record is used or required, no client operation is carried out through the engine's command line, and no work is recorded locally for that session; the engine's own version report for the startup identity is the only direct use of the installed engine and the startup identity shows the engine version it names together with the client's version.
- The access token's secret appears nowhere on the terminal screen and nowhere in the run's recorded observations.

### 3. Incomplete remote target fails clearly and performs nothing
- A remote target given an address but no access token fails in the terminal with a clear error naming the missing token, and a remote target given an access token but no address fails in the terminal with a clear error naming the missing address.
- With either incomplete remote target the client sends no request to the daemon, performs no work, starts no local daemon and performs no engine life-cycle operation, creates no local access record, does not carry any client operation through the engine command line, and does not fall back to the local daemon.
- With an address and no token the terminal states a clear error naming the missing token, and with a token and no address it states a clear error naming the missing address.
- In both incomplete remote targets no request reaches the daemon, no work is performed, no local daemon is started and no engine life-cycle operation is performed, no local access record is created, no client operation goes through the engine's command line and no local daemon is fallen back to.

### 4. Wrong and revoked tokens are refused clearly with no work performed
- A request carrying a wrong access token is refused by the daemon and the client states that refusal clearly in the terminal, with no work performed.
- After the owner revokes the token that had been served successfully, a later attempt from the terminal carrying that token is refused clearly by the daemon, performs no work, and the daemon keeps serving afterwards.
- After the refused attempts no local daemon has been started, no engine life-cycle operation has been performed, no local access record was created or used, and the daemon's recorded state holds no new work from them; the engine's own version report for the startup identity remains the only direct use of the installed engine.
- A wrong access token is refused by the daemon and the client states that refusal clearly in the terminal, with no work performed.
- After the owner revokes the token that had been served, a later attempt from the terminal with that token is refused clearly, performs no work, and the daemon keeps serving.
- After the refused attempts no local daemon has been started, no engine life-cycle operation has been performed, no local access record was created, and the daemon's recorded state holds no new work from them, the engine's own version report for the startup identity being the only direct use of the installed engine.

### 5. The real-terminal run documentation describes the new scenario
- The documentation describing the real-terminal run names this scenario and states what it proves.
- The documentation describing the real-terminal run states this scenario and what it proves; its correctness is established by reading the text.

## End-to-end Scope

—

## Scope Boundaries

- One new named scenario in the engine's declared real-terminal end-to-end run that drives the installed client against a remotely addressed daemon.
- The scenario's declaration in the project's end-to-end set, and the project's own expectations that keep the declared scenario set in step with the scenarios the run executes.
- The remote connection through a real protected-channel entry point placed in front of a real daemon with owner-enabled network access and an owner-created access token.
- The startup identity in the remote session, showing the engine version taken from the engine's own version report together with the client's version, that report being the only direct use of the installed engine the scenario permits.
- The proof in the real terminal that the addressed daemon performs the work, and that no local daemon, no engine life-cycle operation (starting a daemon, stopping it, reporting its state), no local access record and no client operation on the engine command line serves the session.
- The clear failures for a remote target missing its address or its token, and the clear refusals for a wrong or a revoked token.
- The description of the new scenario in the documentation that describes the real-terminal run.
- Changing the client's own behaviour, its remote settings or its terminal interface; that belongs to the client repository's tasks of this release.
- Changing the daemon contract, the remote access rules, the token administration or the protected-channel model of the engine.
- Re-proving in this scenario the client behaviours already declared by the other real-terminal scenarios (slash commands, questions, interruption, resize, task decisions, long input) on the direct same-machine path.
- Re-proving at the daemon contract level the remote access, refusal and remote-target rules already declared by the declared daemon-contract end-to-end run.
- Updating the older scripted check that asserts the direct command surface between the client and the engine; this release assigns that update to another engine task.
- Creating new repositories, a client library, a Telegram bot or a web interface.
- Adding encrypted transport termination to the daemon itself or changing how the protected channel is provided.
- Any automated check that reads a documentation file.

## Risks

- The scenario depends on this release's client tasks landing first: if the installed client does not yet accept a remote address and access token over the daemon contract, the scenario cannot start it remotely, and it must go red rather than substituting a stand-in client.
- The scenario needs the sibling client repository and its client library present in the run; when one is missing the run must fail naming the missing component instead of skipping.
- The engine's version report for the startup identity is the one direct use of the installed engine permitted for a remote target; a check that forbade every engine process or every read of the installed engine would go red on a correct client, while a check that omitted the local daemon, the engine life-cycle operations, a local access record or a client operation on the engine command line would miss a regression.
- A real protected-channel entry point, a real daemon with network access enabled, token administration and a real terminal make the scenario slow and timing-sensitive; the determinism rule forces held, signalled answers rather than waits tuned to machine speed.
- Enabling network access takes effect on a daemon restart and created or revoked tokens persist in the run's engine state; an incomplete reset could make a later scenario's outcome depend on this one.
- The certificate material the protected-channel entry point uses has a validity window; once it lapses the real connection fails and the scenario goes red for a reason unrelated to the product.
- Asserting an exact error sentence would tie the scenario to the client's wording; the steps must judge that the missing piece is named and the refusal stated, so harmless rewording does not flip the outcome.
- The older scripted check that asserts the direct command surface between the client and the engine still expects that surface; if the task that owns its update does not land, the release audit sees that check fail for a reason outside this task.

## Open Questions

- None.

## Assumptions

- The installed client the real-terminal run builds is the client of the sibling client repository as delivered by this release's client tasks: it performs its operations over the daemon contract and accepts an explicit remote address and access token as settings of its invocation; the exact form of those settings is settled by the client task.
- The real-terminal run installs the client together with its client library, so the installed client can reach a daemon over the network.
- The engine already carries the remote capabilities the scenario needs — owner-created revocable access tokens, the explicit network-access setting, a real protected-channel entry point in front of the daemon, and the daemon's own life-cycle operations — so the scenario uses them rather than introducing a new mechanism.
- The installed engine stays present in the run, because the startup identity takes the engine version from the engine's own version report; that report is the only direct use of the installed engine the scenario permits for a remote target, as the owner's recorded answer q-24b0d1eda298 keeps it.
- The answers of the external model service are supplied deterministically from outside the product stack, as in the other real-terminal scenarios, and the installed client trusts the run's protected-channel certificate without a product change.
- The scenario uses the run's own engine state, projects and terminal display, and the daemon it addresses is stopped and its access state reset before the next scenario.
- The scenario lives alongside the other real-terminal scenarios in the engine repository's end-to-end suite, and its named declaration in the project's end-to-end set is updated with it.

## Related Documents

- tests/e2e/README.md
- docs/daemon-api.md
- environment.yaml

## Revision History

- 1.0.0 — initial specification of the real-terminal remote-daemon end-to-end scenario.
- 1.1.0 — requirements and acceptance grouped into work packages of at most four acceptance criteria each; implementation details removed from the behavioural fields.
- 1.2.0 — every work package carries a title; constraints restated as behaviour; remaining implementation wording removed from the behavioural fields.
- 1.3.0 — remaining implementation wording removed from non-goals, risks, requirements and goals (the older scripted command-surface check is described by its behaviour, not by its structure).
- 1.4.0 — contradiction with the startup identity removed: what a remote target forbids is now the local daemon, the engine life-cycle operations (starting a daemon, stopping it, reporting its state), any local access record and any client operation on the engine command line, while the engine's own version report for the startup identity stays permitted and the startup identity shows the engine version it names together with the client version; the recorded owner questions and answers q-24b0d1eda298 and q-054640e167b9 and the binding decisions D-019, D-020, D-051, D-071, D-122 and D-142 are cited instead of "none".
- 1.5.0 — every requirement and acceptance criterion grouped into five cohesive work packages of at most four acceptance criteria each, every index appearing exactly once; external dependency interface text restated without step-by-step commands or environment detail.


## Summary

Added a named `remote_daemon` scenario to the installed-client real-terminal e2e gate and declared it in `environment.yaml` (both in the full gate set and in the ordered `e2e_scenarios` selection).

The scenario:
- Starts a fresh, isolated remote engine home with a real daemon whose network access the owner explicitly enabled, creates a named access token through the engine's token CLI, and places a real TLS-terminating reverse proxy (the repository's existing proxy and certificate fixture) in front of the daemon; it verifies the daemon itself accepts no TLS handshake.
- Launches the installed client on a real terminal with the explicit remote address and access token supplied through the client's documented `FORGEL_CODE_REMOTE` / `FORGEL_CODE_TOKEN` settings and the run's certificate, then checks the prompt, startup identity (logo, client version, engine version from the engine's own version report), remote project resolution, typed message, answer shown in the terminal, model request carrying the message, and the remote daemon's own recorded conversation plus completed agent event.
- Proves nothing local serves the session: no local daemon, no local access record, no client engine life-cycle invocation (only the engine's version report), and no locally recorded work.
- Verifies the protected-channel entry point's observations (verified TLS handshake, forwarded handshake and say requests, no handshake errors).
- Exercises, in separate real terminals, an address-only target naming the missing token, a token-only target naming the missing address, a wrong token, and the token after owner revocation; checks clear terminal errors/refusals, no daemon request or work for incomplete targets, refusal forwarded by the daemon for wrong/revoked tokens, no local start/access/lifecycle, the daemon still serving afterwards, and no new remote work.
- Checks the access token's secret appears nowhere in observed terminal screens or recorded observations.
- Resets all of its own remote state and processes before finishing, and reports through the existing scenario progress path.

Updated the real-terminal gate documentation (`tests/e2e/README.md`), the environment gate contract description, and the driver module docstring to name the scenario and state what it proves. Added unit tests for the scenario declaration, missing-piece and refusal judgements, secret scanning, protected-channel evidence, engine-use restriction, loopback and local-access helpers.

Verification: ran the new unit tests and the related gate tests (59 tests passing), compileall, and exercised the new scenario through the declared real-terminal driver on its own and paired with `enter_send` in both orders (all green).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `environment.yaml`
- `tests/e2e/README.md`
- `tests/e2e/run_client_terminal_e2e.py`
- `tests/e2e/terminal_driver.py`
- `tests/test_client_terminal_remote.py`

## Commands

- `["printenv", "FORGEL_REPO_CODE", "FORGEL_REPO_SDK"]` → exit 1
- `["ls", "-d", "/Users/okalistratov/Documents/sites/code", "/Users/okalistratov/Documents/sites/sdk", "/Users/okalistratov/Documents/sites/metaharness"]` → exit 0
- `["grep", "-rnE", "FORGEL_CODE_REMOTE|FORGEL_CODE_TOKEN|FORGEL_DAEMON_ADDRESS|FORGEL_DAEMON_TOKEN|--remote|--token|remote", "/Users/okalistratov/Documents/sites/code/forgel_code"]` → exit 0
- `["grep", "-rnE", "SSL_CERT_FILE|SSL_CERT_DIR|ca_file|cafile|FORGEL_CODE_CA|FORGEL_CA|verify", "/Users/okalistratov/Documents/sites/code/forgel_code"]` → exit 1
- `["grep", "-nE", "def |remote|--remote|--token|interactive|start|version|identity|banner|logo|FORGEL_CODE|FORGEL_ENGINE|daemon|ensure|status", "/Users/okalistratov/Documents/sites/code/forgel_code/cli.py"]` → exit 0
- `["grep", "-rnE", "def |remote|error|print|exit|prompt|logo|identity|FORGEL_ENGINE|daemon|token|message|main", "/Users/okalistratov/Documents/sites/code/forgel_code/interactive.py"]` → exit 0
- `["grep", "-rnE", "-C", "8", "startup_failure|settings\\.error|refusal|ensure_daemon|def run\\(", "/Users/okalistratov/Documents/sites/code/forgel_code/interactive.py"]` → exit 0
- `["grep", "-rnE", "-C", "10", "def __init__|remote_error|resolve\\(", "/Users/okalistratov/Documents/sites/code/forgel_code/daemon.py"]` → exit 0
- `["grep", "-n", "--home", "src/forgel/client.py"]` → exit 2
- `["grep", "-rnE", "-C", "4", "version|subprocess|FORGEL_ENGINE|argv|daemon", "/Users/okalistratov/Documents/sites/code/forgel_code/engine.py"]` → exit 0
- `["python3", "-m", "unittest", "-v", "tests.test_client_terminal_remote", "tests.test_client_terminal_gate"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_client_terminal_remote", "tests.test_client_terminal_gate"]` → exit 0
- `["which", "Xvfb", "xterm"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=remote_daemon", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["grep", "-rnE", "redacted|scrub|supplied without|remote address is missing", "/Users/okalistratov/Documents/sites/code/forgel_code/remote.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=remote_daemon", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 1
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=remote_daemon", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=remote_daemon,enter_send", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "forgel.test_wrapper", "--adapter", "forgel-e2e", "--", "env", "FORGEL_E2E_SCENARIOS=enter_send,remote_daemon", "PYTHONPATH=src", "python3", "tests/e2e/run_client_terminal_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_remote", "tests.test_client_terminal_gate", "tests.test_client_path_gate", "tests.test_client_terminal_behaviours", "tests.test_client_terminal_decisions", "tests.test_client_terminal_identity", "tests.test_client_terminal_project_modes", "tests.test_client_terminal_resume", "tests.test_client_terminal_verify", "tests.test_client_terminal_work_state"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_remote", "tests.test_client_terminal_gate", "tests.test_client_path_gate"]` → exit 0
- `["python3", "-m", "compileall", "-q", "-x", "templates", "src", "tests"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_client_terminal_remote"]` → exit 0

## Final Test Output

```
running tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record", "type": "test_start"}
passed tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record (0.002s)
running tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record
FORGEL_TEST_EVENT {"duration": 0.001891, "status": "passed", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_fresh_home_has_no_local_access_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record", "type": "test_start"}
passed tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000847, "status": "passed", "test": "tests.test_client_terminal_remote.LocalAccessTest.test_a_local_credential_counts_as_a_record", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised", "type": "test_start"}
running tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised
passed tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000125, "status": "passed", "test": "tests.test_client_terminal_remote.LoopbackTest.test_loopback_addresses_are_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.1e-05, "status": "passed", "test": "tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece", "type": "test_start"}
running tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct
passed tests.test_client_terminal_remote.LoopbackTest.test_the_remote_fixture_names_are_distinct (0.000s)
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece (0.001s)
FORGEL_TEST_EVENT {"duration": 0.000645, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_an_ordinary_session_screen_names_no_missing_piece", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named", "type": "test_start"}
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named (0.000s)
running tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named
FORGEL_TEST_EVENT {"duration": 6.3e-05, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_address_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.4e-05, "status": "passed", "test": "tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.6e-05, "status": "passed", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold", "type": "test_finish"}
passed tests.test_client_terminal_remote.MissingRemotePieceTest.test_the_missing_token_is_named (0.000s)
running tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds
passed tests.test_client_terminal_remote.ProtectedChannelTest.test_a_verified_forwarded_connection_holds (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 9.5e-05, "status": "passed", "test": "tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold", "type": "test_start"}
running tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold
passed tests.test_client_terminal_remote.ProtectedChannelTest.test_an_unverified_or_plain_path_does_not_hold (0.000s)
running tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal
passed tests.test_client_terminal_remote.RefusalTest.test_an_ordinary_answer_is_not_a_refusal (0.000s)
running tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised
passed tests.test_client_terminal_remote.RefusalTest.test_refusal_statements_are_recognised (0.000s)
running tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold
passed tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold (0.000s)
running tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds
FORGEL_TEST_EVENT {"duration": 0.000358, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_lifecycle_or_forbidden_invocation_does_not_hold", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.4e-05, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable", "type": "test_start"}
passed tests.test_client_terminal_remote.RemoteEngineUseTest.test_a_version_report_only_holds (0.000s)
running tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable
passed tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable (0.004s)
running tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order
FORGEL_TEST_EVENT {"duration": 0.003932, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_is_declared_and_executable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order", "type": "test_start"}
passed tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order (0.000s)
running tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "tests.test_client_terminal_remote.RemoteScenarioDeclarationTest.test_the_remote_scenario_runs_on_its_own_and_in_order", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected", "type": "test_start"}
passed tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected (0.000s)
FORGEL_TEST_EVENT {"duration": 7.1e-05, "status": "passed", "test": "tests.test_client_terminal_remote.SecretTest.test_a_secret_in_any_observation_is_detected", "type": "test_finish"}

----------------------------------------------------------------------
Ran 16 tests in 0.009s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 16, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: tests/e2e/README.md — Read the real-terminal e2e documentation referenced by the spec
- read_file: tests/e2e/run_client_terminal_e2e.py — Inspect the existing real-terminal e2e runner
- read_file: environment.yaml — Read the declared e2e gate configuration
- search_files: ^(SCENARIO|SCENARIOS|def scenario_|@scenario|SCENARIO_NAMES) @ tests/e2e/run_client_terminal_e2e.py — Locate scenario declarations and entry points
- read_file: tests/test_client_terminal_gate.py — Read the gate expectations about the declared real-terminal scenario set
- read_file: tests/e2e/client_path.py — Read shared client install/judging helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read constants, scenario list, helpers and gate structure
- read_file: tests/test_client_remote_access.py — Read existing client remote access tests
- read_file: tests/test_daemon_remote_access.py — Read existing daemon remote access tests
- read_file: tests/e2e/run_client_terminal_e2e.py — Read SCENARIOS and constants
- search_files: ^(class |def |    def ) @ tests/e2e/run_client_terminal_e2e.py — List structure of the runner
- read_file: tests/e2e/scenario_progress.py — Read the shared progress reporting module
- search_files: ^class (Steps|GateError|Fixture|Identity)|^    def (open_session|startup_identity|screen_regions|task_accept|task_send_back|__init__|close|judge) @ tests/e2e/run_client_terminal_e2e.py — Find Steps class and setup methods
- read_file: tests/e2e/run_client_terminal_e2e.py — Read main() and scenario loop
- read_file: tests/e2e/run_client_terminal_e2e.py — Read setup and scenario loop start
- read_file: tests/e2e/run_client_terminal_e2e.py — Read scenario loop tail and cleanup
- read_file: tests/e2e/run_client_terminal_e2e.py — Read Steps setup and session helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read session opening, close, environment helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read fixture, environment and daemon helpers
- read_file: tests/e2e/run_client_terminal_e2e.py — Read environment, wrapper, daemon hold/stop helpers
- read_file: tests/e2e/terminal_driver.py — Read the real terminal driver API
- search_files: FORGEL_CODE_REMOTE|FORGEL_CODE_TOKEN|FORGEL_REMOTE|FORGEL_TOKEN|FORGEL_DAEMON_ADDRESS|FORGEL_DAEMON_TOKEN @ tests — Find remote setting variable names used by the client across tests
- search_files: REMOTE|TOKEN|remote|token @ src/forgel/client_cli.py — Read the client CLI remote settings contract
- read_file: tests/e2e/run_client_terminal_e2e.py — Read bridge configuration and run_gate start
- search_files: FORGEL_CODE_REMOTE|FORGEL_CODE_TOKEN|FORGEL_REMOTE|FORGEL_TOKEN|REMOTE_ADDRESS|REMOTE_TOKEN @ . — Find the remote settings contract in sources and docs
- search_files: FORGEL_DAEMON_ADDRESS|FORGEL_DAEMON_TOKEN @ src/forgel — Read engine remote client remote settings handling
- search_files: remote|Remote|token|proxy|TLS|address @ tests/e2e/run_daemon_api_e2e.py — Locate remote scenario in the daemon API e2e gate
- search_files: ^#|remote|Remote|token|address|FORGEL @ docs/daemon-api.md — Read documented remote access contract
- search_files: remote address|remote token|access token|FORGEL_CODE_REMOTE|FORGEL_CODE_TOKEN|remote-access|--remote|--token @ docs/program — Find specs of the client tasks describing the remote invocation settings
- search_files: FORGEL_REPO_CODE|FORGEL_REPO_SDK|mounts @ environment.yaml — Read environment mount declarations
- list_files — List program control docs including specs
- read_file: environment.yaml — Read declared e2e commands and scenario names
- search_files: --remote|--token|FORGEL_CODE_|--address|remote address @ tests — Find how tests pass remote settings to clients
- search_files: --remote|--token|FORGEL_CODE_|remote address|remote target @ docs — Find documented client remote invocation
- read_file: tests/e2e/sdk_probe_client.py — Read how the SDK probe client is invoked with remote settings
- read_file: tests/e2e/client_path.py — Read engine invocation recording and judging helpers
- read_file: tests/test_client_path_gate.py — Read how client path gate judges access keys
- search_files: remote|token|address|FORGEL_CODE @ tests/scenarios — Check scenario fixtures for client remote invocation
- search_files: forgel.code|remote|token|address @ tests/e2e/run_client_e2e.py — Check cross-repo client gate invocation interface
- search_files: FORGEL_CODE_REMOTE|FORGEL_CODE_TOKEN|remote address|remote settings @ . — Search the whole repo for client remote setting names
- read_file: README.md — Read documented remote client setup
- read_file: src/forgel/remote_client.py — Read the engine's remote client contract and error texts
- search_files: forgel-code|launcher|FORGEL_CODE|REMOTE|TOKEN @ tests/e2e/run_release_session_e2e.py — Check how the release session e2e invokes the installed client
- search_files: forgel_code|forgel-code|REMOTE|remote @ tests test_client_terminal*.py — Check terminal gate tests for client remote interface references
- search_files: FORGEL_DAEMON_ADDRESS|FORGEL_DAEMON_TOKEN|FORGEL_CODE_REMOTE|FORGEL_CODE_TOKEN|remote address|remote settings|remote daemon @ PLAN.md — Search product plan for client remote invocation contract
- search_files: FORGEL_DAEMON_ADDRESS|FORGEL_DAEMON_TOKEN|FORGEL_CODE_REMOTE|FORGEL_CODE_TOKEN|remote @ docs/install.md — Search install docs for client remote configuration
- search_files: FORGEL_DAEMON_ADDRESS|FORGEL_DAEMON_TOKEN|FORGEL_CODE_REMOTE|FORGEL_CODE_TOKEN|remote address|remote target @ CHANGELOG.md — Check changelog entries for client remote settings
- read_file: tests/test_e2e.py — Read how declared e2e commands are checked by unit tests
- read_file: tests/test_e2e_policy.py — Read e2e policy tests about declared scenario sets
- search_files: ^def scenario_|^class .*Proxy|^def _tls_material|network_access|access_tokens\.|proxy @ tests/e2e/run_daemon_api_e2e.py — Locate remote scenario and proxy implementation in daemon API e2e
- read_file: tests/e2e/gate_report.py — Read gate report recording behavior
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the startup identity scenario for reuse in remote scenario
- read_file: tests/e2e/run_daemon_api_e2e.py — Read TLS material, proxy and remote client helpers
- search_files: ^class |^def |^@dataclass @ tests/e2e/run_daemon_api_e2e.py — List daemon e2e helper class/function structure
- read_file: tests/e2e/run_daemon_api_e2e.py — Read engine environment, lifecycle and scenario state helpers
- read_file: tests/e2e/run_daemon_api_e2e.py — Read remote token access scenario implementation
- read_file: tests/e2e/run_daemon_api_e2e.py — Read ScenarioState setup for real daemon and bridge
- read_file: tests/e2e/run_daemon_api_e2e.py — Read remote target validation client invocation
- search_files: forgel_code|FORGEL_CODE_REMOTE|FORGEL_CODE_TOKEN @ . — Search repo for client module or remote settings references
- run: ['printenv', 'FORGEL_REPO_CODE', 'FORGEL_REPO_SDK'] — Check whether sibling repositories are mounted for the e2e contract
- run: ['ls', '-d', '/Users/okalistratov/Documents/sites/code', '/Users/okalistratov/Documents/sites/sdk', '/Users/okalistratov/Documents/sites/metaharness'] — Check sibling repository locations used by the e2e gate
- run: ['grep', '-rnE', 'FORGEL_CODE_REMOTE|FORGEL_CODE_TOKEN|FORGEL_DAEMON_ADDRESS|FORGEL_DAEMON_TOKEN|--remote|--token|remote', '/Users/okalistratov/Documents/sites/code/forgel_code'] — Derive the client's remote invocation contract from the sibling client repository
- search_files: SSL_CERT_FILE|SSL_CERT_DIR|verify|ca_file|cafile|trusted @ tests — Find how tests make the client trust the run's certificate
- search_files: SSL_CERT_FILE|SSL_CERT_DIR|ca_file|cafile|certificate @ src/forgel — Find engine/SDK certificate trust configuration
- run: ['grep', '-rnE', 'SSL_CERT_FILE|SSL_CERT_DIR|ca_file|cafile|FORGEL_CODE_CA|FORGEL_CA|verify', '/Users/okalistratov/Documents/sites/code/forgel_code'] — Find how the client trusts a certificate for the protected channel
- run: ['grep', '-nE', 'def |remote|--remote|--token|interactive|start|version|identity|banner|logo|FORGEL_CODE|FORGEL_ENGINE|daemon|ensure|status', '/Users/okalistratov/Documents/sites/code/forgel_code/cli.py'] — Read client CLI entry contract for remote invocation and startup flow
- run: ['sed', '-n', '1,240p', '/Users/okalistratov/Documents/sites/code/forgel_code/remote.py'] — Read client remote settings and refusal contract
- run: ["grep", "-nE", "def |FORGEL_ENGINE|version|identity|remote|daemon|logo|banner|startup|prompt|error", "/Users/okalistratov/Documents/sites/code/forgel_code/interactive.py"] — Read client interactive startup and failure display contract
- search_files: ^class |^def |^    def  @ tests/e2e/terminal_driver.py — List terminal driver structure
- search_files: def stop|endpoint|daemon\.endpoint|daemon\.token|unlink|remove @ src/forgel/daemon.py — Check whether stopping a daemon removes access files
- read_file: tests/e2e/terminal_driver.py — Read Bridge answers and Terminal launch contract
- read_file: tests/e2e/terminal_driver.py — Read Terminal input and wait_for helpers
- search_files: def local_access_paths|daemon\.endpoint|daemon\.token @ src/forgel/daemon.py — Check local access files names and lifecycle
- read_file: tests/e2e/terminal_driver.py — Read Terminal launch command and lifecycle methods
- read_file: tests/e2e/terminal_driver.py — Read Terminal.wait_for contract
- search_files: def local_access_paths|def endpoint_record_path|daemon\.endpoint|daemon\.token @ src/forgel — Find access file paths for local and remote homes
- run: ['grep', '-rnE', 'def |remote|error|print|exit|prompt|logo|identity|FORGEL_ENGINE|daemon|token|message|main', '/Users/okalistratov/Documents/sites/code/forgel_code/interactive.py'] — Read client interactive startup and failure behavior contract
- run: ['grep', '-rnE', '-C', '8', 'startup_failure|settings\\.error|refusal|ensure_daemon|def run\\(', '/Users/okalistratov/Documents/sites/code/forgel_code/interactive.py'] — Read how the client displays remote refusals and startup failure
- read_file: tests/e2e/run_client_terminal_e2e.py — Read first_frame_drawn and identity parsing
- read_file: tests/e2e/run_client_terminal_e2e.py — Read identity_parts helper
- read_file: tests/e2e/run_client_terminal_e2e.py — Read decision screen pattern for standalone terminal session
- read_file: tests/e2e/client_path.py — Read invocation verdict structure and access keys helpers
- read_file: docs/daemon-api.md — Read daemon API say/projects/use semantics for remote session
- search_files: def resolve_active_project|def project_for|project-for|def select|use  @ tests/e2e/run_client_terminal_e2e.py — See how terminal scenarios rely on project selection and folder resolution
- read_file: tests/e2e/terminal_driver.py — Read model bridge answer table
- search_files: def (append|record|add_turn|history|read_turns|load|turns)|conversation @ src/forgel/conversation.py — Read how conversation turns are recorded for history assertions
- search_files: def history|history @ src/forgel/client_cli.py — Find engine history command used for state inspection
- read_file: src/forgel/daemon_http.py — Read local access files and remote access check helpers
- read_file: src/forgel/access_tokens.py — Read token creation/revocation contract
- read_file: src/forgel/daemon_config.py — Read daemon network access config helper
- run: ['python3', '-c', "import base64,json,ssl,tempfile,subprocess,pathlib; d=json.loads(pathlib.Path('tests/fixtures/remote_tls.json').read_text()); p=pathlib.Path(tempfile.mkdtemp()); c=p/'c.pem'; c.write_bytes(base64.b64decode(d['certificate'])); k=p/'k.pem'; k.write_bytes(base64.b64decode(d['key'])); print(subprocess.run(['openssl','x509','-in',str(c),'-noout','-subject','-ext','subjectAltName','-dates'],capture_output=True,text=True).stdout)"] — Read the fixture certificate hostname and validity window
- bash: python3 -c "import base64,json,pathlib,tempfile,subprocess; d=json.loads(pathlib.Path('tests/fixtures/remote_tls.json').read_text()); p=pathlib.Path(tempfile.mkdtemp()); c=p/'c.pem'; c.write_bytes(base64.b64decode(d['certificate'])); print(subprocess.run(['openssl','x509','-in',str(c),'-noout','-subject','-ext','subjectAltName','-dates'],capture_output=True,text=True).stdout)" — Inspect the TLS fixture certificate hostname and validity window
- read_file: tests/e2e/run_daemon_api_e2e.py — Read remote contract client TLS host verification setup
- read_file: tests/e2e/run_daemon_api_e2e.py — Read remote_address form used for the SDK probe
- search_files: localhost|remote_tls|SAN|subjectAltName|127\.0\.0\.1 @ tests test_*.py — Find which hostname the TLS fixture certificate covers
- read_file: tests/e2e/run_daemon_api_e2e.py — Check daemon e2e module imports and constants for reuse
- read_file: tests/e2e/run_client_terminal_e2e.py — Read Steps.close tracking of terminals
- read_file: tests/e2e/run_client_terminal_e2e.py — Read screen row regexes for work area and project rows
- search_files: WORK_AREA_ROW|PROJECT_ROW|STATE_ROW|WORK_ROW|TASK_ROW @ tests/e2e/run_client_terminal_e2e.py — Read screen regex constants
- read_file: src/forgel/conversation.py — Read conversation history entry shape for remote state assertions
- read_file: src/forgel/conversation.py — Read conversation module-level append/history helpers
- read_file: docs/daemon-api.md — Read exact HTTP paths and auth for proxy request evidence
- read_file: src/forgel/daemon.py — Verify stopping a daemon removes local access files
- read_file: src/forgel/daemon_http.py — Read read_local_access behavior for endpoint and credential
- read_file: tests/e2e/client_path.py — Read judge_engine_invocations verdict fields
- search_files: --home|daemon_command|argv|spawn|Popen @ src/forgel/daemon.py — Find daemon process command line for distinguishing homes
- search_files: daemon|--home|spawn|Popen @ src/forgel/forwarding.py — Find how forwarded auto-start launches daemon
- read_file: tests/e2e/run_client_terminal_e2e.py — Read version and status inspection helpers
- run: ['grep', '-rnE', '-C', '10', 'def __init__|remote_error|resolve\\(', '/Users/okalistratov/Documents/sites/code/forgel_code/daemon.py'] — Read client daemon construction and remote error binding for incomplete targets
- read_file: src/forgel/daemon.py — Read daemon spawn argv and environment
- search_files: Client terminal|run_client_terminal_e2e|task_accept|task_send_back|real-terminal @ tests/e2e/README.md — Locate real-terminal run description in e2e README
- read_file: tests/e2e/README.md — Read e2e README structure for documentation update
- read_file: tests/e2e/README.md — Read client terminal gate documentation to add remote scenario
- read_file: tests/e2e/README.md — Read remainder of client terminal gate documentation
- read_file: tests/e2e/run_daemon_api_e2e.py — Read how engine CLI is invoked for token administration in e2e
- search_files: token|secret|revoke @ src/forgel/cli.py — Read token create/revoke CLI output contract
- read_file: src/forgel/cli.py — Read token CLI JSON output fields
- search_files: network_access|daemon_status|def status @ src/forgel/cli.py — Read daemon status JSON fields for network access
- read_file: src/forgel/cli.py — Read daemon status output format including network access
- search_files: cli_daemon_network_enabled|cli_daemon_network_disabled|cli_daemon_status_running|cli_daemon_stopped|cli_token_created @ src/forgel/locales/en.json — Read exact daemon status text for network access
- read_file: src/forgel/cli.py — Read daemon CLI JSON handling
- search_files: json.*daemon|daemon.*json|args\.json|--json @ src/forgel/cli.py — Find JSON envelope handling for daemon commands
- search_files: daemon = subparsers|daemon\.add_argument|cmd_daemon @ src/forgel/cli.py — Read daemon subparser options
- search_files: def daemon_status|network_access @ src/forgel/daemon.py — Read daemon_status return fields
- search_files: "--json"|'--json'|add_argument\("--json" @ src/forgel — Find how --json is accepted for daemon commands
- search_files: JSON_COMMANDS|def (main|dispatch|run|forward)|daemon|version @ src/forgel/client.py — Read client command forwarding and JSON daemon handling
- read_file: src/forgel/daemon.py — Read daemon_status fields
- search_files: ^def daemon|daemon_status|network_access|--status|def _daemon @ src/forgel/client_cli.py — Read forwarded daemon lifecycle JSON output
- read_file: src/forgel/client_cli.py — Read daemon lifecycle JSON payload fields
- read_file: src/forgel/client.py — Read dispatch rule for daemon --status --json
- search_files: bridge\.(said|carried|prompts|requests|contains|answers|reset) @ tests/e2e/run_client_terminal_e2e.py — See how terminal scenarios judge model bridge activity
- read_file: tests/e2e/run_client_terminal_e2e.py — Read a simple answer scenario flow on the real terminal
- search_files: PROJECT_ROW|SELECTED_PROJECT|project_row @ tests/e2e/run_client_terminal_e2e.py — See how project row naming is verified in existing scenarios
- search_files: def projects|"projects"|kind.*projects|projects= @ src/forgel/client_cli.py — Read projects CLI JSON result shape for harness serving check
- run: ['grep', '-n', '--home', 'src/forgel/client.py'] — Check --home option on forwarded client commands
- read_file: src/forgel/client.py — Read client command parser options including home and json
- search_files: SCENARIOS|run_client_terminal_e2e @ tests test_*.py — Find tests referencing the declared terminal scenarios
- read_file: tests/test_client_path_gate.py — Read imports and tests using run_client_terminal_e2e helpers
- run: ['grep', '-rnE', '-C', '4', 'version|subprocess|FORGEL_ENGINE|argv|daemon', '/Users/okalistratov/Documents/sites/code/forgel_code/engine.py'] — Verify the client's engine version report invocation form
- edit_file: tests/e2e/terminal_driver.py — Add the remote scenario message and answer to the terminal bridge fixtures
- edit_file: tests/e2e/terminal_driver.py — Answer the remote scenario message from the external model bridge
- edit_file: tests/e2e/terminal_driver.py — Answer the remote scenario message from the external model bridge
- read_file: tests/e2e/run_client_terminal_e2e.py — Read imports before editing
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add ipaddress for the remote endpoint check
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import engine state helpers used by the remote-daemon scenario
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import invocation kinds for the remote-daemon scenario judgement
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import the remote scenario message and answer constants
- edit_file: tests/e2e/run_client_terminal_e2e.py — Reuse the real TLS-terminating reverse proxy and certificate fixture of the daemon API gate
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import engine state helpers used by the remote-daemon scenario
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import invocation kinds for the remote-daemon scenario judgement
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import the remote scenario message and answer constants
- edit_file: tests/e2e/run_client_terminal_e2e.py — Reuse the real TLS-terminating reverse proxy and certificate fixture of the daemon API gate
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import invocation kinds for the remote-daemon scenario judgement
- edit_file: tests/e2e/run_client_terminal_e2e.py — Import the remote scenario message and answer constants
- edit_file: tests/e2e/run_client_terminal_e2e.py — Reuse the real TLS-terminating reverse proxy and certificate fixture of the daemon API gate
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add Iterable for the secret observation helper
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add constants for the remote-daemon scenario
- edit_file: tests/e2e/run_client_terminal_e2e.py — Declare the remote-daemon scenario in the real-terminal set
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add testable helpers for the remote-daemon scenario checks
- search_files: self\._terminal: Terminal \| None = None|def close\(self\) -> None: @ tests/e2e/run_client_terminal_e2e.py — Locate Steps fields and close for updating terminal tracking
- read_file: tests/e2e/run_client_terminal_e2e.py — Read Steps init field block
- read_file: tests/e2e/run_client_terminal_e2e.py — Read Steps close block
- edit_file: tests/e2e/run_client_terminal_e2e.py — Track every terminal a scenario opens so it is closed
- edit_file: tests/e2e/run_client_terminal_e2e.py — Close every extra remote terminal when a scenario ends
- search_files: def _session\(|def _second_session\( @ tests/e2e/run_client_terminal_e2e.py — Locate the session helper to add the remote terminal opener
- read_file: tests/e2e/run_client_terminal_e2e.py — Read _session for insertion point
- edit_file: tests/e2e/run_client_terminal_e2e.py — Add a real-terminal opener for the remote-daemon scenario sessions
- read_file: tests/e2e/run_client_terminal_e2e.py — Find insertion point after task_send_back
- edit_file: tests/e2e/run_client_terminal_e2e.py — Implement the remote-daemon real-terminal scenario with its declared checks and cleanup
- search_files: the client used the engine executable|the same-machine client reached the daemon|one_local_daemon_served\( @ tests/e2e/run_client_terminal_e2e.py — Locate main loop per-scenario judgement to specialize for remote daemon
- read_file: tests/e2e/run_client_terminal_e2e.py — Read main loop per-scenario check block
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge the remote-daemon scenario for no local daemon, no lifecycle and no local access record
- edit_file: environment.yaml — Declare the remote-daemon scenario in the real-terminal scenario set
- read_file: environment.yaml — Read environment gate description to document the remote scenario
- edit_file: environment.yaml — Document the remote-daemon scenario in the environment gate contract
- edit_file: tests/e2e/README.md — Document the remote-daemon scenario and what it proves
- edit_file: tests/e2e/README.md — Keep the real-terminal gate overview consistent with the new remote scenario
- edit_file: tests/e2e/README.md
- read_file: tests/e2e/README.md — Verify the README isolation paragraph edit
- edit_file: tests/e2e/run_client_terminal_e2e.py — Judge that the named missing remote setting itself is named, not just another word in the message
- write_file: tests/test_client_terminal_remote.py — Add unit tests for the remote-daemon scenario declaration and helpers
- run: ['python3', '-m', 'unittest', '-v', 'tests.test_client_terminal_remote', 'tests.test_client_terminal_gate'] — Run the new remote scenario tests and the gate declaration tests
- edit_file: tests/e2e/run_client_terminal_e2e.py — Compose the forwarded request method and target as the proxy records them
- edit_file: tests/test_client_terminal_remote.py — Fix the secret helper test expectation for substring matching
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_remote', 'tests.test_client_terminal_gate'] — Re-run the remote scenario and gate declaration tests
- edit_file: tests/e2e/run_client_terminal_e2e.py — Avoid creating local conversation state while checking local recorded work
- run: ['which', 'Xvfb', 'xterm'] — Check whether the real terminal emulator is available for a live scenario run
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=remote_daemon', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Exercise the new remote-daemon scenario on the real terminal stack
- run: ['grep', '-rnE', 'redacted|scrub|supplied without|remote address is missing', '/Users/okalistratov/Documents/sites/code/forgel_code/remote.py'] — Check the client's missing-address wording and token scrubbing
- read_file: src/forgel/access_tokens.py — Read generated token secret format
- run: ["grep", "-rnE", "-C", "20", "def validate", "/Users/okalistratov/Documents/sites/code/forgel_code/remote.py"] — Read the client's missing-address validation message exactly
- read_file: tests/e2e/run_client_terminal_e2e.py — Read indicator and live state helpers to detect settled session
- edit_file: tests/e2e/run_client_terminal_e2e.py — Wait for the remote request to settle and the daemon to record its answer before judging
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=remote_daemon', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Re-run the remote-daemon scenario after waiting for the daemon to record the answer
- search_files: append_history|conversation_store\.append|conversation\.append|role="assistant"|"assistant" @ src/forgel — Find how the engine records the assistant answer in conversation state
- read_file: src/forgel/agent.py — Read where the engine appends user and assistant turns for a say request
- read_file: src/forgel/agent.py — Read the alternative say handling path and its history recording
- search_files: append_history|conversation\.append|"assistant" @ src/forgel/forwarding.py — Find whether the daemon records the assistant answer for streaming say
- search_files: append_history|conversation\.append|on_step|stream @ src/forgel/daemon_api.py — Find how the daemon API streams and records say answers
- read_file: src/forgel/client_cli.py — Read the say operation history recording for daemon-delivered messages
- read_file: src/forgel/client_cli.py — Read say handler streaming and assistant history recording
- search_files: def _record_call|def record|activity\.|ACTIVITY|activity_path|jsonl|sqlite @ src/forgel/activity.py — Read activity recording location for daemon work state
- search_files: def _record_call|_record_call\( @ src/forgel/agent.py — Read what the agent records for each handled message
- read_file: src/forgel/agent.py — Read _record_call implementation
- search_files: ^def |JOURNAL_NAME|def (record|entries|recent|begin|finish)|path @ src/forgel/activity.py — Read activity journal API and location
- search_files: def (append_event|events|list_events|project_events) @ src/forgel/ledger.py — Read ledger event API for remote work state check
- read_file: src/forgel/ledger.py — Read ledger event fields for the remote work assertion
- edit_file: tests/e2e/run_client_terminal_e2e.py — Wait for the remote daemon's recorded conversation and agent event that prove the work happened there
- edit_file: tests/e2e/run_client_terminal_e2e.py — Wait for and check the remote daemon's recorded conversation and completed agent event
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=remote_daemon', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Re-run the remote scenario checking the daemon's recorded work state
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=remote_daemon,enter_send', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the remote scenario leaves no state that breaks a following scenario
- run: ['python3', '-m', 'forgel.test_wrapper', '--adapter', 'forgel-e2e', '--', 'env', 'FORGEL_E2E_SCENARIOS=enter_send,remote_daemon', 'PYTHONPATH=src', 'python3', 'tests/e2e/run_client_terminal_e2e.py'] — Verify the remote scenario passes after a same-machine scenario in another order
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_remote', 'tests.test_client_terminal_gate', 'tests.test_client_path_gate', 'tests.test_client_terminal_behaviours', 'tests.test_client_terminal_decisions', 'tests.test_client_terminal_identity', 'tests.test_client_terminal_project_modes', 'tests.test_client_terminal_resume', 'tests.test_client_terminal_verify', 'tests.test_client_terminal_work_state'] — Run the terminal gate tests related to the changed driver and helpers
- search_files: run_client_terminal_e2e|task_send_back|real-terminal @ docs — Check for other documentation of the real-terminal run that names its scenarios
- search_files: ^lint:|^test:|flake8|ruff|pyflakes|mypy @ Makefile — Read the repository lint command to check the changed files
- read_file: Makefile — Read Makefile test and lint targets
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Run the repository lint check for syntax errors in changed files
- read_file: tests/e2e/run_client_terminal_e2e.py — Read the driver module docstring tail to describe the new scenario there too
- edit_file: tests/e2e/run_client_terminal_e2e.py — Describe the remote-daemon scenario in the driver's own module docstring
- run: ['python3', '-m', 'unittest', 'tests.test_client_terminal_remote', 'tests.test_client_terminal_gate', 'tests.test_client_path_gate'] — Re-run the remote scenario unit tests and gate tests after the final edit
- run: ['python3', '-m', 'compileall', '-q', '-x', 'templates', 'src', 'tests'] — Confirm the final source compiles cleanly
