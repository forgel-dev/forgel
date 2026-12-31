# Task Spec: Expose settings list, get, set and unset through the daemon API

## Document Information

| Field | Value |
|-------|-------|
| Feature | Expose settings list, get, set and unset through the daemon API |
| Project | — |
| Task | `20261231181951_expose-settings-list-get-set-and-unset-t` |
| Plan | `20261231164521_the-engine-owns-one-settings-catalog-cov` |
| Repository | `main` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-31T18:19:51+00:00 |
| Source | Plan `20261231164521_the-engine-owns-one-settings-catalog-cov` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Runtime configuration of the engine is reachable only through engine command-line operations, so any client — the interactive terminal client, a remote client, a future messaging client or a third-party integrator — needs a shell command on the engine's machine to read or change a setting. The engine already publishes a versioned daemon contract with structured results and structured errors for every other client operation, but none of its operations expose the engine's runtime settings, so configuration cannot be performed over that contract and no client can present or validate configuration as the engine actually holds it.

**Outcome:** The engine serves four runtime settings operations — listing settings, reading one setting, storing a value, and removing a stored value — through its published, versioned daemon contract, with the same structured results and structured errors as every other client operation and with identical behaviour for a client on the engine's own machine and a client reaching the engine from another machine under the access the owner grants. Listing reports the engine's settings catalog with each setting's effective value, the source of that effective value and secrets masked; reading returns the same for one setting; storing validates, persists and applies a value and says when a restart is needed; removing the stored value falls back to a value supplied from outside or to the declared default. Arbitrary external names, unknown settings and invalid values are refused with documented structured errors and change nothing; secret values are never returned or echoed anywhere. The published contract documents the four operations and states the contract version they belong to in agreement with what the engine serves, and callers can configure the engine without invoking any command line.

## Product Intent

A newcomer must be able to open the Forgel Code client, understand the engine's configuration state immediately, configure it from the client, and use the product without touching configuration files or a shell. Everything the owner configures is owned and validated by the engine at runtime; the client is only the interface. This task provides the engine side of that intent: one settings catalog, one validation, one secret store, reachable at runtime through the daemon contract every client already speaks, locally and remotely alike (owner request §2.1–2.5; D-173, D-175).

## User Experience

A client of the daemon — the interactive terminal client, a remote client on another machine with an owner-created access token, a library user or a third-party integrator — reads the engine's settings and sees, per setting, its name, type, default, scope, description, whether it is secret, whether a change needs a restart, the external names that can override it, the effective value, and where that value comes from. When a value is supplied from outside the engine's stored configuration and overrides a stored value, the client sees that outside source as the effective source and the stored value beneath it. Storing a value the engine validates is accepted and reported back with the new effective value, or with a statement that a restart is required. Secrets show only presence, source and a masked value; their content is never shown again after it has been stored. A mistyped setting name, an attempt to set an arbitrary external name, or a value of the wrong shape is answered with a clear, structured explanation naming what is wrong, nothing changes, and the engine keeps serving.

## Roadmap

—

## Goals

- Engine configuration is readable and changeable through the engine's published daemon contract, with no shell command needed.
- The engine, not the client, owns the catalog, the validation, the precedence, the restart requirement and the secret storage behind these operations.
- A client learns from one call what each setting is, what value is effective, where that value comes from, whether the value is secret, and whether changing it needs a restart.
- Misconfiguration and mistyped names are refused clearly and change nothing; nothing is ever silently stored.
- Secret content never leaves the engine's secret store through these operations.
- The published contract and the contract version statement agree with what the engine serves.

## Non-Goals

