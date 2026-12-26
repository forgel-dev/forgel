# Task Spec: Prove the SDK against a real daemon in a declared end-to-end scenario

## Document Information

| Field | Value |
|-------|-------|
| Feature | Prove the SDK against a real daemon in a declared end-to-end scenario |
| Project | — |
| Task | `20261226141929_prove-the-sdk-against-a-real-daemon-in-a` |
| Plan | `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T14:19:29+00:00 |
| Source | Plan `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The Python SDK for the daemon API and the daemon's published HTTP contract are delivered, but nothing proves the two work together on the real stack: no declared end-to-end scenario drives a real running daemon through the SDK from a client whose only path to the daemon is the SDK, covering same-machine access with nothing configured, remote access behind a real proxy that terminates encrypted transport, every base client operation with structured results and structured errors, real-time partial output and the live work-event feed with a reconnect that opens a fresh subscription and delivers a fresh snapshot, owner questions and answers, request interruption and the protocol incompatibility statement. Without that proof a regression in the SDK, in the published contract, in the access model or in the streaming surface would reach a release unnoticed.

**Outcome:** The project's declared end-to-end set contains one new named scenario that starts from fully reset state, runs the real daemon and a real proxy terminating encrypted transport, and drives every client operation of the published contract through the real SDK from a separate client whose only path to the daemon is the SDK. The scenario proves automatic same-machine access with nothing configured by the owner, every base client operation returning a structured result and structured errors, real-time partial output of a running operation, the live work-event feed with a reconnect that opens a fresh subscription and delivers a fresh snapshot, owner questions and answers, interruption of an in-flight request, remote access by explicit protected address and owner-created token through the proxy together with the refusal of a missing or wrong token, and — for a caller that states a protocol version the daemon does not support — a clear incompatibility error raised through the SDK after that request reaches the real daemon, naming the version carried and the versions the daemon supports, with the daemon still serving afterwards. Each check reports what it observed as evidence, any broken property turns the run red naming that property, and the scenario can be selected and run on its own without changing the other declared gates.

## Product Intent

The project ships one documented, versioned daemon API contract that all clients depend on, with a trusted same-machine access path that needs no owner configuration and an explicit, token-protected remote access path that only ever carries the token over a protected channel; the SDK in its own repository is the thin client over that contract. The end-to-end proof exists so that this published surface is verified on the real stack before a release, not only against locally served stand-ins.

## User Experience

The owner keeps working with the daemon as before: the daemon's life cycle stays a direct operation of the engine, and the SDK connects to it without the owner configuring anything on the same machine, and with an explicit address and access token for a remote daemon behind the owner's own proxy. As a result of this task the owner gets a guarantee instead of a promise: a change that breaks the SDK, the published contract, the access rules, the streaming channels, questions and answers, interruption or the protocol version statement fails the declared end-to-end run before any release is published.

## Roadmap

—

## Goals

- Give the project one declared end-to-end scenario that drives the real daemon and a real proxy through the real SDK from a client whose only path to the daemon is the SDK.
- Prove automatic same-machine access with nothing configured by the owner and remote access by explicit protected address and owner-created token, including the refusal of a missing and of a wrong token.
- Prove every base client operation returning a structured result and structured errors, real-time partial output of a running operation, the live work-event feed with a rejoin that opens a fresh subscription delivering a fresh snapshot, owner questions and answers, request interruption and the protocol incompatibility error for a caller-stated unsupported version.
- Keep the scenario deterministic, order-independent and fully reset between runs, failing on any regression and naming the broken property, with the other declared gates unchanged.

## Non-Goals

