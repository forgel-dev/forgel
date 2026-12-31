# Agent Run: Expose settings list, get, set and unset through the daemon API

- Task: `20261231181951_expose-settings-list-get-set-and-unset-t`
- Status: `done`
- Repository: `main`
- Steps: 132
- Finished: 2026-12-31T19:31:25+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The four contract operation names are `settings-list`, `settings-get`, `settings-set` and `settings-unset`; the contract document is the source a client author reads, and the engine serves exactly those names.
- A setting value is sent as one text string in the `value` parameter and is validated by the setting's own declared rule; a wrongly typed `value` is refused by the common parameter rule with `invalid_params`.
- The settings operations are part of contract version 1: existing operations are unchanged and previously written clients keep being served; no new contract version is introduced.
- Settings operations are served on the daemon's supervising path: listing and reading never wait behind a project's running work, and changes are serialised with other changes to the stored configuration and are visible to every request that starts after the change completes.
- An unresolvable project id named in a settings request is refused with `invalid_params` carrying `parameter` `project` and reason `unknown_project`; a project-scoped change with no project available is refused with `invalid_params` and reason `no_project`.
- The catalog entry view gained `stored_value` and `present` so the contract can report the stored value beneath an environment override and the presence of a secret; secret content remains masked in every view, message and error.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 132
- Estimated input tokens (all calls): 25399800
- Provider input/output tokens: 31162390 / 103680
- Provider cache hit/miss tokens: 30880896 / 281494
- Estimated prompt at the end: 299294 tokens
- State: not needed

## Specification (`docs/program/specs/20261231181951_expose-settings-list-get-set-and-unset-t.md`)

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


## Summary

Implemented the four runtime settings operations of the daemon API contract — `settings-list`, `settings-get`, `settings-set` and `settings-unset` — served by the engine's own settings catalog, and brought the published contract text in line with them.

What changed:
- `src/forgel/api_settings.py` (new): daemon-side handler for the four operations. It accepts canonical catalog setting names only (an unknown name is refused as `unknown_setting`, an environment override name as `override_name`), validates values against the catalog (`invalid_value`), resolves a named project or the session's project for project-scoped settings (`no_project` when none is available, `unknown_project` for an unresolvable project id), masks secrets in every view and message, and serialises changes with a lock while reading settings directly from the catalog store. Refusals are structured `invalid_params` errors carrying the setting, the reason or the refused parameter. Results are the standard contract envelope with `kind` `settings`/`setting`, the full catalog facts, effective value and source, the stored value beneath an override, presence and `restart_required` for changes.
- `src/forgel/daemon_api.py`: added `SETTINGS_OPERATIONS`, included them in `CLIENT_OPERATIONS`, and declared their parameters (`key`, `value`, `project`, `session`). Contract version remains 1.
- `src/forgel/forwarding.py`: routes the four operations as directly served operations and as supervisor operations so listing and reading never wait behind a project's running work; changes are served on the daemon's supervising path and serialised.
- `src/forgel/settings.py`: the settings entry view now carries `stored_value` (the stored value beneath an environment override, masked for secrets) and `present`; secret values remain masked in every view.
- `docs/daemon-api.md`: documented the four operations, their parameters, result fields, the setting-object fields, the refusal outcomes and reasons, stated that they belong to contract version 1, and updated the compatibility-version and ordering sections to match what the engine serves.
- `tests/test_daemon_api_settings.py` (new): unit tests against a real running daemon over HTTP covering the four operations, contract version naming and mismatch, unknown/override names, validation refusal, missing/unknown parameters, environment override with stored value beneath, restart vs immediate changes, project scope (named, session, per-project isolation, refusal without project, unknown project), reads completing while project work holds its gate, secret masking with no leak into replies, records or logs, and remote token parity with local access.
- `tests/test_daemon_api.py`: included the settings operations in the contract operation list and schema expectations.
- `tests/e2e/run_daemon_api_e2e.py` and `tests/test_daemon_api_e2e.py`: extended the declared `contract_errors`, `protocol_version`, `http_local_access` and `http_remote_token_access` scenarios (and their fact regression tests) to prove settings refusals, contract version, local serving and remote/local parity against a real running engine.

Tests run:
- `python3 -m unittest tests.test_daemon_api_settings tests.test_daemon_api_e2e` — 59 tests passed.
- `python3 -m unittest tests.test_daemon_api` — 46 tests passed.
- `python3 -m unittest tests.test_settings_catalog` — 43 tests passed.
- `python3 -m unittest tests.test_daemon_questions_interrupt tests.test_supervisor_routing tests.test_daemon_request_failures tests.test_command_forwarding` — 71 tests passed.
- `python3 -m unittest tests.test_daemon_command_surface_gate tests.test_command_surface tests.test_client` — 79 tests passed.
- `python3 -m unittest tests.test_settings tests.test_config_store tests.test_config tests.test_daemon tests.test_daemon_event_stream` — 82 tests passed.
- `python3 -m unittest tests.test_chat_runtime` — 7 tests passed.
- The four declared daemon API e2e scenarios (`contract_errors`, `protocol_version`, `http_local_access`, `http_remote_token_access`) were also run individually against the real daemon runner and all passed.

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `docs/daemon-api.md`
- `src/forgel/api_settings.py`
- `src/forgel/daemon_api.py`
- `src/forgel/forwarding.py`
- `src/forgel/settings.py`
- `tests/e2e/run_daemon_api_e2e.py`
- `tests/test_daemon_api.py`
- `tests/test_daemon_api_e2e.py`
- `tests/test_daemon_api_settings.py`