- The Forgel Code settings panel, its text subcommands and its command-line configuration command (separate tasks).
- The unconfigured-engine state, the transition after a model key is set, and the explanation of a key and endpoint pair that does not work (separate task).
- Settings that decide which engine or daemon a client talks to, or where the engine is installed, and any connection command (D-167).
- Removing or changing the engine's existing command-line configuration commands.
- The client library that carries the daemon contract in its own repository, and the client application repository.
- Rewriting documentation outside the daemon contract text, and any automated check that reads documentation text (D-123).
- Adding settings the engine does not read, and listing values used only for testing.
- Changing the behaviour of existing client operations or withdrawing contract versions previously supported.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-175: the engine owns one settings catalog of every runtime setting it reads — canonical name, value type and validation, default, scope (engine-wide, project or secret), description, secret flag, immediate-or-restart, and the override names the engine already understands; only catalog settings can be set and arbitrary names are rejected; values used only for testing are not in the catalog; precedence stays outside value over stored value over default, an outside override is shown, a restart-requiring setting says so, and secrets live in the engine's secret store and are never returned, echoed or written into the conversation or its history. | Owner request sections 2.1–2.3, recorded as D-175 |
| — | D-166: configured means a model key is present; defaults or stored values for endpoint and model name suffice and all other settings are optional. | Owner request Decisions section and sections 2.6–2.7, recorded as D-166 |
| — | D-167: bootstrap and connection settings stay outside configuration and no connection command is added. | Owner request section 2.4, recorded as D-167 |
| — | D-173: the client is only the interface — it never reads or writes configuration files and never sets its own process environment; every configuration read and write goes through the engine's runtime settings operations through the client library. | Owner request section 2.5 and Product intent, recorded as D-173 |
| — | D-174: this is one request covering the current engine repository and the client repository. | Owner request opening paragraph, recorded as D-174 |
| — | D-162: changes concern the client mainly, and engine changes are permitted where they are needed. | Recorded owner message D-162 |
| — | D-123: automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Recorded owner decision D-123 |
| — | D-142: end-to-end scenarios have deterministic verifiable outcomes and state is fully reset between scenarios or groups. | Recorded owner decision D-142 |

## Functional Requirements

- **FR-1**: The engine serves four runtime settings operations through its published daemon contract: listing all settings, reading one setting, storing a value for one setting, and removing the stored value of one setting.
- **FR-2**: Each of the four operations is answered like every other client operation of that contract: one structured result naming the contract version for an accepted request, and a documented structured error outcome for a refused one.
- **FR-3**: The four operations behave the same for a client running on the engine's own machine and for a client reaching the engine from another machine under the access the owner already grants to client operations; the same request receives the same content and the same refusal, subject only to those access rules.
- **FR-4**: Callers can read and change engine settings through the contract without invoking any engine command line, and a client of a contract version supported before this change keeps being served with its operations unchanged.
- **FR-5**: Listing returns every setting the engine's settings catalog declares, each with its canonical name, value type and validation rule, declared default, scope (engine-wide, project or secret), description, whether the value is secret, whether a change applies at once or only after a restart, and the external override names the engine already understands for it; settings the engine does not read and values used only for testing never appear.
- **FR-6**: Listing and reading report the effective value of each setting and the source of that effective value under the engine's unchanged precedence — a value supplied from outside the stored configuration over a stored value over the declared default — and when such an outside value overrides a stored value, both that source as the effective one and the stored value beneath it are visible.
- **FR-7**: Settings that decide which engine or daemon a client talks to, or where the engine is installed, are not settings of this catalog and cannot be read or changed through these operations.
- **FR-8**: Reading one setting returns the same catalog information, effective value and source as listing does for that setting; a request naming a setting the catalog does not declare is refused with a documented structured error that names it, and no value is returned in its place.
- **FR-9**: Listing and reading settings are served without waiting behind a project's running work; a setting whose scope is a project is read and stored for the project the request names or, when none is named, for the project active in the requester's conversation, and storing a project-scoped setting when no project is available is refused with a clear structured error while listing still reports the declared default.
- **FR-10**: Storing a value is accepted only when the name is a setting the catalog declares and the value passes that setting's declared validation; an accepted change is persisted and applied, so that a later read reports the stored value and, for a setting that applies at once, the new effective value.
- **FR-11**: A request to store or to remove a value for a name the catalog does not declare — including an arbitrary name supplied from outside and a name that is only an override name of a declared setting — is refused with a documented structured error and changes nothing.
- **FR-12**: A value that fails the setting's validation is refused with a documented structured error naming the setting and the reason; nothing is stored, the previous configuration stays intact and the engine keeps serving later operations.
- **FR-13**: When the changed setting applies only after a restart, the outcome says so; when it applies at once, the outcome reports the new effective value and its source.
- **FR-14**: Removing the stored value of a declared setting deletes it so that the effective value falls back to an override supplied from outside when one is in force and otherwise to the declared default; removing a setting that has no stored value succeeds and reports the unchanged effective value and source.
- **FR-15**: A change is all or nothing: a refused or failed change leaves the stored configuration exactly as it was before, and a completed change is visible to every request that starts after it completes.
- **FR-16**: Secret settings are kept in the engine's secret store; the content of a secret is never returned by any of the four operations, never echoed in any error message or result text, and never written into the engine's records or logs by these operations.
- **FR-17**: In listing and reading, a secret setting reports only its catalog information, whether a value is present, the source of that presence (supplied from outside, secret store, or none) and a masked value; storing or removing a secret changes only its presence and source in the secret store and the reported outcome.
- **FR-18**: The published contract of the daemon operations documents the four settings operations — what each accepts, what each returns and how each refuses — to the same completeness as the other operations, states the contract version they belong to, and agrees with what the engine actually serves; the correctness of that text is established by review.