- Changing the SDK library, its packaging, its installation or its surface; those belong to the project's separate SDK repository and to earlier tasks of this release.
- Adding or changing daemon API operations, error codes, the access model, token administration, protocol versioning or any other part of the published contract.
- Adding a caller-stated protocol version to the SDK in this task; that capability is delivered by an earlier task of this release and this task only exercises it.
- Making the daemon terminate encrypted transport itself or adding any new remote access path.
- Replacing, narrowing or removing the existing declared daemon API end-to-end scenarios and their checks.
- The interactive client on the SDK, the chat bot, a web interface or any other client surface.
- Checks that read documentation text; the correctness of documentation is established by review of the text.
- Any access to external services, cloud resources or container runtimes during the run.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | A separate documented daemon API layer exists — operations, results, errors, a real-time event stream, user questions and answers, request interruption and protocol versioning — and all client operations work through it. | D-111 / D-117 / D-124 (owner messages on the client–daemon refactor) |
| — | The daemon's own life cycle (start, stop, status) stays a direct operation of the engine while every client operation works through the daemon API. | D-112 / D-138 (owner message, refactor item 2) |
| — | The parameterised machine-readable engine command surface is no longer the client's entry point; client operations go through the daemon API and the SDK. | D-118 / D-127 / D-139 |
| — | An SDK for the daemon API is delivered in a separate new repository of the project. | D-113 (owner message, refactor item 3) |
| — | Same-machine access is automatic and trusted: the client obtains the per-user local credential of the engine home on the loopback listener, the owner configures no token for local use, and the trust boundary is the current operating-system user only. | Recorded owner answer q-136e7a969092 ("Loopback HTTP with an auto-issued local credential"), cited in the planner notes |
| — | Remote access exists only behind a TLS-terminating reverse proxy at an explicit address; the daemon never terminates encrypted transport itself, and the client verifies the peer before sending the token and never sends it over plaintext. | Recorded owner answer q-054640e167b9 ("Only behind a TLS-terminating reverse proxy"), cited in the planner notes |
| — | End-to-end verification is the real user experience on the full product stack; a stub, fake screen, recorded transcript, simulated input or any path bypassing the product is never acceptance evidence, and a skipped end-to-end check is never a pass. | D-019 / D-020 / D-051 / D-071 / D-112 / D-142 |
| — | Every end-to-end scenario has a deterministic, verifiable outcome, and state is fully reset between scenarios or related groups of scenarios with a reset cost proportionate to the goal. | D-122 / D-142 (binding end-to-end rules) |
| — | Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | D-023 / D-123 / D-143 |

## Functional Requirements

- **FR-1**: P1-R1: The project's declared end-to-end set includes one new named scenario that drives a real running daemon through the SDK, where the driving client is a separate program whose only path to the daemon is the SDK, and which can be selected and run on its own as well as within the whole declared set.
- **FR-2**: P1-R2: The scenario begins from fully reset state — fresh engine state, a fresh project and fresh fixture repositories, with nothing carried over — so its outcome does not depend on the order in which the declared scenarios run and every check it makes has a deterministic, verifiable outcome.
- **FR-3**: P1-R3: The scenario runs against the real components of the product stack — the real daemon, the real SDK of the project's separate SDK repository and a real proxy that terminates encrypted transport — and no substitute, recorded transcript or simulated protocol stands in for any of them; when a real component is unavailable the scenario ends red naming what was missing and neither passes nor skips.
- **FR-4**: P2-R4: With nothing configured by the owner for access, the client reaches the running daemon on the same machine through the SDK alone and completes client operations.
- **FR-5**: P2-R5: Every base client operation the published contract defines is invoked through the SDK against the real daemon and returns a structured result — success carrying its documented result content, or a structured error carrying the documented error code and message — never unstructured output and never an error without its structured code.
- **FR-6**: P2-R6: When the caller states a protocol version the daemon does not support, that request travels through the SDK alone to the real running daemon, and the SDK raises a clear incompatibility error naming the version it carried and the versions the running daemon supports; the daemon keeps serving the work in progress and the following valid requests, and the error is the refusal the running daemon produced rather than a statement formed locally by the library.
- **FR-7**: P3-R7: Through the SDK the scenario receives the partial output of a running operation as it is produced, while that operation is still running, and records that the partial output arrived before the operation's result.
- **FR-8**: P3-R8: Through the SDK the scenario receives the daemon's live work events as the work happens, then leaves the subscription and joins again; the fresh subscription first delivers a fresh snapshot of the current state of the work in scope and then the events that follow, so the client continues from that state without asking for the history separately.
- **FR-9**: P4-R9: While an operation runs, a question posed to the owner reaches the client through the SDK, the answer the client supplies through the SDK continues that operation to its result, and both a question offering a choice of options and a question accepting free text are proven.
- **FR-10**: P4-R10: An in-flight request is interrupted through the SDK: the daemon stops it, the part already delivered stays recorded, and the daemon remains available for later operations.
- **FR-11**: P5-R11: A client that addresses the daemon as a remote target with an explicit protected address and an owner-created access token reaches the daemon through the real proxy and completes client operations, and no daemon is started on the client's own machine in place of the addressed one.
- **FR-12**: P5-R12: A remote attempt through the SDK carrying no token or a token the daemon does not accept is refused with a structured error, performs nothing, leaves the daemon serving afterwards, and never reveals the token secret in any recorded observation.
- **FR-13**: P6-R13: The new scenario is named in the project's declared end-to-end set and the project's separate SDK repository is made available to the end-to-end run, while the other declared gates and scenarios keep running unchanged.
- **FR-14**: P6-R14: A regression of any proved property turns the scenario red and names that property, and each check reports what it observed as its evidence, so a green run shows the behaviour was exercised rather than assumed.

