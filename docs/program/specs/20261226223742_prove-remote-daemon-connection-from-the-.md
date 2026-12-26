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
