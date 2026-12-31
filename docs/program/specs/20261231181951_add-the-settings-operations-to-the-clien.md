# Task Spec: Add the settings operations to the client library

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add the settings operations to the client library |
| Project | — |
| Task | `20261231181951_add-the-settings-operations-to-the-clien` |
| Plan | `20261231164521_the-engine-owns-one-settings-catalog-cov` |
| Repository | `sdk` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-31T18:19:51+00:00 |
| Source | Plan `20261231164521_the-engine-owns-one-settings-catalog-cov` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code is only the interface to the engine, and every configuration read and write must go through the engine's runtime settings operations through the client library (D-173). Today the client library exposes the engine's operations but none of its settings operations: it cannot show which settings exist, what is effective for each and where that value comes from, cannot read, set or remove a single setting, and cannot ask the engine whether it is configured. Without those operations in the library the client would have to touch configuration files, its own process environment or the engine command line — all forbidden — and would have to reimplement the engine's rules about defaults, precedence, restart requirements and secrets instead of receiving them from the engine.

**Outcome:** The client library exposes the engine's four runtime settings operations — list, read one, set, remove a stored value — and the engine's configured-state query as ordinary typed operations of its published surface, alongside every operation it already offers, with the structured outcomes and structured errors the published daemon contract defines: effective values with their source, a restart notice, masked secrets, and the unconfigured facts come from the engine. The same path serves a same-machine engine and an engine on another machine, the library never reads or writes configuration files, never changes its process environment for the engine and never invokes the engine command line, and a secret value the caller supplies is never repeated back in any outcome, error or representation.

## Product Intent

A newcomer must be able to open Forgel Code, understand the engine's configuration state immediately, and configure the engine from the client without touching files or environment variables; everything the owner configures must be owned and validated by the engine at runtime, with the client library as the single path from the client to the engine's settings, the same for a local and a remote engine. This repository delivers the library's part of that: the typed settings operations and the configured-state query the client and its command line will use.

## User Experience

A client built on this library can, with one call each, ask the engine which settings exist and what is effective for each — its value, where the value comes from, its description and whether it is a secret; read one setting; set a setting and learn whether it takes effect now or needs a restart and whether an environment value still overrides it; remove a stored value and learn what now applies; and ask whether the engine is configured and, if not, which minimal data must be set. Secret values appear only masked and are never repeated anywhere. A client on the same machine and a client talking to an engine on another machine see exactly the same structured outcomes and the same structured failures, and nothing on the client side ever reads or writes configuration files or touches the process environment.

## Roadmap

—

## Goals

- A caller of the client library can list the engine's settings with effective values, sources, catalog facts, secret flags and restart requirements, read one setting, set a setting and receive a restart notice or an environment-override indication, remove a stored value, and ask whether the engine is configured.
- Secret values are never disclosed by the library in any outcome, failure or representation.
- The same settings behaviour works for a same-machine engine and an engine on another machine, with no configuration-file access, process environment change or engine command line use.
- The library's published surface and documentation expose exactly the settings operations and the configured-state query the published contract defines, with the structured outcomes and structured failures every other operation already has.

## Non-Goals