## User Stories

- As the project owner I want a declared end-to-end run that drives the real daemon through the real SDK on the real stack, so that a regression in the SDK, the published contract, the access model, streaming, questions and answers, interruption or protocol versioning fails before it can be released.
- As a client author I want the published contract to be proven through the SDK against a real daemon on the same machine with nothing to configure and remotely behind my own proxy with my own token, so that I can rely on that contract without reading engine internals.
- As the release owner I want the proof to start from reset state, to run on its own or inside the declared set, and to name the property that broke, so that its result is trustworthy evidence rather than an assertion.

## Acceptance Criteria

- **AC-1**: P1-A1: Running the new scenario alone from the declared end-to-end set ends green and reports a named check for each property it proves; judged by the declared end-to-end run narrowed to this scenario.
- **AC-2**: P1-A2: The scenario gives the same outcome when repeated and when run after the other declared scenarios, and its fresh-state reset stays proportionate to the goal it serves; judged by the scenario run and by its recorded reset observations.
- **AC-3**: P1-A3: When the project's separate SDK repository or another real component of the stack is absent, the scenario ends red naming the missing component and no check passes on a substitute; judged by the project's own checks showing that red outcome.
- **AC-4**: P2-A4: The scenario records a same-machine client completing client operations through the SDK with nothing configured for access, and fails when access would require a credential the owner has to set; judged by the declared end-to-end scenario.
- **AC-5**: P2-A5: The scenario records a structured result for every base client operation it invoked through the SDK and at least one structured refusal, and fails when an operation returns unstructured output or an error without its structured code; judged by the declared end-to-end scenario.
- **AC-6**: P2-A6: The scenario states, through the SDK's own caller-stated protocol version, a version the daemon does not support, records the incompatibility error the SDK raises after that request reached the real daemon, shows the supported versions named by that error agree with the versions the running daemon reports for itself, and shows the daemon still serving valid requests afterwards; it fails when the error is missing, when it names neither the version carried nor the versions the daemon supports, or when the error appears without the request having reached the real daemon; judged by the declared end-to-end scenario.
- **AC-7**: P3-A7: The scenario records partial output observed before the operation's final result and fails when the output arrives only together with the result; judged by the declared end-to-end scenario.
- **AC-8**: P3-A8: The scenario records live work events as they happen and then the rejoined subscription beginning with a fresh snapshot of current state followed by further events, and fails when the new subscription does not begin with a fresh snapshot; judged by the declared end-to-end scenario.
- **AC-9**: P4-A9: The scenario records the owner question arriving while the operation is in flight, the answer given through the SDK and the work continuing to its result, for both the option-choice and the free-text question, and fails when the question is not delivered or the answer does not reach the work; judged by the declared end-to-end scenario.
- **AC-10**: P4-A10: The scenario records the interruption of an in-flight request, the part already delivered and the daemon still serving afterwards, and fails when the request is not stopped; judged by the declared end-to-end scenario.
- **AC-11**: P5-A11: The scenario records the remote client completing client operations through the proxy with a valid token and no daemon started in its place, and fails when the token is sent without the peer being verified or over an unprotected channel; judged by the declared end-to-end scenario.
- **AC-12**: P5-A12: The scenario records the structured refusal of a remote attempt with a missing token and with a wrong token, the daemon serving afterwards, and the absence of the token secret from every recorded observation; judged by the declared end-to-end scenario.
- **AC-13**: P6-A13: The declared end-to-end set names the new scenario and the end-to-end run has the project's separate SDK repository available to it, while the other declared gates and scenarios are unchanged; judged by the project's own checks over the declared end-to-end set and by reading that declaration.
- **AC-14**: P6-A14: Every check reports what it observed, and a broken observation of any proved property — same-machine access, structured results, partial output, live events and the fresh snapshot on rejoining, questions and answers, interruption, remote access or the incompatibility statement for an unsupported protocol version — leaves the scenario red naming that property; judged by the project's own checks showing that red outcome.

