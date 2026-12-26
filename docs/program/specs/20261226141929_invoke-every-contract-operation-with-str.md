# Task Spec: Invoke every contract operation with structured results, structured errors and version checking

## Document Information

| Field | Value |
|-------|-------|
| Feature | Invoke every contract operation with structured results, structured errors and version checking |
| Project | — |
| Task | `20261226141929_invoke-every-contract-operation-with-str` |
| Plan | `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Repository | `sdk` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-26T14:19:29+00:00 |
| Source | Plan `20261226135237_a-thin-client-library-in-a-separate-new-` |
| Author | Forgel requirements writer |

## Research

—

## Overview

The daemon publishes a documented operation surface for clients, but nothing in the client library repository can call those operations and get back structured outcomes, structured failures and an agreed protocol version. A caller would have to build every request by hand, could learn what happened only from human-readable text, could silently misread a reply produced by a daemon of another protocol version, and had no way to present to a daemon a protocol version other than the one the library fixes — so the version-mismatch answer of the daemon was unreachable through the library at all.

**Outcome:** Every operation the daemon documents can be invoked through the library and returns the documented structured result with its common and operation-specific fields; every documented failure is raised as a structured error carrying the stable failure code the daemon named; the library states a protocol version on every request, checks the version the daemon reports on every reply, and reports one clear incompatibility error naming the version the request carried and the versions the daemon supports. The version carried is the one the library speaks unless the caller states another one, so a daemon that does not support a version can be met through the library and answers with its refusal, which the library turns into that same incompatibility error.

## Product Intent

The library is a thin client over one documented surface: it lets a caller invoke the daemon's whole operation set, read structured results and structured failures without parsing prose, and agree safely on the protocol version — including presenting a version a daemon may refuse. Later clients are built on exactly this surface.

## User Experience

A caller picks an operation, passes the documented parameters and receives a structured result or a structured failure. Success and failure are told apart from the structured outcome alone; a failure is handled by the stable code the daemon gave instead of by reading a message. By default the caller says nothing about protocol version and everything works; when the caller needs to present another version, it states that version for the call and the library uses it unchanged. If the daemon refuses that version — or the one the library speaks — the caller gets one explicit, understandable incompatibility error naming the version that was carried and the versions the daemon supports, instead of a confusing misreading, and the library never quietly tries another version.

## Roadmap

—

## Goals

- Make every operation the daemon documents callable through the library.
- Deliver the documented structured result with its common and operation-specific fields to the caller.
- Deliver every documented failure, including the access refusals, as a structured error carrying the daemon's stable code.
- State a protocol version on every request and check the daemon's version on every reply, reporting one clear incompatibility error.
- Let the caller state the protocol version the library carries, without changing the default, so an unsupported version can be presented to a daemon and its refusal reaches the caller as one clear incompatibility error.
- Keep the library limited to the documented operations, free of third-party runtime components and independent of the engine's internals.
- Prove operation coverage, result fields, failure codes, carrier-version behaviour and version agreement through the repository's own checks.

## Non-Goals

- Establishing the connection itself — automatic same-machine trusted access and remote address plus access token — delivered by an earlier task of this plan.
- The two streaming channels, partial output of a running operation and the live work-event stream with reconnection and a fresh subscription carrying a snapshot — a separate task of this plan.
- The dedicated question-and-answer and request-interruption surface beyond invoking those operations and returning their structured results and failures — a separate task of this plan.
- Packaging and installation of the library — an earlier task of this plan.
- Written user documentation and instructions — a separate task of this plan.
- Proving the library against a real daemon — a separate task in the engine repository.
- Changing the daemon or the operation surface it documents.
- Offering operations, parameters or result fields the daemon does not document.
- Starting, stopping or reporting on the daemon, or using the engine's command surface as an intermediary.
- Third-party runtime components, and any dependence on the engine's internals.
- An asynchronous client interface.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | The client library for the daemon's documented operation surface is delivered in its own separate repository of the project. | User decision log, D-113; restated in D-117 and D-124 |
| — | The daemon's own life cycle — starting it, stopping it and asking its status — stays a direct engine operation; all client operations go through the daemon's documented surface. | User decision log, D-112; restated in D-138 |
| — | The engine's parameterised machine-readable command surface is no longer the client's entry point: client operations go through the daemon's documented surface and the library, while the command surface keeps the daemon's life-cycle operations. | User decision log, D-118; restated in D-127 and D-139 |
| — | Same-machine access is local with an automatically issued per-user credential: the library obtains the local credential of the engine home for the current operating-system user, the owner configures no token for local use, and the trust boundary stays the current operating-system user only. | Owner answer to question q-136e7a969092, recorded in the plan notes for this planning round |
| — | Remote access exists only behind the owner's protected front end: a remote target is an explicit protected address, the daemon never terminates the protected transport itself, and the library verifies the peer's identity before sending the access token and never sends it unprotected. | Owner answer to question q-054640e167b9, recorded in the plan notes for this planning round |
| — | Engine-side administration of access tokens — creating, listing and revoking them with the secret shown once — is an engine concern outside the library's scope. | Owner answer to question q-a22cce43658b, recorded in the plan notes for this planning round |
| — | The library depends on nothing inside the engine, works only through the daemon's documented operation surface and never uses the engine's command surface as an intermediary; it does not start, stop or report on the daemon and reports a clear unavailability failure when no daemon answers. | Owner request for the client library over the daemon's documented surface (roadmap entry) and the plan notes for this planning round |
| — | Automated checks that read documentation files are forbidden; correctness of written text is established by review. | User decision log, D-123; restated as D-143 |
| — | The end-to-end rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and audit: every scenario has a deterministic verifiable outcome and state is fully reset between scenarios or groups with a reset cost proportionate to the goal. | User decision log, D-122; restated as D-142 |

## Functional Requirements

- **FR-1**: R1: The library offers a callable for every operation the daemon documents and for no operation the daemon does not document; calling one sends that operation with the parameters the caller supplied.
- **FR-2**: R2: A successful call returns the documented structured outcome of that operation — the common outcome fields (success indication, outcome kind, human-readable text, failure reason) together with every operation-specific field documented for it — as structured data, with no outcome detail reachable only through human-readable text.
- **FR-3**: R3: Success and failure are decided from the documented structured success indication alone; when an operation fails and the daemon also reports that operation's own failure result, the caller receives that result alongside the raised failure.
- **FR-4**: R4: Every documented failure category is raised as one structured error carrying the stable machine-readable failure code the daemon named and the daemon's message — malformed request, unsupported operation, invalid parameters, operation failure, interruption, forbidden, internal error, and the access refusals: unauthenticated request, untrusted peer, remote access disabled and unprotected channel.
- **FR-5**: R5: A failure code the library does not know is surfaced with the daemon's code and message unchanged instead of being collapsed into a generic failure, and additional structured detail the daemon attaches to a failure — such as the versions the daemon supports or an operation's own failure result — stays available to the caller.
- **FR-6**: R6: The library states the protocol versions it speaks on every request it sends for any operation, and this is what a caller gets without doing anything.
- **FR-7**: R7: The protocol version the daemon reports on every reply is checked before that reply's outcome is used; a version the library does not support, and a reply reporting no version at all, produce one clear incompatibility error naming the version the library speaks and the versions the daemon supports, and no part of that reply's outcome reaches the caller.
- **FR-8**: R8: The library's operation set, the parameters it accepts for each operation and the result fields it returns match the daemon's documented surface in both directions — nothing documented is missing and nothing undocumented is offered.
- **FR-9**: R9: The library reaches the daemon only through the documented operations: it never uses the engine's command surface as an intermediary, depends on nothing inside the engine beyond those operations, and requires no third-party runtime component.
- **FR-10**: R10: The caller may state the protocol version the library carries on its requests for a call; when the caller states none, the library carries the version it speaks. A caller-stated version is carried unchanged and is not rejected by the library for being one it does not itself speak, so a daemon that does not support that version can answer it.
- **FR-11**: R11: When the daemon refuses a request because it does not support the protocol version the library carried — whether that version came from the caller or from the library itself — the library raises one clear incompatibility error naming the version the request carried and the versions the daemon supports; no part of that reply's outcome reaches the caller, and the library never retries the call with or guesses another version.

## User Stories

- As the author of a client over the daemon, I want to call any documented operation through the library and read its structured result, so that I never build requests or parse prose by hand.
- As the author of a client, I want every failure, including the access refusals, to arrive as a structured error carrying the daemon's own code, so that I can react without reading the message.
- As the author of a client, I want the library to state its protocol version by default and to refuse a reply produced by an incompatible daemon with one clear error naming both versions, so that I never act on a reply I cannot understand.
- As the author of a client or a test, I want to state which protocol version the library carries on a call, so that a daemon which does not support that version answers with its refusal and I receive one clear incompatibility error naming the version carried and the versions the daemon supports.

## Acceptance Criteria

- **AC-1**: AC1 (check: repository tests): every documented operation can be invoked through the library and the callable set matches the documented operation list exactly; a missing or invented operation fails.
- **AC-2**: AC2 (check: repository tests): a successful call exposes the common outcome fields and every documented operation-specific field of that operation as structured data; a missing field, or a field reachable only by reading human-readable text, fails.
- **AC-3**: AC3 (check: repository tests): success and failure are told apart from the structured success indication alone, and a failed operation that reports its own failure result exposes that result alongside the raised failure.
- **AC-4**: AC4 (check: repository tests): each documented failure category — malformed request, unsupported operation, invalid parameters, operation failure, interruption, forbidden, internal error, and the four access refusals — arrives as a structured error whose code equals the code the daemon named; a category surfacing as prose or as a generic failure fails.
- **AC-5**: AC5 (check: repository tests): a failure code the library does not know, and every additional structured detail the daemon attaches to a failure, reach the caller unchanged.
- **AC-6**: AC6 (check: repository tests): no outcome is decided from human-readable text — classification holds when the text is empty or contradicts the structured indication, and the daemon's message reaches the caller unchanged.
- **AC-7**: AC7 (check: repository tests): every request sent for every operation states the protocol version the library speaks, and a call in which the caller states no version behaves exactly as before the version-stating capability existed.
- **AC-8**: AC8 (check: repository tests): a reply reporting a version the library does not support, and a reply reporting no version, yield exactly one incompatibility error naming the client version and the versions the daemon supports, and no part of that reply's outcome reaches the caller.
- **AC-9**: AC9 (check: repository tests): after an incompatibility the library sends no alternative version and does not retry the operation with a guessed version.
- **AC-10**: AC10 (check: review of the delivered library): it contains no use of the engine's command surface, no dependence on the engine's internals and no third-party runtime component.
- **AC-11**: AC11 (check: repository tests): the library's operations, accepted parameters and returned result fields match the documented surface in both directions, and any addition, omission or rename fails.
- **AC-12**: AC12 (check: repository tests): for every documented operation, the protocol version the daemon receives on the request is the one the caller stated, unchanged, and is the version the library speaks when the caller stated none; the library does not substitute its own version for a caller-stated one and does not reject a version it does not itself speak.
- **AC-13**: AC13 (check: repository tests): when the daemon refuses the version the request carried — the caller-stated version or the library's own — the caller receives exactly one incompatibility error naming the carried version and the versions the daemon supports, the daemon receives no retry carrying another version, and no outcome of that reply reaches the caller.
- **AC-14**: AC14 (check: repository tests): the refusal of an unsupported version is produced against a daemon that rejects such a version, while every other operation, result and failure behaviour of the library stays green in the same run, so the new capability neither replaces nor weakens the default protocol-version agreement.

## Work Packages

### 1. Documented operation surface and parity
- R1: The library offers a callable for every operation the daemon documents and for no operation the daemon does not document; calling one sends that operation with the parameters the caller supplied.
- R8: The library's operation set, the parameters it accepts for each operation and the result fields it returns match the daemon's documented surface in both directions — nothing documented is missing and nothing undocumented is offered.
- AC1 (check: repository tests): every documented operation can be invoked through the library and the callable set matches the documented operation list exactly; a missing or invented operation fails.
- AC11 (check: repository tests): the library's operations, accepted parameters and returned result fields match the documented surface in both directions, and any addition, omission or rename fails.

### 2. Structured result of a successful operation
- R2: A successful call returns the documented structured outcome of that operation — the common outcome fields (success indication, outcome kind, human-readable text, failure reason) together with every operation-specific field documented for it — as structured data, with no outcome detail reachable only through human-readable text.
- R3: Success and failure are decided from the documented structured success indication alone; when an operation fails and the daemon also reports that operation's own failure result, the caller receives that result alongside the raised failure.
- AC2 (check: repository tests): a successful call exposes the common outcome fields and every documented operation-specific field of that operation as structured data; a missing field, or a field reachable only by reading human-readable text, fails.
- AC3 (check: repository tests): success and failure are told apart from the structured success indication alone, and a failed operation that reports its own failure result exposes that result alongside the raised failure.

### 3. Structured failures and their fidelity
- R4: Every documented failure category is raised as one structured error carrying the stable machine-readable failure code the daemon named and the daemon's message — malformed request, unsupported operation, invalid parameters, operation failure, interruption, forbidden, internal error, and the access refusals: unauthenticated request, untrusted peer, remote access disabled and unprotected channel.
- R5: A failure code the library does not know is surfaced with the daemon's code and message unchanged instead of being collapsed into a generic failure, and additional structured detail the daemon attaches to a failure — such as the versions the daemon supports or an operation's own failure result — stays available to the caller.
- AC4 (check: repository tests): each documented failure category — malformed request, unsupported operation, invalid parameters, operation failure, interruption, forbidden, internal error, and the four access refusals — arrives as a structured error whose code equals the code the daemon named; a category surfacing as prose or as a generic failure fails.
- AC5 (check: repository tests): a failure code the library does not know, and every additional structured detail the daemon attaches to a failure, reach the caller unchanged.
- AC6 (check: repository tests): no outcome is decided from human-readable text — classification holds when the text is empty or contradicts the structured indication, and the daemon's message reaches the caller unchanged.

### 4. Protocol version agreement on every request and reply
- R6: The library states the protocol versions it speaks on every request it sends for any operation, and this is what a caller gets without doing anything.
- R7: The protocol version the daemon reports on every reply is checked before that reply's outcome is used; a version the library does not support, and a reply reporting no version at all, produce one clear incompatibility error naming the version the library speaks and the versions the daemon supports, and no part of that reply's outcome reaches the caller.
- AC7 (check: repository tests): every request sent for every operation states the protocol version the library speaks, and a call in which the caller states no version behaves exactly as before the version-stating capability existed.
- AC8 (check: repository tests): a reply reporting a version the library does not support, and a reply reporting no version, yield exactly one incompatibility error naming the client version and the versions the daemon supports, and no part of that reply's outcome reaches the caller.
- AC9 (check: repository tests): after an incompatibility the library sends no alternative version and does not retry the operation with a guessed version.

### 5. Caller-stated protocol version and the daemon's refusal
- R10: The caller may state the protocol version the library carries on its requests for a call; when the caller states none, the library carries the version it speaks. A caller-stated version is carried unchanged and is not rejected by the library for being one it does not itself speak, so a daemon that does not support that version can answer it.
- R11: When the daemon refuses a request because it does not support the protocol version the library carried — whether that version came from the caller or from the library itself — the library raises one clear incompatibility error naming the version the request carried and the versions the daemon supports; no part of that reply's outcome reaches the caller, and the library never retries the call with or guesses another version.
- AC12 (check: repository tests): for every documented operation, the protocol version the daemon receives on the request is the one the caller stated, unchanged, and is the version the library speaks when the caller stated none; the library does not substitute its own version for a caller-stated one and does not reject a version it does not itself speak.
- AC13 (check: repository tests): when the daemon refuses the version the request carried — the caller-stated version or the library's own — the caller receives exactly one incompatibility error naming the carried version and the versions the daemon supports, the daemon receives no retry carrying another version, and no outcome of that reply reaches the caller.
- AC14 (check: repository tests): the refusal of an unsupported version is produced against a daemon that rejects such a version, while every other operation, result and failure behaviour of the library stays green in the same run, so the new capability neither replaces nor weakens the default protocol-version agreement.

### 6. Documented-surface-only boundary
- R9: The library reaches the daemon only through the documented operations: it never uses the engine's command surface as an intermediary, depends on nothing inside the engine beyond those operations, and requires no third-party runtime component.
- AC10 (check: review of the delivered library): it contains no use of the engine's command surface, no dependence on the engine's internals and no third-party runtime component.

## End-to-end Scope

—

## Scope Boundaries

- Calling every operation the daemon documents, with the parameters documented for each.
- Returning the documented structured result: common outcome fields plus the operation-specific fields of that operation.
- Raising every documented failure category as a structured error carrying the daemon's stable failure code and message, including the access refusals.
- Keeping additional structured detail attached to a failure and keeping failure codes the library does not know.
- Stating the protocol version the library speaks on every request for every operation, as the default when the caller states none.
- Letting the caller state which protocol version the library carries on its requests for a call, and carrying that version unchanged.
- Checking the version the daemon reports on every reply, and turning a daemon refusal of the carried version, or a reply naming no supported version, into one clear incompatibility error.
- Proving all of the above by the repository's own tests against a locally served daemon that exposes the documented operation surface.
- Establishing the connection itself — automatic same-machine trusted access and remote address plus access token — delivered by an earlier task of this plan.
- The two streaming channels, partial output of a running operation and the live work-event stream with reconnection and a fresh subscription carrying a snapshot — a separate task of this plan.
- The dedicated question-and-answer and request-interruption surface beyond invoking those operations and returning their structured results and failures — a separate task of this plan.
- Packaging and installation of the library — an earlier task of this plan.
- Written user documentation and instructions — a separate task of this plan.
- Proving the library against a real daemon — a separate task in the engine repository.
- Changing the daemon or the operation surface it documents.
- Offering operations, parameters or result fields the daemon does not document.
- Starting, stopping or reporting on the daemon, or using the engine's command surface as an intermediary.
- Third-party runtime components, and any dependence on the engine's internals.
- An asynchronous client interface.

## Risks

- The daemon's documented surface and the daemon itself may drift; a library encoding an operation shape the documentation no longer gives fails parity.
- If operation-specific result fields are handled loosely, the library may return only the common outcome and silently drop operation-specific data.
- A fixed mapping of failure codes can turn an unknown daemon code into a generic failure or lose attached detail such as the versions the daemon supports.
- Version agreement implemented only for outgoing requests would let a reply from an incompatible daemon be misread; both directions are required and a reply reporting no version counts as incompatible.
- Treating the caller-stated version as invalid because the library does not itself speak it would remove the very capability that makes the daemon's version refusal observable; the statement must be carried unchanged.
- A refusal answered by the library retrying with its own version would hide the incompatibility and could let a caller act on a reply produced under a version it did not ask for.
- Deciding an outcome from human-readable text would reintroduce exactly the fragility the structured outcome removes.
- Because the real-daemon proof belongs to a separate task, the library could pass its own checks against a locally served daemon and still diverge from the real one; that separate proof is the guard and must not be weakened.
- The connection layer delivered earlier may not expose the version the daemon reported, the version carried or the structured failure detail; if so, this task extends that internal surface without changing the behaviour it already promises.
- Covering the whole documented operation set in one step touches many shapes; partial coverage would leave a caller building requests by hand.
- Unrelated work already in progress in the same repository could be swept into this task; only the library work this task needs belongs to it.

## Open Questions

- None.

## Assumptions

- The connection layer delivered earlier in this plan establishes the authorized connection and hands the library the daemon it talks to; this task consumes that connection and specifies only operations, results, failures and version agreement.
- The daemon's published documentation of its operation surface is the single source of truth for the operation list, the parameters, the result fields, the failure codes and the protocol versions.
- The library speaks a fixed set of protocol versions chosen by itself and uses that set as the default on every request; the versions the daemon supports are read from the daemon and never assumed.
- A caller-stated protocol version is carried as the caller gave it and is not validated against the versions the library speaks, because the point of stating it is to let a daemon answer for a version the library does not itself speak.
- A refusal of the carried version is answered by the daemon before any operation runs and is turned into the same single incompatibility error whichever direction raised it, so a caller has one way to handle every version mismatch.
- The access refusals are produced by the daemon before any operation runs; the library surfaces them in the same structured failure shape as operation-level failures, so a caller has one way to handle every failure.
- A required parameter the caller leaves out is reported to the caller as the documented invalid-parameter failure rather than silently filled in; parameters the documentation marks optional take the documented defaults.
- Tests for this task run against a locally served daemon exposing the documented surface, because the real-daemon proof belongs to a separate task; this places the real-daemon run in the task that owns that surface without lowering the verification standard.
- Every documented operation is in scope, including the operation that carries the engine's own command surface through the daemon.
- The two streaming channels are out of this task's scope, so the caller-stated version is specified here for the operations this task invokes; the streaming task applies the same version agreement to its channel.

## Related Documents

- docs/daemon-api.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of the task making every documented operation callable with structured results, structured failures and protocol version agreement.
- 1.1.0 — requirements and acceptance grouped into cohesive work packages of at most four acceptance criteria each; implementation detail removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions.
- 1.2.0 — each work package carries a title; indices remain whole numbers.
- 1.3.0 — implementation detail removed from the out-of-scope entry about written user documentation.
- 1.4.0 — added the caller-facing capability to state the protocol version the library carries on its requests (the version the library speaks remains the default when the caller states none), the single incompatibility error naming the carried version and the versions the daemon supports when the daemon refuses it, the rule that no retry or guessed version follows, and matching requirements, acceptance criteria, work package and assumptions; all other scope kept stable.