- The engine's settings catalog, validation rules, defaults, precedence, secret store, the engine-side settings operations and the engine's configured-state determination and broken key/endpoint diagnosis — these belong to the engine repository.
- Forgel Code's settings panel, its text subcommands and its equivalent command-line configuration command — these belong to the client repository.
- The unconfigured-engine presentation, the free-text explanation on an unconfigured engine, the no-echo prompt for a secret, and the client's command surface.
- Bootstrap and connection settings that decide which engine or daemon a client talks to, and any connection command (D-167).
- Handling of secret-like text in free-text messages, the model instruction about such text, and the client's display-side masking (D-170, D-172).
- Removal of task acceptance and of deploy, and the command-layer cleanup.
- Remote access token administration, daemon life cycle, engine discovery changes, or any new transport behaviour — the library keeps its current connection and authorization behaviour.
- Changing the library's existing operations, its connection rules, its streaming behaviour or its protocol-version handling.
- A full documentation rewrite; only the library's description of its operations is brought into line with the delivered behaviour.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-173: The client is only the interface — it never reads or writes configuration files and never sets its own process environment for the engine, and every configuration read and write goes through the engine's runtime settings operations through the client library. | Owner request, section 2.5 and Product intent; recorded in docs/program/decisions.md |
| — | D-175: The engine owns one settings catalog of every runtime setting it reads — canonical key, value type and validation, default, scope (engine-wide, project or secret), description, secret flag, immediate-or-restart, and the environment-variable aliases it already understands; only catalog settings can be set; precedence stays environment variable over stored value over default, an environment override is shown to the user, a restart-requiring setting says so, and secrets live in the engine secret store and are never returned, echoed or written to transcript or input history. | Owner request, sections 2.1-2.3; recorded in docs/program/decisions.md |
| — | D-166: Configured means a model key is present; defaults or stored values for endpoint and model name are sufficient, all other settings are optional; a failing key/endpoint pair must produce a clear explanation. | Owner request, Decisions section and sections 2.6 and 2.7; recorded in docs/program/decisions.md |
| — | D-167: Bootstrap and connection settings are confirmed outside configuration; no connection command is added now. | Owner request, Decisions section and section 2.4; recorded in docs/program/decisions.md |
| — | D-176: An unconfigured engine (no model key) shows a clear state — not configured, the minimal data to set and which commands to use; on an unconfigured engine only /config, /help and /exit work and other free text receives a clear explanation that it was not sent to the model. | Owner request, section 2.6; recorded in docs/program/decisions.md |
| — | D-127/D-139: Client operations go through the daemon API and the client library; the parameterised machine-readable engine commands are no longer the client's entry point. | Owner refactor request, items 2 and 4; recorded in docs/program/decisions.md |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Recorded in docs/program/decisions.md and AGENTS.md Documentation Rules |

## Functional Requirements

- **FR-1**: The library offers the engine's runtime settings operations — list the settings catalog with effective values, read one setting, set one setting, and remove a stored value of a setting — as ordinary operations of its published surface, each accepting exactly the parameters and returning exactly the outcome fields the published daemon contract defines and nothing invented beyond it.
- **FR-2**: Each settings operation and the configured-state query is reachable both on its own and through the library's generic named-operation invocation, and each appears in the library's discoverable operation surface.
- **FR-3**: A library call of a settings operation with an unknown parameter, a missing required parameter or a wrongly typed parameter is refused before any request reaches an engine, naming the offending parameter; optional parameters the caller omits are not sent.
- **FR-4**: The library offers the engine's configured-state query as an ordinary operation of the same surface; its structured outcome states whether the engine is configured and, when it is not, the minimal data that must be set; the library never determines configuredness itself from configuration files or the environment.
- **FR-5**: Listing settings returns, for every setting the engine publishes, the catalog facts — canonical key, value type and validation, default value, scope, description, whether the value is a secret, whether a change needs a restart — and the environment aliases the engine understands, together with the effective value and the source of that effective value, so that a caller can present key, value, source and description together.
- **FR-6**: Reading one setting returns that setting's effective value and the source of that effective value in the same structured form as the listing; a setting key the engine does not accept reaches the caller as the engine's structured failure and never as an empty success.
- **FR-7**: Setting a setting reports the resulting effective state of that setting: the new source of the effective value, whether the change is in effect immediately or needs a restart, and a clear indication when an environment value still overrides the stored one; a value the engine rejects or a setting key the engine does not accept reaches the caller as the engine's structured failure with its code, message and attached detail unchanged.
- **FR-8**: Removing a stored value of a setting reports the state that then applies — the default or the overriding environment value — together with the same restart notice; removing a value when nothing is stored yields exactly what the engine reports, delivered as the engine's structured success or structured failure, with no outcome invented by the library.
- **FR-9**: Secrets are never disclosed by the library: a secret setting's value is visible only in the masked form the engine reports, both in the listing and when reading one setting; a secret value the caller supplies when setting a setting is never repeated in the returned outcome and never appears in any error or in the textual representation of any result, error or library object; the library never reconstructs, stores or caches a secret value.
- **FR-10**: The settings operations and the configured-state query behave identically over a same-machine connection and over a connection to an engine on another machine: the same parameters, the same structured outcomes and the same structured failures for the same engine replies, with no operation available only over one route and no local shortcut.
- **FR-11**: The library reaches configuration only through the published daemon contract: it never reads or writes configuration files, never sets or changes its own process environment for the engine, never invokes the engine's command line and imports nothing from the engine; a settings call made when no engine answers fails with the library's existing engine-unavailable failure, starts nothing and changes nothing locally.
- **FR-12**: Settings failures keep the library's structured failure behaviour as every other operation: a failure code the library knows maps to its established failure kind, an unknown code passes through unchanged, the engine's message, every attached detail and the operation's own failure outcome reach the caller unchanged, an incompatible protocol version produces the library's single version-mismatch failure, and no failure is retried.
- **FR-13**: The library's documentation describes the settings operations and the configured-state query in the same place and voice as its other operations — the parameters accepted, the outcome fields returned, the source, restart and masking semantics, and that configuration is reached only through the engine's runtime — in agreement with the delivered behaviour; the text is judged by reading it.
- **FR-14**: The library's checks prove each behaviour above at the level of its existing operations: the published surface, invocation both individually and generically, refusal of invalid parameters before any request, structured outcomes and refusals against a locally served listener that speaks the contract, absence of configuration-file and environment access, identical results for a same-machine and an over-the-network connection, and the absence of secret values in outcomes, errors and representations.