## Work Packages

### 1. A declared real-daemon scenario driven through the SDK
- P1-R1: The project's declared end-to-end set includes one new named scenario that drives a real running daemon through the SDK, where the driving client is a separate program whose only path to the daemon is the SDK, and which can be selected and run on its own as well as within the whole declared set.
- P1-R2: The scenario begins from fully reset state — fresh engine state, a fresh project and fresh fixture repositories, with nothing carried over — so its outcome does not depend on the order in which the declared scenarios run and every check it makes has a deterministic, verifiable outcome.
- P1-R3: The scenario runs against the real components of the product stack — the real daemon, the real SDK of the project's separate SDK repository and a real proxy that terminates encrypted transport — and no substitute, recorded transcript or simulated protocol stands in for any of them; when a real component is unavailable the scenario ends red naming what was missing and neither passes nor skips.
- P1-A1: Running the new scenario alone from the declared end-to-end set ends green and reports a named check for each property it proves; judged by the declared end-to-end run narrowed to this scenario.
- P1-A2: The scenario gives the same outcome when repeated and when run after the other declared scenarios, and its fresh-state reset stays proportionate to the goal it serves; judged by the scenario run and by its recorded reset observations.
- P1-A3: When the project's separate SDK repository or another real component of the stack is absent, the scenario ends red naming the missing component and no check passes on a substitute; judged by the project's own checks showing that red outcome.

### 2. Same-machine access with nothing configured, every client operation with structured results, and the incompatibility statement
- P2-R4: With nothing configured by the owner for access, the client reaches the running daemon on the same machine through the SDK alone and completes client operations.
- P2-R5: Every base client operation the published contract defines is invoked through the SDK against the real daemon and returns a structured result — success carrying its documented result content, or a structured error carrying the documented error code and message — never unstructured output and never an error without its structured code.
- P2-R6: When the caller states a protocol version the daemon does not support, that request travels through the SDK alone to the real running daemon, and the SDK raises a clear incompatibility error naming the version it carried and the versions the running daemon supports; the daemon keeps serving the work in progress and the following valid requests, and the error is the refusal the running daemon produced rather than a statement formed locally by the library.
- P2-A4: The scenario records a same-machine client completing client operations through the SDK with nothing configured for access, and fails when access would require a credential the owner has to set; judged by the declared end-to-end scenario.
- P2-A5: The scenario records a structured result for every base client operation it invoked through the SDK and at least one structured refusal, and fails when an operation returns unstructured output or an error without its structured code; judged by the declared end-to-end scenario.
- P2-A6: The scenario states, through the SDK's own caller-stated protocol version, a version the daemon does not support, records the incompatibility error the SDK raises after that request reached the real daemon, shows the supported versions named by that error agree with the versions the running daemon reports for itself, and shows the daemon still serving valid requests afterwards; it fails when the error is missing, when it names neither the version carried nor the versions the daemon supports, or when the error appears without the request having reached the real daemon; judged by the declared end-to-end scenario.

### 3. Real-time partial output and the live work-event feed with a fresh snapshot on rejoining
- P3-R7: Through the SDK the scenario receives the partial output of a running operation as it is produced, while that operation is still running, and records that the partial output arrived before the operation's result.
- P3-R8: Through the SDK the scenario receives the daemon's live work events as the work happens, then leaves the subscription and joins again; the fresh subscription first delivers a fresh snapshot of the current state of the work in scope and then the events that follow, so the client continues from that state without asking for the history separately.
- P3-A7: The scenario records partial output observed before the operation's final result and fails when the output arrives only together with the result; judged by the declared end-to-end scenario.
- P3-A8: The scenario records live work events as they happen and then the rejoined subscription beginning with a fresh snapshot of current state followed by further events, and fails when the new subscription does not begin with a fresh snapshot; judged by the declared end-to-end scenario.