## User Stories

- As a client author, I want to list and read the engine's settings through the engine's published daemon contract, so that I can show the owner what the engine is configured with without a shell command.
- As the owner, I want to see for each setting its effective value and where that value comes from, so that I can tell a stored value from one supplied from outside.
- As the owner, I want a change that only takes effect after a restart to say so, so that I am not surprised that nothing changed yet.
- As the owner, I want a mistyped setting name or a wrong value to be refused with a clear explanation instead of being stored, so that configuration stays trustworthy.
- As the owner, I want a secret I store to be kept by the engine and never shown again, so that credentials do not leak through answers, errors or records.
- As a remote client, I want the same settings operations to work over the access the owner granted, so that configuration is not limited to the engine's own machine.
- As an integrator, I want the contract to describe these operations as completely as the others, so that I can implement a client from the contract alone.

## Acceptance Criteria

- **AC-1**: Through the published daemon contract a client lists settings, reads one setting, stores a value and removes a stored value, and each accepted request returns one structured result naming the contract version.
- **AC-2**: A client on the engine's own machine and a client reaching the engine from another machine under the access the owner grants receive the same content and the same refusal for the same settings requests, and a request the access rules refuse is refused exactly as for any other client operation.
- **AC-3**: A client speaking a contract version supported before this change is served as before, and existing client operations produce the results they produced before.
- **AC-4**: Listing returns every setting the catalog declares with its catalog information, effective value and source; no value used only for testing and no setting the engine does not read appears, and settings that decide which engine or daemon a client talks to are absent and cannot be changed.
- **AC-5**: With an outside override in force, listing reports that outside source as the effective one and shows the stored value beneath it; a setting with no override reports a stored value or the declared default as its source.
- **AC-6**: Reading one setting matches the listing for it, and reading a name the catalog does not declare is refused with a documented structured error naming it and returns no value.
- **AC-7**: Listing and reading settings complete while a long-running piece of work runs for a project, and a project-scoped setting is read and stored for the named or active project with a clear refusal when no project is available.
- **AC-8**: A valid value for a declared setting is persisted and applied: a later read reports the stored value and, for an immediately applying setting, the new effective value; a setting that applies only after a restart says so in the outcome of the change.
- **AC-9**: Storing or removing a value for an arbitrary name supplied from outside, or for a name that is only an override name of a declared setting, is refused with a documented structured error and leaves the stored configuration unchanged.
- **AC-10**: A value that fails the setting's validation is refused with a documented structured error naming the setting and the reason, nothing is stored, the previous configuration stays intact and later operations are still served.
- **AC-11**: Removing a stored value falls back to an override supplied from outside when one is in force and otherwise to the declared default; removing a setting that has no stored value succeeds and reports the unchanged effective value and source.
- **AC-12**: The content of a secret setting appears in no result, no error message, no engine record and no log of the four operations; listing and reading report only catalog information, presence, source and a masked value.
- **AC-13**: Storing a secret setting puts the value in the engine's secret store and changes only the reported presence and source; removing it removes it from the secret store and reports it absent unless an override supplied from outside is in force.
- **AC-14**: Review of the published contract finds the four settings operations documented — accepted inputs, returned content and refusal outcomes — to the same completeness as the other operations, stating the contract version they belong to and matching what the engine serves.

## Work Packages

### 1. The four settings operations on the published daemon contract
- The engine serves four runtime settings operations through its published daemon contract: listing all settings, reading one setting, storing a value for one setting, and removing the stored value of one setting.
- Each of the four operations is answered like every other client operation of that contract: one structured result naming the contract version for an accepted request, and a documented structured error outcome for a refused one.
- The four operations behave the same for a client running on the engine's own machine and for a client reaching the engine from another machine under the access the owner already grants to client operations; the same request receives the same content and the same refusal, subject only to those access rules.
- Callers can read and change engine settings through the contract without invoking any engine command line, and a client of a contract version supported before this change keeps being served with its operations unchanged.
- Through the published daemon contract a client lists settings, reads one setting, stores a value and removes a stored value, and each accepted request returns one structured result naming the contract version.
- A client on the engine's own machine and a client reaching the engine from another machine under the access the owner grants receive the same content and the same refusal for the same settings requests, and a request the access rules refuse is refused exactly as for any other client operation.
- A client speaking a contract version supported before this change is served as before, and existing client operations produce the results they produced before.