## Commands

- `["git", "status", "--short"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'src'); from forgel import settings as s\nfor x in s.catalog():\n    print(f'{x.key:38} {x.scope:8} {x.kind:10} restart={str(x.restart):5} aliases={x.aliases}')"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'src'); from forgel import settings as s\nknown={a for x in s.catalog() for a in x.aliases}\nprint('catalog aliases:', len(known))\nfor x in s.catalog():\n    if not x.aliases: print('NOALIAS', x.key)"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'src'); from forgel import api_settings; print(sorted(api_settings.HANDLED_OPERATIONS)); print(sorted(__import__('forgel.daemon_api', fromlist=['x']).CLIENT_OPERATIONS))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_settings", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_settings_catalog", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_settings", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api.ContractOperationsTest", "tests.test_daemon_api.ContractSchemaTest", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_e2e", "-q"]` → exit 0
- `["python3", "-m", "py_compile", "tests/e2e/run_daemon_api_e2e.py", "src/forgel/api_settings.py", "src/forgel/daemon_api.py", "src/forgel/forwarding.py", "src/forgel/settings.py", "tests/test_daemon_api_settings.py"]` → exit 2
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=contract_errors", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=protocol_version", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=http_local_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["env", "PYTHONPATH=src", "FORGEL_E2E_SCENARIOS=http_remote_token_access", "python3", "tests/e2e/run_daemon_api_e2e.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_questions_interrupt", "tests.test_supervisor_routing", "tests.test_daemon_request_failures", "tests.test_command_forwarding", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_command_surface_gate", "tests.test_command_surface", "tests.test_client", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_settings", "tests.test_daemon_api_e2e", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_settings", "tests.test_config_store", "tests.test_config", "tests.test_daemon", "tests.test_daemon_event_stream", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_chat_runtime", "-q"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_settings", "tests.test_daemon_api", "tests.test_daemon_api_e2e"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project (0.146s)
FORGEL_TEST_EVENT {"duration": 0.145666, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project", "type": "test_finish"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not (0.101s)
FORGEL_TEST_EVENT {"duration": 0.100938, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs
FORGEL_TEST_EVENT {"duration": 0.131093, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs (0.131s)
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing (0.100s)
FORGEL_TEST_EVENT {"duration": 0.100164, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath (0.109s)
running tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.109457, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052356, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093241, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused (0.088s)
FORGEL_TEST_EVENT {"duration": 0.088129, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting (0.091s)
FORGEL_TEST_EVENT {"duration": 0.091498, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version (0.115s)
running tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing
FORGEL_TEST_EVENT {"duration": 0.11529, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing (0.112s)
FORGEL_TEST_EVENT {"duration": 0.111542, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals
passed tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals (0.141s)
FORGEL_TEST_EVENT {"duration": 0.141242, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.419s)
FORGEL_TEST_EVENT {"duration": 0.419247, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.425s)
FORGEL_TEST_EVENT {"duration": 0.425299, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.368s)
FORGEL_TEST_EVENT {"duration": 0.368399, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome (0.438s)
FORGEL_TEST_EVENT {"duration": 0.437788, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.138s)
FORGEL_TEST_EVENT {"duration": 0.137517, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.059s)
FORGEL_TEST_EVENT {"duration": 0.058533, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
FORGEL_TEST_EVENT {"duration": 0.108223, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.108s)
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
FORGEL_TEST_EVENT {"duration": 0.047225, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.047s)
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.580s)
FORGEL_TEST_EVENT {"duration": 0.58, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.123s)
FORGEL_TEST_EVENT {"duration": 0.123112, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.107s)
FORGEL_TEST_EVENT {"duration": 0.106554, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.223s)
FORGEL_TEST_EVENT {"duration": 0.223182, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.222s)
FORGEL_TEST_EVENT {"duration": 0.222224, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.128s)
FORGEL_TEST_EVENT {"duration": 0.127683, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.112s)
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
FORGEL_TEST_EVENT {"duration": 0.111634, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.068s)
FORGEL_TEST_EVENT {"duration": 0.06756, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.116s)
FORGEL_TEST_EVENT {"duration": 0.11567, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.013s)
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
FORGEL_TEST_EVENT {"duration": 0.012649, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.7e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (3.365s)
FORGEL_TEST_EVENT {"duration": 3.364973, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.028s)
FORGEL_TEST_EVENT {"duration": 0.02776, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object (0.379s)
FORGEL_TEST_EVENT {"duration": 0.378781, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer (0.263s)
FORGEL_TEST_EVENT {"duration": 0.263367, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text (0.372s)
FORGEL_TEST_EVENT {"duration": 0.372097, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout (0.139s)
FORGEL_TEST_EVENT {"duration": 0.139438, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint (2.905s)
FORGEL_TEST_EVENT {"duration": 2.905022, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused (0.205s)
FORGEL_TEST_EVENT {"duration": 0.205358, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener
passed tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener (0.213s)
FORGEL_TEST_EVENT {"duration": 0.212689, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start (0.206s)
FORGEL_TEST_EVENT {"duration": 0.205805, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short
passed tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short (1.081s)
FORGEL_TEST_EVENT {"duration": 1.080718, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003152, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon (0.955s)
FORGEL_TEST_EVENT {"duration": 0.95454, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time
passed tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time (0.520s)
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing
FORGEL_TEST_EVENT {"duration": 0.519914, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing (0.205s)
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.205415, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused (0.204s)
running tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private
FORGEL_TEST_EVENT {"duration": 0.203726, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private (0.138s)
FORGEL_TEST_EVENT {"duration": 0.137906, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait
passed tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait (0.507s)
FORGEL_TEST_EVENT {"duration": 0.507124, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon (0.295s)
running tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one
FORGEL_TEST_EVENT {"duration": 0.295138, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one (0.217s)
FORGEL_TEST_EVENT {"duration": 0.217174, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input (0.222s)
FORGEL_TEST_EVENT {"duration": 0.221969, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused (0.023s)
FORGEL_TEST_EVENT {"duration": 0.023043, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing (0.149s)
FORGEL_TEST_EVENT {"duration": 0.148976, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface (0.014s)
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library
FORGEL_TEST_EVENT {"duration": 0.013651, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library (0.414s)
FORGEL_TEST_EVENT {"duration": 0.414274, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_finish"}
running tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_start"}
passed tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing (0.086s)
FORGEL_TEST_EVENT {"duration": 0.086127, "status": "passed", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001567, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.009s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
FORGEL_TEST_EVENT {"duration": 0.008558, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.006s)
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
FORGEL_TEST_EVENT {"duration": 0.006482, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.002s)
FORGEL_TEST_EVENT {"duration": 0.00222, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.005s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.004556, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.005s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.005076, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003886, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.013s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.013012, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004455, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.005s)
FORGEL_TEST_EVENT {"duration": 0.00514, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004897, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003947, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003449, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression (0.004s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate
FORGEL_TEST_EVENT {"duration": 0.004381, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate (0.005s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.004875, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression (0.003s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.003416, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003644, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_finish"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004081, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions (0.004s)
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions
FORGEL_TEST_EVENT {"duration": 0.003714, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003533, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions (0.004s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building
FORGEL_TEST_EVENT {"duration": 0.003666, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005039, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run (0.004s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered
=== DAEMON API E2E ===
PASS ok
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"duration": 0.004238, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered (0.005s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract
FORGEL_TEST_EVENT {"duration": 0.005151, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066409, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_finish"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack (0.006s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names
FORGEL_TEST_EVENT {"duration": 0.006398, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names (0.006s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release
FORGEL_TEST_EVENT {"duration": 0.005795, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005717, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.004s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.004232, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.004s)
FORGEL_TEST_EVENT {"duration": 0.004285, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.004s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.004012, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.004s)
FORGEL_TEST_EVENT {"duration": 0.00359, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003689, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.027s)
FORGEL_TEST_EVENT {"duration": 0.027183, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003419, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003901, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.003s)
FORGEL_TEST_EVENT {"duration": 0.00326, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.003s)
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
FORGEL_TEST_EVENT {"duration": 0.003273, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.003s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red
FORGEL_TEST_EVENT {"duration": 0.003251, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005698, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008884, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red (0.012s)
FORGEL_TEST_EVENT {"duration": 0.012368, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources (0.004s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk
FORGEL_TEST_EVENT {"duration": 0.004352, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk (0.022s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone
FORGEL_TEST_EVENT {"duration": 0.021644, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone (0.009s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation
FORGEL_TEST_EVENT {"duration": 0.008517, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation (0.005s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared
FORGEL_TEST_EVENT {"duration": 0.005377, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007411, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared", "type": "test_finish"}

----------------------------------------------------------------------
Ran 105 tests in 18.428s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 105, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- run: ['git', 'status', '--short'] — Check the working tree state to understand what is uncommitted
- list_files — List the engine source files to locate settings and daemon API modules
- list_files — List the test files to locate settings and daemon API tests
- read_file: src/forgel/settings.py — Read the settings catalog module
- read_file: src/forgel/config_store.py — Read the config store module
- read_file: src/forgel/secrets.py — Read the secret store module
- search_files: ^(def |class |CATALOG|SECRETS_FILENAME|def catalog|def entry|def resolve|def set_value|def unset_value) @ src/forgel/settings.py — Locate key definitions in settings.py
- read_file: src/forgel/daemon_api.py — Read the daemon API module
- read_file: src/forgel/daemon_api.py — Read the rest of the daemon API contract module
- read_file: src/forgel/daemon_http.py — Read the daemon HTTP server module
- search_files: def (handle|dispatch|_dispatch|perform|execute|run_operation|op_)|CLIENT_OPERATIONS|COMMAND_OPERATION|STREAM_OPERATION @ src/forgel — Locate operation dispatch points in daemon modules
- search_files: operation @ src/forgel/daemon.py — Find operation handling in daemon.py
- read_file: src/forgel/daemon_api.py — Read the rest of the daemon API contract, request mapping
- read_file: src/forgel/forwarding.py — Read the request execution and operation dispatch in forwarding.py
- read_file: src/forgel/forwarding.py — Read the operation invocation part of _execute_request
- read_file: src/forgel/client.py — Read client.py command definitions and JSON methods
- read_file: src/forgel/daemon_api.py — Read argv_for_operation and the remaining API contract helpers
- read_file: src/forgel/api_questions.py — Read the api_questions module as a model for direct daemon handlers
- read_file: docs/daemon-api.md — Read the published daemon contract documentation
- read_file: docs/program/plans/20261231164521_the-engine-owns-one-settings-catalog-cov.md — Read the plan for the settings catalog release
- search_files: ^#{1,4}  @ docs/daemon-api.md — List sections of the daemon contract document
- read_file: tests/test_daemon_api.py — Read daemon API tests to understand contract assertions
- read_file: src/forgel/settings.py — Read the Setting dataclass definition
- read_file: src/forgel/settings.py — Read resolve, Entry, set_value, unset_value in settings.py
- read_file: src/forgel/settings.py — Read set_value and unset_value and Change helpers
- read_file: src/forgel/settings.py — Read catalog accessor helpers
- search_files: settings_store|from \.settings|import settings|settings\. @ src/forgel/cli.py — Find existing settings CLI commands in cli.py
- search_files: settings @ src/forgel *.py — Find all modules using settings catalog
- search_files: add_parser\( @ src/forgel/cli.py — List CLI subcommands to see existing configuration commands
- read_file: src/forgel/chat.py — Read the existing engine configuration command handling in chat.py
- read_file: tests/test_contract.py — Read contract tests
- search_files: SUPPORTED_VERSIONS|CLIENT_OPERATIONS|daemon_api\.|BASE_CLIENT_OPERATIONS|API_VERSION @ tests — Find tests that assert the contract operations and version
- read_file: tests/test_daemon_api.py — Read the daemon API contract tests for operation params and version
- read_file: tests/test_daemon_api.py — Read the contract operation set and version tests
- read_file: tests/test_settings_catalog.py — Read settings catalog tests
- search_files: scenario|SCENARIOS|def main|run_ @ tests/e2e/run_daemon_api_e2e.py — Find scenario definitions in the daemon API e2e runner
- read_file: docs/program/tasks/20261231181951_expose-settings-list-get-set-and-unset-t.json — Read the task JSON for this task
- read_file: docs/program/plans/20261231164521_the-engine-owns-one-settings-catalog-cov.md — Read the plan task list
- read_file: src/forgel/project_resolution.py — Read project resolution for requests, especially state reads and routing
- search_files: _state_read_project|_route_project|_enqueue_project|def _serve_connection|HANDLED_OPERATIONS|api_questions @ src/forgel/forwarding.py — Find state-read routing and request handling in forwarding.py
- read_file: src/forgel/forwarding.py — Read request routing and state-read detection
- read_file: src/forgel/project_resolution.py — Read the rest of request project resolution
- search_files: SUPERVISOR_OPERATIONS|STATE_READ_OPERATIONS @ src/forgel — Find the routing operation sets
- read_file: tests/test_daemon_api_e2e.py — Read the unit test around the daemon API e2e runner
- search_files: contract_errors|protocol_version|http_local_access|http_remote_token_access|scenario_facts|def test_ @ tests/test_daemon_api_e2e.py — Find where e2e scenario facts are validated in unit tests
- search_files: def scenario_contract_errors|def scenario_protocol_version|def scenario_http_local_access|def scenario_http_remote_token_access @ tests/e2e/run_daemon_api_e2e.py — Locate the declared scenario functions to extend
- read_file: tests/e2e/run_daemon_api_e2e.py — Read scenario_contract_errors
- read_file: tests/e2e/run_daemon_api_e2e.py — Read scenario_protocol_version
- search_files: def error_facts|def local_access_facts|def remote_access_facts @ tests/e2e/run_daemon_api_e2e.py — Locate facts functions for the four scenarios
- read_file: tests/e2e/run_daemon_api_e2e.py — Read scenario_http_local_access and scenario_http_remote_token_access start
- read_file: tests/e2e/run_daemon_api_e2e.py — Read error_facts
- search_files: def http_local_facts|def http_remote_facts|def http_remote_token_facts @ tests/e2e/run_daemon_api_e2e.py — Find the hardcoded fact functions
- read_file: tests/e2e/run_daemon_api_e2e.py — Read http_local_facts
- read_file: tests/e2e/run_daemon_api_e2e.py — Read http_remote_facts and the remote token scenario
- bash: cd /Users/okalistratov/Documents/sites/metaharness && PYTHONPATH=src python3 -c "
from forgel import settings as s
for x in s.catalog():
    print(f'{x.key:38} {x.scope:8} {x.kind:10} restart={str(x.restart):5} aliases={x.aliases}')
" — Inspect catalog keys, scopes, restart flags and aliases
- run: ['python3', '-c', "import sys; sys.path.insert(0,'src'); from forgel import settings as s\nfor x in s.catalog():\n    print(f'{x.key:38} {x.scope:8} {x.kind:10} restart={str(x.restart):5} aliases={x.aliases}')"] — Inspect catalog keys, scopes, restart flags and aliases
- run: ['python3', '-c', "import re, pathlib\nsrc=pathlib.Path('src')\nnames=set()\nfor p in src.rglob('*.py'):\n    t=p.read_text(encoding='utf-8', errors='ignore')\n    for m in re.finditer(r'FORGEL_[A-Z0-9_]+', t):\n        names.add(m.group(0))\nfor n in sorted(names): print(n)"] — List every FORGEL_ environment name the engine reads
- run: ['python3', '-c', "import sys; sys.path.insert(0,'src'); from forgel import settings as s\nknown={a for x in s.catalog() for a in x.aliases}\nprint('catalog aliases:', len(known))\nfor x in s.catalog():\n    if not x.aliases: print('NOALIAS', x.key)"] — List catalog settings without aliases
- search_files: FORGEL_DAEMON_INTERVAL|FORGEL_MAX_PROJECTS|FORGEL_E2E_ENABLED|FORGEL_JURISDICTION|FORGEL_MODEL_ARCHITECTURE|FORGEL_GIT_|FORGEL_BUDGET|FORGEL_SIMPLICITY|FORGEL_REFACTORING|FORGEL_RELEASE_ @ src — Check whether the engine reads env names for settings lacking aliases
- search_files: os\.environ|getenv|environ\.get @ src/forgel *.py — Broad scan of environment reads outside settings.py
- search_files: e2e\.enabled|daemon\.interval|daemon\.max_projects|jurisdiction\.pack @ src/forgel — Find where these settings are read in config/client code
- search_files: as_dict\(\)|list_entries\(|settings_store\.entry\(|\.override|stored= @ src/forgel — Find usages of Entry, list_entries and override
- search_files: as_dict|list_entries|override @ tests/test_settings_catalog.py — Check how settings catalog tests assert entries
- read_file: tests/test_settings_catalog.py — Read tests covering entries, listing, override and secrets
- read_file: tests/test_settings_catalog.py — Read remaining settings catalog tests
- read_file: docs/program/specs/20261231181951_add-the-settings-operations-to-the-clien.md — Read the client library task spec to see named operations
- search_files: settings-list|settings-get|settings-set|settings-unset|settings\.list|settings_list|\"list\"|\"get\"|\"set\"|\"unset\" @ docs/program — Check whether operation names are named anywhere in program docs
- run: ['python3', '-c', "import json, pathlib\nfor p in sorted(pathlib.Path('docs/program/tasks').glob('*.json')):\n    d=json.loads(p.read_text())\n    print(d.get('order'), d['id'], d.get('repo_id'), '|', d['title'])\n    print('   e2e:', json.dumps(d.get('e2e')))"] — List release tasks, order, repository and e2e declarations
- list_files — List task files to identify sibling task specs
- list_files — List spec files in the release
- read_file: docs/program/specs/20261231181951_report-the-configured-state-and-explain-.md — Read the engine configured-state task spec for shared contract expectations
- read_file: docs/program/tasks/20261231181951_report-the-configured-state-and-explain-.json — Read the configured-state task metadata
- search_files: settings[-_.][a-z]+|operations named|operation named|named .*operation|configured-state @ docs/program/specs — Check whether operation names are referenced in specs
- search_files: settings @ docs/daemon-api.md — Check for existing settings mentions in the contract doc
- read_file: docs/program/specs/20261231181951_add-the-settings-operations-to-the-clien.md — Read the SDK task functional requirements for error expectations
- read_file: src/forgel/forwarding.py — Read project lane serving logic
- search_files: def _enqueue|def take_request|SUPERVISOR_OPERATIONS = |self\._incoming|_serve_request @ src/forgel/forwarding.py — Find the supervisor request queue
- read_file: src/forgel/forwarding.py — Read forwarding constants and operation sets
- search_files: take_request|serve_request|requests|server\. @ src/forgel/daemon.py — Find how the daemon serves queued supervisor requests during work
- read_file: src/forgel/forwarding.py — Read wait/take_request draining and service methods in the HTTP server
- read_file: src/forgel/process_state.py — Read process_state request view to understand environ scoping
- read_file: docs/daemon-api.md — Read compatibility version, request context, reply frames, result envelope, errors, operations intro
- read_file: src/forgel/process_state.py — Read request_view to see how environ=None behaves
- search_files: request_context\(|"env":|context= @ src/forgel — Find how clients build the request context env
- search_files: def home|home = |settings_store.use_home|bind_home @ src/forgel — Check how the engine home is bound for settings resolution in the daemon
- search_files: env|request_from_argv|context @ src/forgel/client_cli.py — Inspect how the client CLI builds an API request context
- search_files: os\.environ|environ=|context\["env"\]|"env" @ src/forgel/forwarding.py — See how the daemon-side client (forwarding) builds request context env
- read_file: src/forgel/forwarding.py — Read how the local forwarding client builds request context
- read_file: src/forgel/settings.py — Read secret_value validation to see error text
- search_files: def begin_operation|def finish_operation|params @ src/forgel/event_stream.py — Check whether operation params are recorded in the event stream records
- read_file: src/forgel/event_stream.py — Read event stream operation action and begin_operation recording
- search_files: self\.log\(|log\( @ src/forgel/forwarding.py — Check what the daemon logs, to ensure secret values do not reach logs
- search_files: payload|body|json\.dumps|log @ src/forgel/daemon_http.py — Check HTTP parsing and logging of bodies
- search_files: no longer stored|nothing was stored|restart @ tests/test_settings_catalog.py — Check existing assertions on change messages
- read_file: tests/test_settings_catalog.py — Read remaining settings catalog tests (unset, errors)
- read_file: tests/test_settings_catalog.py — Read set/unset behavior tests
- read_file: tests/test_settings_catalog.py — Read the tail of settings catalog tests
- read_file: tests/test_daemon_questions_interrupt.py — Read the direct-handled operation unit tests as a pattern
- read_file: src/forgel/daemon.py — Read the daemon main loop request serving
- read_file: src/forgel/daemon.py — Read the worker step boundary request serving
- search_files: serve_supervisor|acquire_project|project_work\( @ src/forgel — Find where supervisor requests are served at step boundaries and how project gates work
- read_file: src/forgel/preemption.py — Read project gate semantics
- read_file: src/forgel/daemon.py — Read where supervisor requests are served in the worker loop
- search_files: SUPERVISOR_OPERATIONS|STATE_READ_OPERATIONS @ tests — Check tests that assert routing operation sets
- search_files: def set_value|def remove_value|os\.replace|rename|mkstemp|tmppath @ src/forgel/toml_edit.py — Check whether config file writes are atomic
- read_file: src/forgel/settings.py — Read stored raw lookup and secret file write helpers
- read_file: src/forgel/settings.py — Read home binding helpers
- read_file: docs/daemon-api.md — Read request refusals and operations intro
- read_file: docs/daemon-api.md — Read questions/interrupt/status operation docs to mirror structure
- search_files: _KINDS @ src/forgel/forwarding.py — Check where _KINDS is used in forwarding
- search_files: def exchange|def exchange_result|class @ tests/http_support.py — Read test HTTP support helpers for writing API tests
- read_file: tests/test_daemon_api_e2e.py — Read error/live/version fact regression tests
- read_file: tests/test_daemon_api_e2e.py — Read version facts test vector
- read_file: tests/test_daemon_api_e2e.py — Read synthetic observations for version, local and remote facts
- read_file: tests/test_daemon_api_e2e.py — Read local and remote access fact regression tests
- search_files: def _http_local|def _http_remote|def _realtime|def _question|def _access_question @ tests/test_daemon_api_e2e.py — Locate synthetic observation builders for local/remote scenarios
- read_file: tests/test_daemon_api_e2e.py — Read _access_question, _http_local and _http_remote synthetic observations
- read_file: tests/test_daemon_api_e2e.py — Read _realtime_prefix synthetic observation
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the contract client classes used by the e2e scenarios
- search_files:     def call\(|def establish\(|class ContractClient|class RemoteContractClient|def _payload|timeline @ tests/e2e/run_daemon_api_e2e.py — Find the ContractClient.call method
- read_file: tests/e2e/run_daemon_api_e2e.py — Read ContractClient.call and helpers in the e2e runner
- read_file: tests/e2e/run_daemon_api_e2e.py — Read ContractClient init, frame building and call method
- search_files: "interrupt"|'interrupt' @ src/forgel — Find all places enumerating client operations
- search_files: questions|interrupt @ tests/test_daemon_command_surface_gate.py — Check whether the command surface gate enumerates operations
- read_file: tests/e2e/sdk_probe_client.py — Check SDK probe client expectations about operations
- read_file: src/forgel/session.py — Read session project lookup
- search_files: Resolved\(|stored_value|\.present @ src — Find Resolved constructions and any stored_value/present names
- search_files: Resolved\(|Entry\(|as_dict\(\) @ tests — Check tests constructing Resolved or Entry directly
- edit_file: src/forgel/settings.py — Carry the stored value beneath an override in the resolved setting state
- edit_file: src/forgel/settings.py — Record the stored value of a setting in resolved state
- edit_file: src/forgel/settings.py — Expose the stored value beneath an override and value presence in the entry view
- edit_file: src/forgel/settings.py — Mask a stored secret and mark presence in the entry view
- write_file: src/forgel/api_settings.py — Add the daemon-side handler for the four runtime settings operations
- search_files: class Ledger|def __init__ @ src/forgel/ledger.py — Check whether opening a missing ledger creates a file
- read_file: src/forgel/ledger.py — Read Ledger initialization
- read_file: src/forgel/ledger.py — Read Ledger constructor signature
- edit_file: src/forgel/api_settings.py — Read the project scope from an existing ledger without creating one
- edit_file: src/forgel/daemon_api.py — Add the four settings operations to the contract operation set
- edit_file: src/forgel/daemon_api.py — Declare the parameters of the four settings operations
- read_file: src/forgel/forwarding.py — Read forwarding imports
- read_file: src/forgel/forwarding.py — Read the handled operation dispatch block
- edit_file: src/forgel/forwarding.py — Import the settings operation handler in forwarding
- edit_file: src/forgel/forwarding.py — Serve settings operations without waiting behind project work
- edit_file: src/forgel/forwarding.py — Treat the settings operations as directly served operations
- edit_file: src/forgel/forwarding.py — Serve settings operations through the daemon API handler
- read_file: src/forgel/client_cli.py — Verify capture_result context manager behavior when nothing is emitted
- read_file: docs/daemon-api.md — Read pause, resume and command operation docs for insertion point
- read_file: docs/daemon-api.md — Read the ordering and concurrency section to update operation classification
- edit_file: docs/daemon-api.md — State that the settings operations belong to contract version 1
- edit_file: docs/daemon-api.md — Document the structured fields of settings refusals in the error table
- edit_file: docs/daemon-api.md — Document the four runtime settings operations in the published contract
- edit_file: docs/daemon-api.md — Document the settings refusal for an unknown project id
- edit_file: docs/daemon-api.md — Document how settings operations are served relative to project work
- read_file: tests/test_daemon_remote_access.py — Inspect remote access test helpers
- read_file: tests/http_support.py — Read HTTP support exchange helpers
- search_files: def _remote|PROXY|X-Forwarded|protected|_request\(|_call_remote @ tests/test_daemon_remote_access.py — Find how remote requests are simulated in unit tests
- read_file: tests/test_daemon_remote_access.py — Read remote request helpers and headers
- read_file: tests/test_daemon_remote_access.py — See how tests enable network access and create a token
- search_files: def create_token @ src/forgel/access_tokens.py — Check token creation API for the remote parity test
- read_file: src/forgel/access_tokens.py — Read token creation contract
- search_files: def create_project|def resolve_project @ src/forgel/projects.py — Check project creation and workspace setup
- read_file: src/forgel/projects.py — Read project creation implementation
- read_file: tests/http_support.py — Read http_support exchange helpers signature and returns
- read_file: tests/http_support.py — Read open_operation signature
- search_files: network_access @ src/forgel/daemon.py — Check how daemon reads network_access setting
- run: ['python3', '-c', "import sys; sys.path.insert(0,'src'); from forgel import api_settings; print(sorted(api_settings.HANDLED_OPERATIONS)); print(sorted(__import__('forgel.daemon_api', fromlist=['x']).CLIENT_OPERATIONS))"] — Sanity check the new module imports and contract operation set
- write_file: tests/test_daemon_api_settings.py — Add unit tests proving the daemon API settings operations end to end over HTTP
- edit_file: tests/test_daemon_api_settings.py — Remove a duplicated assertion in the project-scope test
- edit_file: tests/test_daemon_api.py — Include the settings operations in the base client operation list under test
- edit_file: tests/test_daemon_api.py — Exercise the settings operations in the base operation result test
- edit_file: tests/test_daemon_api.py — Account for the directly served settings operations in the contract schema test
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_settings', '-v'] — Run the new daemon API settings unit tests
- run: ['python3', '-m', 'unittest', 'tests.test_settings_catalog', '-q'] — Verify the settings catalog tests still pass after the entry change
- edit_file: tests/test_daemon_api_settings.py — Allow the empty operation on a parameter-validation refusal frame
- edit_file: tests/test_daemon_api_settings.py — Fix the return order unpacking of the bounded HTTP exchange
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_settings', '-q'] — Re-run the new daemon API settings unit tests
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api.ContractOperationsTest', 'tests.test_daemon_api.ContractSchemaTest', '-q'] — Run the updated contract operation and schema tests
- search_files: class Exchange|def payload|self\.payload|self\.error|self\.code @ tests/e2e/run_daemon_api_e2e.py — Confirm Exchange attributes used in e2e scenarios
- read_file: tests/e2e/run_daemon_api_e2e.py — Read Exchange class definition
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the Exchange class attributes
- edit_file: tests/e2e/run_daemon_api_e2e.py — Add the settings refusal fact and summary helpers to the contract errors scenario
- edit_file: tests/e2e/run_daemon_api_e2e.py — Exercise settings refusals in the contract errors scenario
- edit_file: tests/e2e/run_daemon_api_e2e.py — Add the settings contract-version fact to the protocol version scenario
- edit_file: tests/e2e/run_daemon_api_e2e.py — Prove the settings operations answer under the contract version and a mismatched version changes nothing
- edit_file: tests/e2e/run_daemon_api_e2e.py — Read and extend the local access facts with the settings fact
- edit_file: tests/e2e/run_daemon_api_e2e.py — Add the local HTTP settings fact
- edit_file: tests/e2e/run_daemon_api_e2e.py — Bind the observed settings part in the local access facts
- edit_file: tests/e2e/run_daemon_api_e2e.py — Bind the observed settings part in the local access facts
- edit_file: tests/e2e/run_daemon_api_e2e.py — Exercise the runtime settings operations over the local HTTP interface
- search_files: local_projects = local.call\("projects"\)|def http_remote_facts|remote\["local_ok"\] @ tests/e2e/run_daemon_api_e2e.py — Locate the remote scenario and facts insertion points
- edit_file: tests/e2e/run_daemon_api_e2e.py — Bind the observed settings part in the remote access facts
- edit_file: tests/e2e/run_daemon_api_e2e.py — Add the remote settings parity fact
- edit_file: tests/e2e/run_daemon_api_e2e.py — Exercise the same settings requests over remote token access and local access
- read_file: tests/e2e/run_daemon_api_e2e.py — Read the remote scenario observed construction to insert settings observations
- edit_file: tests/e2e/run_daemon_api_e2e.py — Record the remote and local settings observations in the remote token scenario
- edit_file: tests/test_daemon_api_e2e.py — Add the settings refusal observation to the contract errors test vector
- edit_file: tests/test_daemon_api_e2e.py — Prove the new error fact turns red on a regression
- edit_file: tests/test_daemon_api_e2e.py — Add settings contract version observations to the version test vector
- edit_file: tests/test_daemon_api_e2e.py — Prove the settings version fact turns red on a regression
- edit_file: tests/test_daemon_api_e2e.py — Add the local settings observations to the local access test vector
- edit_file: tests/test_daemon_api_e2e.py — Add the remote settings observations to the remote access test vector
- edit_file: tests/test_daemon_api_e2e.py — Prove the local settings fact turns red on a regression
- edit_file: tests/test_daemon_api_e2e.py — Prove the remote settings fact turns red on a regression
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_e2e', '-q'] — Run the e2e driver unit tests after extending the scenarios
- run: ['python3', '-m', 'py_compile', 'tests/e2e/run_daemon_api_e2e.py', 'src/forgel/api_settings.py', 'src/forgel/daemon_api.py', 'src/forgel/forwarding.py', 'src/forgel/settings.py', 'tests/test_daemon_api_settings.py'] — Compile-check the changed Python files
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=contract_errors', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the contract_errors e2e scenario to verify the extended settings assertions
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=protocol_version', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the protocol_version e2e scenario to verify the extended settings assertions
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=http_local_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the http_local_access e2e scenario to verify the settings operations over local HTTP
- run: ['env', 'PYTHONPATH=src', 'FORGEL_E2E_SCENARIOS=http_remote_token_access', 'python3', 'tests/e2e/run_daemon_api_e2e.py'] — Run the http_remote_token_access e2e scenario to verify remote settings parity
- search_files: supported_operations|CLIENT_OPERATIONS|BASE_CLIENT_OPERATIONS @ tests — Find tests asserting the supported operation set
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api', '-q'] — Run the full daemon API test module to catch regressions
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_questions_interrupt', 'tests.test_supervisor_routing', 'tests.test_daemon_request_failures', 'tests.test_command_forwarding', '-q'] — Run daemon routing and forwarding tests affected by the new supervisor operations
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_command_surface_gate', 'tests.test_command_surface', 'tests.test_client', '-q'] — Run command surface and client tests that might enumerate operations
- search_files: contract_errors|http_local_access @ . *.yaml — Check whether declared e2e scenario lists live in environment.yaml
- search_files: contract_errors|http_local_access @ docs — Check docs referencing daemon scenarios
- search_files: lint|black|flake8|ruff @ Makefile — Check the lint target to match code style
- run: ['python3', '-c', "import sys\nfor path in ['src/forgel/api_settings.py','tests/test_daemon_api_settings.py','src/forgel/settings.py','src/forgel/daemon_api.py','src/forgel/forwarding.py']:\n    for n, line in enumerate(open(path, encoding='utf-8'), 1):\n        if len(line.rstrip('\\n')) > 79:\n            print(f'{path}:{n}:{len(line.rstrip())}')\n"] — Find lines over 79 characters in changed Python files
- read_file: Makefile
- read_file: src/forgel/api_settings.py — Review api_settings for style and correctness
- edit_file: src/forgel/api_settings.py — Wrap a long line in the settings handler
- edit_file: src/forgel/api_settings.py — Wrap a long line in the set handler
- edit_file: src/forgel/api_settings.py — Wrap a long line in the unset handler
- edit_file: tests/test_daemon_api_settings.py — Prove a bootstrap setting cannot be read through the settings operations
- edit_file: tests/test_daemon_api_settings.py — Prove a project id naming no project is refused clearly
- search_files: def open_read_only|immutable|mode=ro @ src/forgel/storage.py — Check read-only ledger opening behavior with WAL
- read_file: src/forgel/storage.py — Read storage connection helpers
- read_file: src/forgel/storage.py — Read open_read_only implementation
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_settings', 'tests.test_daemon_api_e2e', '-q'] — Re-run the settings API and e2e driver unit tests after the final edits
- run: ['python3', '-m', 'unittest', 'tests.test_settings', 'tests.test_config_store', 'tests.test_config', 'tests.test_daemon', 'tests.test_daemon_event_stream', '-q'] — Run settings, config-store, daemon and event-stream tests affected by the changes
- edit_file: docs/daemon-api.md — Clarify that refusal fields are present when they apply
- edit_file: docs/daemon-api.md — Document how a wrongly typed settings parameter is refused
- read_file: src/forgel/api_settings.py — Review the complete settings handler module
- run: ['python3', '-m', 'unittest', 'tests.test_chat_runtime', '-q'] — Check the chat configuration command tests that read settings entries