### 4. Owner questions and answers and interruption of an in-flight request
- P4-R9: While an operation runs, a question posed to the owner reaches the client through the SDK, the answer the client supplies through the SDK continues that operation to its result, and both a question offering a choice of options and a question accepting free text are proven.
- P4-R10: An in-flight request is interrupted through the SDK: the daemon stops it, the part already delivered stays recorded, and the daemon remains available for later operations.
- P4-A9: The scenario records the owner question arriving while the operation is in flight, the answer given through the SDK and the work continuing to its result, for both the option-choice and the free-text question, and fails when the question is not delivered or the answer does not reach the work; judged by the declared end-to-end scenario.
- P4-A10: The scenario records the interruption of an in-flight request, the part already delivered and the daemon still serving afterwards, and fails when the request is not stopped; judged by the declared end-to-end scenario.

### 5. Remote access through the encrypted-transport proxy and the refusals of a missing or wrong token
- P5-R11: A client that addresses the daemon as a remote target with an explicit protected address and an owner-created access token reaches the daemon through the real proxy and completes client operations, and no daemon is started on the client's own machine in place of the addressed one.
- P5-R12: A remote attempt through the SDK carrying no token or a token the daemon does not accept is refused with a structured error, performs nothing, leaves the daemon serving afterwards, and never reveals the token secret in any recorded observation.
- P5-A11: The scenario records the remote client completing client operations through the proxy with a valid token and no daemon started in its place, and fails when the token is sent without the peer being verified or over an unprotected channel; judged by the declared end-to-end scenario.
- P5-A12: The scenario records the structured refusal of a remote attempt with a missing token and with a wrong token, the daemon serving afterwards, and the absence of the token secret from every recorded observation; judged by the declared end-to-end scenario.

### 6. Declaration in the declared end-to-end set and fail-on-regression evidence
- P6-R13: The new scenario is named in the project's declared end-to-end set and the project's separate SDK repository is made available to the end-to-end run, while the other declared gates and scenarios keep running unchanged.
- P6-R14: A regression of any proved property turns the scenario red and names that property, and each check reports what it observed as its evidence, so a green run shows the behaviour was exercised rather than assumed.
- P6-A13: The declared end-to-end set names the new scenario and the end-to-end run has the project's separate SDK repository available to it, while the other declared gates and scenarios are unchanged; judged by the project's own checks over the declared end-to-end set and by reading that declaration.
- P6-A14: Every check reports what it observed, and a broken observation of any proved property — same-machine access, structured results, partial output, live events and the fresh snapshot on rejoining, questions and answers, interruption, remote access or the incompatibility statement for an unsupported protocol version — leaves the scenario red naming that property; judged by the project's own checks showing that red outcome.

## End-to-end Scope

—

## Scope Boundaries

- One new named end-to-end scenario in the project's declared end-to-end set that drives a real daemon through the real SDK from a separate client whose only path to the daemon is the SDK.
- Proof of automatic same-machine access through the SDK with nothing configured by the owner.
- Invocation of every base client operation the published contract defines, through the SDK, with a structured result for each and structured errors for refusals.
- Proof of real-time partial output of a running operation delivered through the SDK while the operation is still running.
- Proof of the live work-event feed through the SDK, including leaving and joining again with a fresh subscription that first delivers a fresh snapshot of current state and then the following events.
- Proof of owner questions and answers through the SDK, for both a question offering a choice of options and a question accepting free text, and of interruption of an in-flight request.
- Proof of remote access through the SDK over a real proxy with an explicit address and an owner-created access token, together with the structured refusal of a missing and of a wrong token.
- Proof that a caller stating a protocol version the daemon does not support receives, through the SDK alone, the clear incompatibility error naming the version carried and the versions the daemon supports, with that request reaching the real daemon and the daemon still serving afterwards.
- Naming the scenario in the project's declared end-to-end set and making the project's separate SDK repository available to the end-to-end run, without changing the other declared gates.
- Changing the SDK library, its packaging, its installation or its surface; those belong to the project's separate SDK repository and to earlier tasks of this release.
- Adding or changing daemon API operations, error codes, the access model, token administration, protocol versioning or any other part of the published contract.
- Adding a caller-stated protocol version to the SDK in this task; that capability is delivered by an earlier task of this release and this task only exercises it.
- Making the daemon terminate encrypted transport itself or adding any new remote access path.
- Replacing, narrowing or removing the existing declared daemon API end-to-end scenarios and their checks.
- The interactive client on the SDK, the chat bot, a web interface or any other client surface.
- Checks that read documentation text; the correctness of documentation is established by review of the text.
- Any access to external services, cloud resources or container runtimes during the run.