### 2. What listing and reading report
- Listing returns every setting the engine's settings catalog declares, each with its canonical name, value type and validation rule, declared default, scope (engine-wide, project or secret), description, whether the value is secret, whether a change applies at once or only after a restart, and the external override names the engine already understands for it; settings the engine does not read and values used only for testing never appear.
- Listing and reading report the effective value of each setting and the source of that effective value under the engine's unchanged precedence — a value supplied from outside the stored configuration over a stored value over the declared default — and when such an outside value overrides a stored value, both that source as the effective one and the stored value beneath it are visible.
- Settings that decide which engine or daemon a client talks to, or where the engine is installed, are not settings of this catalog and cannot be read or changed through these operations.
- Reading one setting returns the same catalog information, effective value and source as listing does for that setting; a request naming a setting the catalog does not declare is refused with a documented structured error that names it, and no value is returned in its place.
- Listing and reading settings are served without waiting behind a project's running work; a setting whose scope is a project is read and stored for the project the request names or, when none is named, for the project active in the requester's conversation, and storing a project-scoped setting when no project is available is refused with a clear structured error while listing still reports the declared default.
- Listing returns every setting the catalog declares with its catalog information, effective value and source; no value used only for testing and no setting the engine does not read appears, and settings that decide which engine or daemon a client talks to are absent and cannot be changed.
- With an outside override in force, listing reports that outside source as the effective one and shows the stored value beneath it; a setting with no override reports a stored value or the declared default as its source.
- Reading one setting matches the listing for it, and reading a name the catalog does not declare is refused with a documented structured error naming it and returns no value.
- Listing and reading settings complete while a long-running piece of work runs for a project, and a project-scoped setting is read and stored for the named or active project with a clear refusal when no project is available.

### 3. Storing and removing values
- Storing a value is accepted only when the name is a setting the catalog declares and the value passes that setting's declared validation; an accepted change is persisted and applied, so that a later read reports the stored value and, for a setting that applies at once, the new effective value.
- A request to store or to remove a value for a name the catalog does not declare — including an arbitrary name supplied from outside and a name that is only an override name of a declared setting — is refused with a documented structured error and changes nothing.
- A value that fails the setting's validation is refused with a documented structured error naming the setting and the reason; nothing is stored, the previous configuration stays intact and the engine keeps serving later operations.
- When the changed setting applies only after a restart, the outcome says so; when it applies at once, the outcome reports the new effective value and its source.
- Removing the stored value of a declared setting deletes it so that the effective value falls back to an override supplied from outside when one is in force and otherwise to the declared default; removing a setting that has no stored value succeeds and reports the unchanged effective value and source.
- A change is all or nothing: a refused or failed change leaves the stored configuration exactly as it was before, and a completed change is visible to every request that starts after it completes.
- A valid value for a declared setting is persisted and applied: a later read reports the stored value and, for an immediately applying setting, the new effective value; a setting that applies only after a restart says so in the outcome of the change.
- Storing or removing a value for an arbitrary name supplied from outside, or for a name that is only an override name of a declared setting, is refused with a documented structured error and leaves the stored configuration unchanged.
- A value that fails the setting's validation is refused with a documented structured error naming the setting and the reason, nothing is stored, the previous configuration stays intact and later operations are still served.
- Removing a stored value falls back to an override supplied from outside when one is in force and otherwise to the declared default; removing a setting that has no stored value succeeds and reports the unchanged effective value and source.

### 4. Secrets
- Secret settings are kept in the engine's secret store; the content of a secret is never returned by any of the four operations, never echoed in any error message or result text, and never written into the engine's records or logs by these operations.
- In listing and reading, a secret setting reports only its catalog information, whether a value is present, the source of that presence (supplied from outside, secret store, or none) and a masked value; storing or removing a secret changes only its presence and source in the secret store and the reported outcome.
- The content of a secret setting appears in no result, no error message, no engine record and no log of the four operations; listing and reading report only catalog information, presence, source and a masked value.
- Storing a secret setting puts the value in the engine's secret store and changes only the reported presence and source; removing it removes it from the secret store and reports it absent unless an override supplied from outside is in force.

### 5. Documented contract
- The published contract of the daemon operations documents the four settings operations — what each accepts, what each returns and how each refuses — to the same completeness as the other operations, states the contract version they belong to, and agrees with what the engine actually serves; the correctness of that text is established by review.
- Review of the published contract finds the four settings operations documented — accepted inputs, returned content and refusal outcomes — to the same completeness as the other operations, stating the contract version they belong to and matching what the engine serves.