## User Stories

- As a client, I want the engine's settings catalog with effective values, sources, descriptions, secret flags and restart requirements from one library call, so that I can show the owner what the engine is running with and where each value comes from.
- As a client, I want to set and remove a setting through the library and learn whether the change is in effect immediately or needs a restart and whether an environment value still overrides it, so that I can tell the owner the truth about what is now effective.
- As a client, I want to ask the engine whether it is configured and what minimal data must be set, so that I can present the unconfigured state without duplicating the engine's rules.
- As the owner, I want a secret I enter to be masked in every answer and never repeated back, so that credentials do not leak into my session or its history.
- As a client running against an engine on another machine, I want the same settings operations and the same structured failures as on my own machine, so that configuring a remote engine needs no separate path.
- As a maintainer, I want the library's published surface and documentation to list exactly the settings operations the contract defines, so that callers can discover them like every other operation.

## Acceptance Criteria

- **AC-1**: The library's published operation surface contains the four settings operations and the configured-state query, each with the parameters and outcome fields the published contract defines, and contains no settings-related operation beyond them.
- **AC-2**: Each settings operation and the configured-state query can be invoked on its own and through the generic named-operation invocation, and a call with an unknown, missing-required or wrongly typed parameter is refused before any request is made.
- **AC-3**: Listing settings returns, for every published setting, its catalog facts, effective value, source, secret flag and restart requirement, with secret settings shown only in masked form.
- **AC-4**: Reading, setting and removing a setting return the resulting effective state with its source, the immediate-or-restart notice and the overriding-environment indication; engine refusals reach the caller as structured failures with the engine's code, message and attached detail unchanged.
- **AC-5**: No secret value appears in any returned outcome, in any raised failure or in the textual representation of any library object, including a secret value the caller has just supplied for a setting.
- **AC-6**: The configured-state outcome states configured or not configured and, when not configured, the minimal data that must be set, and is produced only from the engine's reply.
- **AC-7**: For the same engine replies, a same-machine connection and an over-the-network connection yield identical settings outcomes and identical structured failures; with no engine answering, a settings call fails as engine-unavailable and changes nothing locally.
- **AC-8**: Settings failures preserve the library's structured failure behaviour: known codes map to their established failure kinds, unknown codes pass through unchanged, attached details and the failure outcome are preserved, an incompatible protocol version yields the single version-mismatch failure, and nothing is retried.
- **AC-9**: The library's documentation describes the settings operations and the configured-state query with their parameters, outcome fields, source, restart and masking semantics and the engine-only configuration path, in agreement with the delivered behaviour.
- **AC-10**: The package still declares no third-party runtime dependency, still builds, installs and imports without network access and without the engine, and the library's existing operation, streaming, event, conversation, connection and packaging checks all pass without being weakened or removed.

## Work Packages

### 1. Settings operations and the configured state in the library's published surface
- The library offers the engine's runtime settings operations — list the settings catalog with effective values, read one setting, set one setting, and remove a stored value of a setting — as ordinary operations of its published surface, each accepting exactly the parameters and returning exactly the outcome fields the published daemon contract defines and nothing invented beyond it.
- Each settings operation and the configured-state query is reachable both on its own and through the library's generic named-operation invocation, and each appears in the library's discoverable operation surface.
- A library call of a settings operation with an unknown parameter, a missing required parameter or a wrongly typed parameter is refused before any request reaches an engine, naming the offending parameter; optional parameters the caller omits are not sent.
- The library offers the engine's configured-state query as an ordinary operation of the same surface; its structured outcome states whether the engine is configured and, when it is not, the minimal data that must be set; the library never determines configuredness itself from configuration files or the environment.
- The library's published operation surface contains the four settings operations and the configured-state query, each with the parameters and outcome fields the published contract defines, and contains no settings-related operation beyond them.
- Each settings operation and the configured-state query can be invoked on its own and through the generic named-operation invocation, and a call with an unknown, missing-required or wrongly typed parameter is refused before any request is made.