## Risks

- The scenario depends on the SDK capabilities delivered by earlier tasks of the same release — including the caller-stated protocol version — so if the reached SDK cannot carry a caller-stated protocol version the incompatibility check cannot be produced through the SDK and the scenario stays red; the correction belongs to the project's separate SDK repository and to that earlier task, never to a substitute route around the SDK.
- Making the SDK repository available to the end-to-end run changes the project's declared end-to-end requirements; the project's own checks over that declaration must stay intact and must not be weakened.
- A driving client that reaches the daemon by any path other than the SDK would let the scenario pass without proving the SDK, so the client must run where the SDK is its only path to the daemon; the unsupported protocol version must likewise be presented through the SDK and not by a crafted raw request.
- Deterministic answers supplied for the external model service must follow the real flow of the work, or the scenario becomes flaky.
- Reusing the existing proxy behaviour and encrypted-transport material couples this scenario to the existing remote scenarios, so a change there affects several scenarios at once.
- Adding another multi-step scenario lengthens the full declared end-to-end run; the scenario's runtime must stay bounded and its reset cheap.
- A local credential or token secret leaking into recorded observations would publish a secret; the observations must be checked for it.
- If the scenario reused the existing internal contract client as its driver it would prove the contract but not the SDK; the driving side must be the SDK alone.
- Because the real daemon of this release supports the protocol version the SDK speaks by default, an unsupported version exists only when the caller states one; a check that skips the caller-stated version would pass without ever exercising the incompatibility statement.

## Open Questions

- None.

## Assumptions

- The new scenario is added to the existing declared daemon API end-to-end gate alongside its current scenarios, so it is selected by name and runs together with them.
- The project's separate SDK repository is made available to the end-to-end run the same way the sibling client repository already is, and the scenario ends red naming the missing repository when it is absent.
- The external model service the daemon calls during the scenario is answered deterministically, so the run stays offline and repeatable; it is the only external call the scenario makes.
- The proxy that terminates encrypted transport runs on the same machine as the daemon and forwards to the daemon there, using the encrypted-transport material the repository already carries for its remote scenarios.
- The behaviour proven is the published contract as currently documented, including the recorded access model: automatic trusted same-machine access with nothing configured by the owner, and remote access only behind a proxy that terminates encrypted transport, with the token sent only over the verified channel.
- The SDK lets a caller state the protocol version the library carries on its requests, as delivered by an earlier task of this release; the scenario uses that caller-stated version to present a version the daemon does not support, adapts to the SDK surface rather than defining, extending or changing it, and asserts nothing about the SDK surface beyond what that task delivers.
- The running daemon reports the protocol versions it supports, so the scenario can compare the supported versions named in the incompatibility error with what the daemon reports for itself and so show the error came from the real daemon rather than being formed locally.
- The scenario's recorded observations can be judged on their own, so the project's own checks can show that a broken observation leaves the scenario red.
- The scenario's work is real but short, keeping the added runtime of the declared end-to-end set bounded.

## Related Documents

- docs/daemon-api.md
- docs/program/decisions.md

## Revision History

- 1.0.0 — initial specification of the declared end-to-end scenario that proves the SDK against a real daemon.
- 1.1.0 — grouped requirements and acceptance into cohesive work packages of at most four acceptance criteria and restated every entry as observable behaviour only.
- 1.2.0 — gave every work package a title and removed the remaining implementation wording from requirements, acceptance, constraints, goals, stories, risks and assumptions.
- 1.3.0 — aligned the protocol-version incompatibility requirement and acceptance with the capability delivered by the earlier SDK task: the caller states the protocol version the library sends, so an unsupported version reaches the real daemon through the SDK alone and the SDK raises the clear incompatibility error naming the version carried and the versions the daemon supports, produced by the real daemon and not formed locally; recorded that the check fails when the error is missing or produced without the real daemon; added the matching scope entry, constraint, assumption and risks; no other SDK surface was added and the rest of the task is unchanged.
- 1.4.0 — stated the six cohesive work packages with integer requirement and acceptance indices, each covering at most four acceptance criteria and covering every index exactly once.
