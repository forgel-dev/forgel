# Agent Run: Expose settings list, get, set and unset through the daemon API

- Task: `20261231181951_expose-settings-list-get-set-and-unset-t`
- Status: `done`
- Repository: `main`
- Steps: 139
- Finished: 2026-12-31T19:38:32+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- none

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 139
- Estimated input tokens (all calls): 25753498
- Provider input/output tokens: 31546663 / 105002
- Provider cache hit/miss tokens: 31226240 / 320423
- Estimated prompt at the end: 53415 tokens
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

Addressed the remaining review defect: the published daemon contract now documents the `none` value of the `source` field in the runtime settings field table, matching what the engine serves for a setting with no value present (for example a secret with nothing stored and no outside override). The rest of the settings operations work from the previous attempt is kept unchanged. The task test command (`python3 -m unittest tests.test_daemon_api_settings tests.test_daemon_api tests.test_daemon_api_e2e`) passes: 105 tests, OK.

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
- `["python3", "-m", "unittest", "tests.test_daemon_api_settings", "tests.test_daemon_api", "tests.test_daemon_api_e2e"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_daemon_api_settings", "tests.test_daemon_api", "tests.test_daemon_api_e2e"]` → exit 0

## Final Test Output

```
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project (0.143s)
FORGEL_TEST_EVENT {"duration": 0.142888, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_project_scoped_setting_uses_the_named_or_session_project", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not (0.102s)
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs
FORGEL_TEST_EVENT {"duration": 0.102053, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_restart_requiring_setting_says_so_and_an_immediate_one_does_not", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs (0.136s)
FORGEL_TEST_EVENT {"duration": 0.136454, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_secret_is_masked_and_never_leaks_into_answers_records_or_logs", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing (0.098s)
running tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath
FORGEL_TEST_EVENT {"duration": 0.098056, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_a_value_failing_validation_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath (0.111s)
FORGEL_TEST_EVENT {"duration": 0.111031, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_environment_override_is_the_source_with_the_stored_value_beneath", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053926, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_an_incompatible_contract_version_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running (0.058s)
FORGEL_TEST_EVENT {"duration": 0.058491, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_listing_and_reading_complete_while_project_work_is_running", "type": "test_finish"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused (0.094s)
FORGEL_TEST_EVENT {"duration": 0.093932, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_missing_and_unknown_parameters_are_refused", "type": "test_finish"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting (0.050s)
FORGEL_TEST_EVENT {"duration": 0.049675, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_catalog_lists_no_test_only_or_bootstrap_setting", "type": "test_finish"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version", "type": "test_start"}
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version (0.115s)
FORGEL_TEST_EVENT {"duration": 0.11529, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_the_four_operations_answer_with_the_contract_version", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing
passed tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing (0.111s)
FORGEL_TEST_EVENT {"duration": 0.11102, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsOperationsTest.test_unknown_settings_and_override_names_are_refused_and_change_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals", "type": "test_start"}
running tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals
passed tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals (0.225s)
FORGEL_TEST_EVENT {"duration": 0.224895, "status": "passed", "test": "tests.test_daemon_api_settings.SettingsRemoteParityTest.test_remote_token_access_serves_the_same_content_and_refusals", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once (0.409s)
FORGEL_TEST_EVENT {"duration": 0.40863, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_and_a_client_operation_are_both_processed_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract (0.366s)
FORGEL_TEST_EVENT {"duration": 0.365983, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_arrives_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract (0.431s)
FORGEL_TEST_EVENT {"duration": 0.430748, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_a_message_reply_progress_and_proposal_arrive_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_start"}
passed tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome (0.437s)
FORGEL_TEST_EVENT {"duration": 0.437198, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_an_input_request_lets_a_running_operation_continue_to_its_outcome", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract (0.127s)
FORGEL_TEST_EVENT {"duration": 0.126998, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_selection_and_release_state_read_through_the_contract", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_start"}
running tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract
passed tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract (0.121s)
FORGEL_TEST_EVENT {"duration": 0.120877, "status": "passed", "test": "tests.test_daemon_api.ContractBehaviourTest.test_stopping_a_paused_daemon_clears_the_pause_through_the_contract", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing (0.108s)
FORGEL_TEST_EVENT {"duration": 0.108287, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_failed_operation_names_its_failure_without_free_form_parsing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result
passed tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result (0.110s)
FORGEL_TEST_EVENT {"duration": 0.109741, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_a_text_surface_renders_the_outcome_and_returns_the_result", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_start"}
running tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result
passed tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result (0.513s)
FORGEL_TEST_EVENT {"duration": 0.513256, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_every_base_operation_returns_a_structured_result", "type": "test_finish"}
running tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads (0.124s)
running tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result
FORGEL_TEST_EVENT {"duration": 0.124163, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_successful_operations_return_their_structured_payloads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_start"}
passed tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result (0.099s)
FORGEL_TEST_EVENT {"duration": 0.099058, "status": "passed", "test": "tests.test_daemon_api.ContractOperationsTest.test_the_command_operation_returns_a_structured_result", "type": "test_finish"}
running tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch (0.223s)
FORGEL_TEST_EVENT {"duration": 0.222865, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_daemon_that_names_no_version_is_reported_as_a_mismatch", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used
passed tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used (0.223s)
running tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client
FORGEL_TEST_EVENT {"duration": 0.223052, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_a_reply_naming_an_unsupported_version_is_not_used", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client (0.127s)
FORGEL_TEST_EVENT {"duration": 0.127487, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_incompatible_daemon_is_reported_clearly_to_the_client", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving
passed tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving (0.118s)
FORGEL_TEST_EVENT {"duration": 0.117564, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_internal_failure_is_structured_and_the_daemon_keeps_serving", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_start"}
running tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured
passed tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured (0.123s)
running tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly
FORGEL_TEST_EVENT {"duration": 0.123496, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_an_unsupported_or_malformed_request_is_structured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_start"}
passed tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052059, "status": "passed", "test": "tests.test_daemon_api.ContractRejectionTest.test_the_daemon_rejects_an_unsupported_version_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line
passed tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line (0.013s)
running tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract
FORGEL_TEST_EVENT {"duration": 0.012942, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_a_structured_request_round_trips_a_command_line", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 7.9e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract", "type": "test_finish"}
passed tests.test_daemon_api.ContractSchemaTest.test_every_base_client_operation_is_in_the_contract (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.2e-05, "status": "passed", "test": "tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_start"}
running tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one
passed tests.test_daemon_api.ContractSchemaTest.test_the_contract_version_is_one (0.000s)
running tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it (2.975s)
FORGEL_TEST_EVENT {"duration": 2.975451, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_a_client_operation_starts_a_daemon_and_reuses_it", "type": "test_finish"}
running tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_start"}
passed tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations (0.024s)
FORGEL_TEST_EVENT {"duration": 0.023532, "status": "passed", "test": "tests.test_daemon_api.DaemonLifecycleContractTest.test_lifecycle_operations_stay_direct_engine_operations", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object (0.366s)
FORGEL_TEST_EVENT {"duration": 0.365901, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_interruption_carries_partial_in_one_object", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer (0.260s)
FORGEL_TEST_EVENT {"duration": 0.259613, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_json_mode_prints_exactly_one_object_with_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_start"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text (0.374s)
FORGEL_TEST_EVENT {"duration": 0.373584, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_interruption_stays_clean_text", "type": "test_finish"}
running tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_start"}
passed tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout (0.137s)
FORGEL_TEST_EVENT {"duration": 0.136633, "status": "passed", "test": "tests.test_daemon_api.DaemonServedSayOutputTest.test_text_mode_prints_no_json_on_stdout", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint (2.732s)
FORGEL_TEST_EVENT {"duration": 2.732073, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_client_operation_starts_a_daemon_through_the_http_endpoint", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused (0.205s)
running tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener
FORGEL_TEST_EVENT {"duration": 0.205215, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_credential_not_private_to_the_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener (0.212s)
running tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start
FORGEL_TEST_EVENT {"duration": 0.211525, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_forwarded_operation_refuses_an_untrusted_listener", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start (0.206s)
FORGEL_TEST_EVENT {"duration": 0.206472, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_listener_that_is_not_the_daemon_is_refused_without_a_start", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short (1.153s)
FORGEL_TEST_EVENT {"duration": 1.152953, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_long_operation_of_a_real_daemon_is_not_cut_short", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed (0.012s)
running tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon
FORGEL_TEST_EVENT {"duration": 0.011501, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_server_that_cannot_keep_its_credential_private_is_not_exposed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon (1.182s)
FORGEL_TEST_EVENT {"duration": 1.182011, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_stale_endpoint_record_starts_a_fresh_daemon", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time (0.677s)
FORGEL_TEST_EVENT {"duration": 0.676911, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_a_trusted_listener_that_never_answers_fails_in_bounded_time", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing (0.207s)
FORGEL_TEST_EVENT {"duration": 0.206609, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_not_private_to_the_user_is_refused_and_receives_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused
passed tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused (0.205s)
FORGEL_TEST_EVENT {"duration": 0.204596, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_an_endpoint_record_owned_by_another_user_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_start"}
running tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private
passed tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private (0.087s)
FORGEL_TEST_EVENT {"duration": 0.087232, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_the_local_http_endpoint_is_used_and_stays_private", "type": "test_finish"}
running tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_start"}
passed tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait (0.507s)
FORGEL_TEST_EVENT {"duration": 0.506646, "status": "passed", "test": "tests.test_daemon_api.EndpointRuleTest.test_trickled_bytes_do_not_extend_the_bounded_wait", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon (0.294s)
FORGEL_TEST_EVENT {"duration": 0.29384, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_client_that_disconnects_at_an_input_prompt_frees_the_daemon", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one (0.221s)
FORGEL_TEST_EVENT {"duration": 0.221217, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_daemon_of_another_engine_home_is_not_mistaken_for_this_one", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input (0.425s)
FORGEL_TEST_EVENT {"duration": 0.425067, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_gone_peer_ends_the_wait_for_answer_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused (0.016s)
FORGEL_TEST_EVENT {"duration": 0.016342, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_non_loopback_recorded_address_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing
passed tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing (0.138s)
FORGEL_TEST_EVENT {"duration": 0.138388, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_a_request_without_a_valid_credential_is_refused_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_start"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface (0.019s)
FORGEL_TEST_EVENT {"duration": 0.018781, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_listens_only_on_the_loopback_interface", "type": "test_finish"}
running tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_start"}
passed tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library (0.453s)
FORGEL_TEST_EVENT {"duration": 0.453328, "status": "passed", "test": "tests.test_daemon_api.HttpLocalAccessTest.test_the_daemon_serves_with_no_third_party_runtime_library", "type": "test_finish"}
running tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_start"}
passed tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing (0.089s)
FORGEL_TEST_EVENT {"duration": 0.088605, "status": "passed", "test": "tests.test_daemon_api.TaskAcceptanceRefusalTest.test_the_daemon_refuses_a_task_accept_and_changes_nothing", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation (0.002s)
FORGEL_TEST_EVENT {"duration": 0.001583, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_no_automated_check_reads_the_api_documentation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared (0.019s)
FORGEL_TEST_EVENT {"duration": 0.019228, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_and_its_scenarios_are_declared", "type": "test_finish"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_start"}
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006942, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_entry_relies_on_no_telegram_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_start"}
running tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script
passed tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003333, "status": "passed", "test": "tests.test_daemon_api_e2e.DeclaredDaemonApiEntryTest.test_the_repository_suite_declares_the_script", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out
passed tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008712, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_a_hanging_client_operation_is_reported_as_timed_out", "type": "test_finish"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression (0.008s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.007932, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_endpoint_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression (0.008s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.007796, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_error_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005137, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_interrupt_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression (0.013s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.012559, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_lifecycle_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005132, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_live_delivery_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005286, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_progress_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression (0.005s)
running tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.00464, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_question_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004931, "status": "passed", "test": "tests.test_daemon_api_e2e.FactRegressionTest.test_the_version_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression (0.005s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate
FORGEL_TEST_EVENT {"duration": 0.00462, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_local_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007046, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_new_scenarios_are_declared_under_the_daemon_api_gate", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression (0.006s)
FORGEL_TEST_EVENT {"duration": 0.005871, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_refusal_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_start"}
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression (0.006s)
running tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression
FORGEL_TEST_EVENT {"duration": 0.006387, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_access_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_start"}
passed tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004898, "status": "passed", "test": "tests.test_daemon_api_e2e.HttpAccessFactTest.test_the_remote_target_facts_fail_on_a_regression", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004628, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_invariant_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions (0.005s)
FORGEL_TEST_EVENT {"duration": 0.00515, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_parallel_projects_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions
FORGEL_TEST_EVENT {"duration": 0.004511, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelAndSqliteFactTest.test_the_sqlite_refusal_facts_fail_on_regressions (0.005s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building (0.005s)
FORGEL_TEST_EVENT {"duration": 0.005473, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_a_ready_stack_is_reused_without_building", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run (0.008s)
=== DAEMON API E2E ===
PASS ok
PASS daemon api e2e is green
FORGEL_TEST_EVENT {"duration": 0.008222, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_declared_stack_is_prepared_before_scenarios_run", "type": "test_finish"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008038, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_parallel_and_sqlite_scenarios_are_declared_and_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract (0.079s)
FORGEL_TEST_EVENT {"duration": 0.078951, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_sqlite_scenario_declares_the_older_library_stack_contract", "type": "test_finish"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack (0.009s)
FORGEL_TEST_EVENT {"duration": 0.008697, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_directory_prefers_a_present_stack", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_start"}
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names (0.007s)
running tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release
FORGEL_TEST_EVENT {"duration": 0.006653, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_library_is_found_for_both_host_library_names", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_start"}
passed tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release (0.007s)
FORGEL_TEST_EVENT {"duration": 0.00713, "status": "passed", "test": "tests.test_daemon_api_e2e.ParallelScenarioDeclarationTest.test_the_stack_preparation_builds_the_pinned_older_release", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails (0.005s)
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails
FORGEL_TEST_EVENT {"duration": 0.005179, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_run_without_structured_progress_events_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004614, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_a_scenario_that_never_reported_fails", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_start"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003804, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_every_scenario_reporting_its_start_and_finish_holds", "type": "test_finish"}
running tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_start"}
passed tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails (0.005s)
FORGEL_TEST_EVENT {"duration": 0.00483, "status": "passed", "test": "tests.test_daemon_api_e2e.ProgressCoverageTest.test_losing_a_report_during_the_run_fails", "type": "test_finish"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_start"}
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed (0.005s)
FORGEL_TEST_EVENT {"duration": 0.004923, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_green_when_every_check_passed", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour (0.004s)
FORGEL_TEST_EVENT {"duration": 0.003555, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_and_names_the_missing_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour (0.036s)
FORGEL_TEST_EVENT {"duration": 0.035911, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_it_judged_no_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_start"}
running tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out
passed tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003118, "status": "passed", "test": "tests.test_daemon_api_e2e.ReportTest.test_it_is_red_when_the_run_could_not_be_carried_out", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003458, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_a_selection_keeps_the_order_it_asked_for", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused (0.003s)
FORGEL_TEST_EVENT {"duration": 0.003118, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_an_unknown_scenario_is_refused", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_start"}
running tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario
passed tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario (0.003s)
FORGEL_TEST_EVENT {"duration": 0.002781, "status": "passed", "test": "tests.test_daemon_api_e2e.ScenarioSelectionTest.test_no_selection_runs_every_declared_scenario", "type": "test_finish"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red (0.006s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red
FORGEL_TEST_EVENT {"duration": 0.006, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_a_missing_real_component_ends_the_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red (0.009s)
FORGEL_TEST_EVENT {"duration": 0.009301, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_every_proved_property_turns_the_sdk_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red (0.005s)
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources
FORGEL_TEST_EVENT {"duration": 0.00479, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_absent_sdk_repository_ends_the_scenario_red", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources (0.008s)
FORGEL_TEST_EVENT {"duration": 0.008232, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_client_environment_exposes_no_engine_sources", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk (0.025s)
FORGEL_TEST_EVENT {"duration": 0.024651, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_driving_client_program_uses_only_stdlib_and_sdk", "type": "test_finish"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone (0.007s)
FORGEL_TEST_EVENT {"duration": 0.007264, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_fallback_sdk_location_is_used_alone", "type": "test_finish"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation", "type": "test_start"}
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation (0.007s)
FORGEL_TEST_EVENT {"duration": 0.006793, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_facts_hold_on_a_full_observation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared", "type": "test_start"}
running tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared
passed tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared (0.011s)
FORGEL_TEST_EVENT {"duration": 0.010591, "status": "passed", "test": "tests.test_daemon_api_e2e.SdkScenarioTest.test_the_sdk_scenario_and_repository_are_declared", "type": "test_finish"}

----------------------------------------------------------------------
Ran 105 tests in 18.622s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 105, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- search_files: `source`|environment.*stored.*default|Runtime settings @ docs/daemon-api.md — Locate the source row in the runtime settings field table of the contract text
- read_file: docs/daemon-api.md — Read the field table rows to fix the source documentation
- search_files: "source"|source =|UNSET|STORED|ENVIRONMENT|DEFAULT @ src/forgel/settings.py — Confirm the exact source values the engine serves
- edit_file: docs/daemon-api.md — Document the `none` source value the engine serves so the contract matches
- search_files: `environment`|`stored`|`default` @ docs/daemon-api.md — Check other places in the contract that enumerate source values
- run: ['python3', '-m', 'unittest', 'tests.test_daemon_api_settings', 'tests.test_daemon_api', 'tests.test_daemon_api_e2e'] — Confirm the task test command still passes after the documentation fix