### 2. Contents of settings outcomes: catalog, source, restart notice and masked secrets
- Listing settings returns, for every setting the engine publishes, the catalog facts — canonical key, value type and validation, default value, scope, description, whether the value is a secret, whether a change needs a restart — and the environment aliases the engine understands, together with the effective value and the source of that effective value, so that a caller can present key, value, source and description together.
- Reading one setting returns that setting's effective value and the source of that effective value in the same structured form as the listing; a setting key the engine does not accept reaches the caller as the engine's structured failure and never as an empty success.
- Setting a setting reports the resulting effective state of that setting: the new source of the effective value, whether the change is in effect immediately or needs a restart, and a clear indication when an environment value still overrides the stored one; a value the engine rejects or a setting key the engine does not accept reaches the caller as the engine's structured failure with its code, message and attached detail unchanged.
- Removing a stored value of a setting reports the state that then applies — the default or the overriding environment value — together with the same restart notice; removing a value when nothing is stored yields exactly what the engine reports, delivered as the engine's structured success or structured failure, with no outcome invented by the library.
- Secrets are never disclosed by the library: a secret setting's value is visible only in the masked form the engine reports, both in the listing and when reading one setting; a secret value the caller supplies when setting a setting is never repeated in the returned outcome and never appears in any error or in the textual representation of any result, error or library object; the library never reconstructs, stores or caches a secret value.
- Listing settings returns, for every published setting, its catalog facts, effective value, source, secret flag and restart requirement, with secret settings shown only in masked form.
- Reading, setting and removing a setting return the resulting effective state with its source, the immediate-or-restart notice and the overriding-environment indication; engine refusals reach the caller as structured failures with the engine's code, message and attached detail unchanged.
- No secret value appears in any returned outcome, in any raised failure or in the textual representation of any library object, including a secret value the caller has just supplied for a setting.
- The configured-state outcome states configured or not configured and, when not configured, the minimal data that must be set, and is produced only from the engine's reply.

### 3. One behaviour for same-machine and remote engines with the library's structured failures
- The settings operations and the configured-state query behave identically over a same-machine connection and over a connection to an engine on another machine: the same parameters, the same structured outcomes and the same structured failures for the same engine replies, with no operation available only over one route and no local shortcut.
- The library reaches configuration only through the published daemon contract: it never reads or writes configuration files, never sets or changes its own process environment for the engine, never invokes the engine's command line and imports nothing from the engine; a settings call made when no engine answers fails with the library's existing engine-unavailable failure, starts nothing and changes nothing locally.
- Settings failures keep the library's structured failure behaviour as every other operation: a failure code the library knows maps to its established failure kind, an unknown code passes through unchanged, the engine's message, every attached detail and the operation's own failure outcome reach the caller unchanged, an incompatible protocol version produces the library's single version-mismatch failure, and no failure is retried.
- For the same engine replies, a same-machine connection and an over-the-network connection yield identical settings outcomes and identical structured failures; with no engine answering, a settings call fails as engine-unavailable and changes nothing locally.
- Settings failures preserve the library's structured failure behaviour: known codes map to their established failure kinds, unknown codes pass through unchanged, attached details and the failure outcome are preserved, an incompatible protocol version yields the single version-mismatch failure, and nothing is retried.

### 4. Documented delivery with the package's dependencies unchanged
- The library's documentation describes the settings operations and the configured-state query in the same place and voice as its other operations — the parameters accepted, the outcome fields returned, the source, restart and masking semantics, and that configuration is reached only through the engine's runtime — in agreement with the delivered behaviour; the text is judged by reading it.
- The library's checks prove each behaviour above at the level of its existing operations: the published surface, invocation both individually and generically, refusal of invalid parameters before any request, structured outcomes and refusals against a locally served listener that speaks the contract, absence of configuration-file and environment access, identical results for a same-machine and an over-the-network connection, and the absence of secret values in outcomes, errors and representations.
- The library's documentation describes the settings operations and the configured-state query with their parameters, outcome fields, source, restart and masking semantics and the engine-only configuration path, in agreement with the delivered behaviour.
- The package still declares no third-party runtime dependency, still builds, installs and imports without network access and without the engine, and the library's existing operation, streaming, event, conversation, connection and packaging checks all pass without being weakened or removed.