## End-to-end Scope

—

## Scope Boundaries

- Four runtime settings operations served by the engine through its published, versioned daemon contract: list, get, set and unset.
- The same structured result envelope, the same structured error outcomes and the same access model as every other client operation, for a client on the engine's machine and for a remote client alike.
- Listing and reading that report the engine's settings catalog (name, type and validation, default, scope, description, secret flag, restart requirement, external override names) together with effective value and source, with overrides visible and secrets masked.
- Storing a value with validation, persistence and application, reporting a restart requirement when one applies; removing the stored value so the effective value falls back to an outside source or the declared default.
- Refusal of unknown settings, of arbitrary external names and of values failing validation, with documented structured errors and no change to the stored configuration.
- Secret settings kept in the engine's secret store and never returned, echoed, or written into engine records or logs by these operations.
- Bringing the published daemon contract and the contract version statement in line with the operations the engine actually serves.
- Extending the declared daemon scenarios for contract errors, contract version, local access and remote token access so they prove these operations against a real running engine.
- The Forgel Code settings panel, its text subcommands and its command-line configuration command (separate tasks).
- The unconfigured-engine state, the transition after a model key is set, and the explanation of a key and endpoint pair that does not work (separate task).
- Settings that decide which engine or daemon a client talks to, or where the engine is installed, and any connection command (D-167).
- Removing or changing the engine's existing command-line configuration commands.
- The client library that carries the daemon contract in its own repository, and the client application repository.
- Rewriting documentation outside the daemon contract text, and any automated check that reads documentation text (D-123).
- Adding settings the engine does not read, and listing values used only for testing.
- Changing the behaviour of existing client operations or withdrawing contract versions previously supported.

## Risks

- If the catalog delivered by the earlier task does not declare a restart requirement or the override names for a setting, the listing requirement cannot be met; the catalog must be completed inside this repository rather than left incomplete.
- Contract checks and the declared contract-version scenario assert the operation set and the supported versions; they must be updated for the added operations without dropping or loosening their other assertions.
- Secret content can leak into a refusal message when validation echoes the rejected input, or into an engine record or log written while handling the request; a single echo breaks the never-returned requirement.
- A change that persists a value before applying it can leave the applied and stored values out of step when applying fails; the all-or-nothing requirement is easy to miss on the failure path.
- Concurrent changes from two clients to the same stored configuration can interleave; persistence must stay atomic and the last completed change must be the one later reads report.
- Declaring the local and remote access scenarios runs heavier real-daemon scenarios; narrowing the declaration too far would hide a regression in remote parity, while widening it too far tests behaviour this task does not change.
- Because the client side of configuration is a separate task, the engine operations could be built without a real caller; the declared daemon scenarios are the only proof here that a real client against a real running engine can configure it.

## Open Questions

- None.

## Assumptions

- The engine-side settings catalog and secret store are delivered by an earlier task of this same release in this repository; this task exposes them through the daemon contract and may complete what the catalog declares where a requirement needs it (a restart requirement, the override names a setting understands), without adding settings the engine does not read.
- Adding the four operations is treated as an evolution of the contract version the engine already declares and supports: no new version is introduced unless every previously supported version keeps being served, so previously written clients keep working unchanged.
- A settings request may name a project; a project-scoped setting is stored for that project, or for the project active in the requester's conversation when none is named; with no project available the store is refused while listing still reports the declared default.
- Removing the stored value of a setting with nothing stored succeeds as a no-op that reports the unchanged effective value and source, rather than being refused.
- The override names a setting understands are reported as the external names an override can come from; they are not settable names, and a request naming an override name rather than the setting's own name is refused.
- The content of a secret travels in the request that stores it and is never available again afterwards; only presence, source and a masked value are reported.
- Validation of a secret setting refuses an empty value and a value that is not a single line, as the engine's secret store already does.
- Listing and reading settings address no project's work, so they do not queue behind a project's running work, while a change is serialised with other changes to the same stored configuration.

## Related Documents

- docs/daemon-api.md
- docs/engine-behaviour.md
- docs/install.md

## Revision History

- 1.0.0 — initial specification for the task that exposes the engine's runtime settings through the daemon contract.
- 1.0.1 — grouped requirements and acceptance criteria into cohesive work packages of at most four acceptance criteria each and restated every field in behavioural terms only.
- 1.0.2 — every work package carries its title.