## End-to-end Scope

—

## Scope Boundaries

- The library's published operation surface: the four runtime settings operations (list, read one, set, remove) and the engine's configured-state query, with the parameters and outcome fields the published daemon contract defines.
- The content of the settings outcomes as the library delivers them: catalog facts for every setting, effective value, source of the effective value (environment, stored value or default), immediate-or-restart notice, overriding-environment indication, and secrets only in masked form.
- The configured-state outcome: whether the engine is configured and, when it is not, the minimal data that must be set.
- Structured failure behaviour for these operations: refusal of invalid parameters before any request, engine refusals carried with their code, message, attached detail and failure outcome unchanged, unknown failure codes preserved, a single version-mismatch failure, and no retry.
- The same behaviour over a same-machine connection and an over-the-network connection, with no configuration-file access, no process environment change and no engine command line use.
- Checks in this repository proving each behaviour above, and the library's documentation of the new operations.
- Package hygiene: no third-party runtime dependency, and the package still builds, installs and imports without network access.
- The engine's settings catalog, validation rules, defaults, precedence, secret store, the engine-side settings operations and the engine's configured-state determination and broken key/endpoint diagnosis — these belong to the engine repository.
- Forgel Code's settings panel, its text subcommands and its equivalent command-line configuration command — these belong to the client repository.
- The unconfigured-engine presentation, the free-text explanation on an unconfigured engine, the no-echo prompt for a secret, and the client's command surface.
- Bootstrap and connection settings that decide which engine or daemon a client talks to, and any connection command (D-167).
- Handling of secret-like text in free-text messages, the model instruction about such text, and the client's display-side masking (D-170, D-172).
- Removal of task acceptance and of deploy, and the command-layer cleanup.
- Remote access token administration, daemon life cycle, engine discovery changes, or any new transport behaviour — the library keeps its current connection and authorization behaviour.
- Changing the library's existing operations, its connection rules, its streaming behaviour or its protocol-version handling.
- A full documentation rewrite; only the library's description of its operations is brought into line with the delivered behaviour.

## Risks

- The names, parameters and outcome fields are fixed by the engine tasks of this release; if they land differently than assumed, the library's surface, checks and documentation must be realigned, which may cause rework.
- A secret value supplied when setting a setting travels inside the engine's own refusal message if the engine echoes it; the library must carry the engine's message unchanged while itself never adding the secret, so a leaking engine message would surface — that guarantee belongs to the engine side.
- Adding operations touches the checks that assert the exact published surface and that every operation can be streamed; these must be extended, and relaxing or trimming them instead would hide a missing or invented operation.
- Because result fields reach the caller as the engine reports them, a catalog or outcome field the contract publishes but the library's declared surface omits would stay undiscoverable; both the declared surface and the documentation must match the contract.
- While documenting the operations an automated check that inspects documentation text could be introduced, contradicting the rule that documentation is judged only by reading.
- This task does not touch the declared end-to-end scenarios, so the settings flow through the client is proven end-to-end only by the release audit; a gap on the engine or client side would not surface inside this repository.

## Open Questions

- None.

## Assumptions

- The published contract that defines the settings operations and the configured-state query is delivered by the engine tasks of this same release, which are ordered before this task, so this task mirrors a contract that exists when it runs.
- The names, parameters and outcome fields of the settings operations and the configured-state query are those of the published contract; the library presents them the way it presents its existing operations and documents them.
- Secrets are masked by the engine before they reach the library; the library has no way to unmask them and does not try to.
- Whether removing a setting with nothing stored succeeds or fails is the engine's decision; the library passes through whatever the engine reports and invents no outcome.
- The configured state comes from the engine as an ordinary query operation, because the engine owns whether a model key is present and what minimal data is missing.
- The settings operations are, like every other operation of the contract, also available through the library's existing streaming invocation; no separate streaming mode is introduced for them.
- This repository's established way of proving the library — checks that run it against a locally served listener speaking the published contract, with no engine installed — remains its proof; the real-engine end-to-end proof of the settings flow belongs to the engine repository's declared scenarios and to the release audit.
- Bootstrap and connection settings are not catalog settings published by the contract, so the library's settings operations cover only catalog settings.

## Related Documents

- README.md
- AGENTS.md
- FORGEL.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for the client library's settings operations and configured-state query.
- 1.1.0 — corrected the specification: work packages carry titles and integer indices, every requirement and acceptance criterion is grouped exactly once, and the whole document states behaviour only.
