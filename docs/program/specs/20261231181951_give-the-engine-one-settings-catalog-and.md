# Task Spec: Give the engine one settings catalog and a validated settings store

## Document Information

| Field | Value |
|-------|-------|
| Feature | Give the engine one settings catalog and a validated settings store |
| Project | — |
| Task | `20261231181951_give-the-engine-one-settings-catalog-and` |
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

The engine reads its runtime settings today from several separate places — engine-wide configuration, per-project configuration, environment values and the engine secret store — with each reader parsing and validating its own names. There is no single authoritative description of which settings exist, what values they accept, what their defaults are, where a value came from, which changes need a restart, or which values are secret. Consequently nothing can reliably list, read, change or reset engine settings from outside the engine, an unknown or misspelled setting name is not clearly refused, an environment override is invisible, and secret values are handled ad hoc.

**Outcome:** The engine owns one catalog describing every runtime setting it reads, including its canonical name, value type and validation, default, scope, description, secret flag, whether a change is immediate or needs a restart, and the environment-variable aliases it already honours. Only settings from that catalog can be stored or changed; anything else, including a name shaped like an environment variable, is refused with a clear message and changes nothing. Stored values persist across an engine restart, effective values resolve as environment over stored over default, the source of every effective value is reported so an environment override is visible, a restart-requiring setting says so, and secret settings live in the engine secret store and are masked in every view and never returned, echoed or written into any transcript, history, record or report. Test-only internal settings and bootstrap/connection settings are outside the catalog, and configuration already present in an installation keeps working exactly as before.

## Product Intent

The owner is preparing Forgel and Forgel Code for a public launch: a newcomer must be able to understand the engine's configuration state immediately and configure the engine from the client. Everything the owner configures must be owned and validated by the engine at runtime, with the client only as the interface, so there has to be one engine-side truth about which settings exist, what they accept, where their value comes from and which of them are secrets. This task builds that truth; the client-facing surfaces read it later in the same release.

## User Experience

The owner gets one consistent answer about the engine's settings: every setting the engine actually reads is described with what it accepts, what it defaults to, what it is for, whether it is a secret and whether changing it needs a restart. A value the engine cannot use is refused with an explanation of the rule that was broken and nothing changes; a valid value takes effect as the catalog says it does, immediately or after a restart, and survives a restart. When an environment value is in force above a stored value, the owner sees that the environment is the source and that a stored value sits beneath it, so an apparently ignored change is explained. Secret values are never shown back and never appear in the conversation, the input history or any report, and are masked wherever settings are listed. Configuration already present in an existing installation keeps behaving exactly as it did.

## Roadmap

—

## Goals

- One authoritative engine-side description of every runtime setting the engine reads.
- Only catalog settings can be stored or changed; unknown names and arbitrary environment-variable names are refused clearly and change nothing.
- Effective values resolve as environment over stored over default, with the source always reported and an environment override visible.
- Restart-requiring settings say so; immediately applied ones are used without a restart.
- Secrets live in the engine secret store, are masked everywhere and never leak into answers, transcripts, input history, records or reports.
- Existing installations keep working unchanged.

## Non-Goals

- Exposing settings operations over the daemon interface (delivered by a later task of the same release).
- The client library, the client's settings panel, the client's text subcommands and the equivalent client command-line command (later tasks of the same release).
- The unconfigured-engine state, the definition of a configured engine, and the diagnosis of a broken model key/endpoint pair (later tasks of the same release).
- Secrets in free-text messages, the removal of the runtime interception, and the model instruction about a compromised secret (later task of the same release).
- Removal of task acceptance, removal of deploy, and the cleanup of the obsolete command layer (separate tasks).
- Bootstrap and connection settings that decide which engine or daemon a client talks to, or where the engine is installed.
- Renaming existing environment variables, changing the meaning of existing configuration, or migrating already stored configuration.
- A full documentation rewrite; only configuration and settings text is brought into line with the delivered behaviour.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-175: The engine owns one settings catalog of every runtime setting it reads — canonical key, value type and validation, default, scope (engine-wide, project or secret), description, secret flag, immediate-or-restart, and the environment-variable aliases the engine already understands; only catalog settings can be set and arbitrary environment variables are rejected; test-only internal variables are not in the catalog. Precedence stays environment variable over stored value over default, an environment override is shown to the user, a restart-requiring setting says so, and secrets live in the engine's secret store, are never returned, echoed or written to the transcript or input history, and setting a secret asks for its value without echo. | Owner request, sections 2.1-2.3; recorded decision log |
| — | D-166: Configured means a model key is present; defaults or stored values for the model endpoint and model name are sufficient and all other settings are optional; a failing key/endpoint pair must produce a clear explanation instead of a generic model failure. | Owner request, Decisions section and sections 2.6-2.7; recorded decision log |
| — | D-167: Bootstrap and connection settings that decide which engine or daemon the client talks to are outside configuration and stay with the command line and installer; no connection command is added. | Owner request, section 2.4; recorded decision log |
| — | D-173: The client is only the interface: it never reads or writes configuration files and never sets its own process environment for the engine, and every configuration read and write goes through the engine's runtime settings operations. | Owner request, section 2.5 and Product intent; recorded decision log |
| — | D-123: Automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | Recorded decision log |

## Functional Requirements

- **FR-1**: The engine keeps exactly one catalog of the runtime settings it reads: every setting the engine reads at runtime is described there, and no runtime setting is read outside it.
- **FR-2**: For every catalog setting the catalog states its canonical name, the kind of value it accepts together with the validation that applies, its default or the statement that it has none, its scope (engine-wide, per project, or secret), a human-readable description, whether the value is a secret, whether a change takes effect immediately or needs a restart, and every environment-variable alias the engine already honours for it.
- **FR-3**: Settings that exist only to drive tests are not in the catalog.
- **FR-4**: Settings that decide which engine or daemon a client talks to, or where the engine is installed, are not in the catalog and stay outside configuration.
- **FR-5**: Only settings named in the catalog can be stored or changed; any attempt outside the catalog — including a name shaped like an environment variable — is refused with a clear message that the setting is unknown, and the refusal leaves stored and effective values unchanged.
- **FR-6**: A value that does not satisfy the setting's declared validation is refused with a clear message naming the setting and the rule it broke, and the stored and effective values stay exactly as they were.
- **FR-7**: A valid value is stored in the engine's own state, survives a restart of the engine, and nothing outside the catalog is ever stored as a setting.
- **FR-8**: Removing a stored value makes the default or an overriding environment value apply again; removing a value that is not stored reports that nothing was stored and changes nothing.
- **FR-9**: The effective value of a setting is the environment value over the stored value over the default, for every setting including secrets; a project-scoped stored value affects only the project it was stored for, and an engine-wide stored value affects the whole engine.
- **FR-10**: Every answer about a setting reports the source of its effective value — environment, stored value, or default — and when an environment value overrides a stored value the answer states both that the effective value comes from the environment and that a stored value exists beneath it.
- **FR-11**: Every setting is marked as taking effect immediately or needing a restart; a restart-requiring setting says so when it is changed and the running engine keeps its current value until it restarts, while an immediately applied value is used by the engine's subsequent work without a restart.
- **FR-12**: An environment-variable alias and the canonical name of a setting address one and the same setting: reading or writing through either yields the same setting, the same effective value and the same source, and one setting never appears twice in the catalog.
- **FR-13**: A secret setting's value lives in the engine secret store and never in ordinary stored settings; no answer ever contains a secret value — a listing shows a masked placeholder together with whether the secret is set and from where, and setting or removing a secret confirms the outcome without repeating the value.
- **FR-14**: A secret value never appears in an error message, a conversation transcript, the input history, the engine's records, a report, or any other artifact the engine writes.
- **FR-15**: A secret with an empty or a multi-line value is refused with a clear message, and removing a stored secret returns the effective state to the environment value or to unset.
- **FR-16**: Configuration already present in an installation — engine-wide configuration, per-project configuration and the environment values the engine already understands — keeps its current meaning, current defaults and current effect, and is resolved through the same catalog.

## User Stories

- As the owner, I want one truthful description of every setting the engine reads, so that I know what I can configure and what each value accepts.
- As the owner, I want a value the engine cannot use to be refused with a clear reason and nothing changed, so that a typo never silently breaks my engine.
- As the owner, I want to see where an effective value comes from, so that an environment value overriding my stored value is explained instead of looking ignored.
- As the owner, I want to be told when a change needs a restart, so that I understand why the running engine still behaves as before.
- As the owner, I want secret values never shown back and never written into my conversation, my input history or any report, so that credentials do not leak.
- As the owner, I want configuration that already exists in my installation to keep working exactly as before, so that this change does not break my running setup.

## Acceptance Criteria

- **AC-1**: The catalog the engine reports describes every runtime setting the engine reads: each entry carries the canonical name, accepted value kind and validation, default or the statement that it has none, scope, description, secret flag, immediate-or-restart marker and aliases, every description is readable text, and no two entries describe the same setting.
- **AC-2**: For every setting the engine reads today, the value the engine actually behaves with is the value the catalog resolves, so changing the effective value through the catalog changes the engine's behaviour and no runtime setting is read anywhere else.
- **AC-3**: The catalog the engine reports contains no setting that exists only to drive tests and none of the bootstrap or connection settings that decide which engine or daemon a client talks to or where the engine is installed.
- **AC-4**: An attempt to store or change a setting outside the catalog — including a name shaped like an environment variable — is refused with a clear message, the stored settings and effective values are unchanged afterwards, and stored settings contain no name outside the catalog.
- **AC-5**: An invalid value for a catalog setting is refused with a message naming the setting and the rejected rule, and both the stored and the effective value remain unchanged.
- **AC-6**: A valid stored value, and a stored secret, are still in effect after the engine restarts.
- **AC-7**: Removing a stored value returns the effective value to the default or to the environment value, and removing a value that is not stored reports that nothing was stored and changes nothing.
- **AC-8**: With an environment value, a stored value and a default all present for a setting, the effective value is the environment value and its reported source names the environment; with no environment value the stored value wins over the default; with neither the default applies.
- **AC-9**: When an environment value overrides a stored value, the answer names the environment override and the stored value beneath it, so a stored change that has no effect is explained.
- **AC-10**: Setting an immediately applied setting changes the value the engine uses in its subsequent work without a restart, while setting a restart-requiring setting reports that a restart is needed and the running engine keeps its previous value until it restarts.
- **AC-11**: Reading or setting a setting through one of its environment-variable aliases and through its canonical name yields the same setting, the same effective value and the same source.
- **AC-12**: No answer about a secret — listing, reading, setting, removing or an error — contains any part of the secret value, and the listing shows a masked placeholder together with whether the secret is set and from where.
- **AC-13**: After a secret is stored and used, its value appears in no error message, conversation transcript, input history, engine record or report.
- **AC-14**: A secret with an empty or a multi-line value is refused with a clear message, and removing a stored secret returns the effective state to the environment value or to unset.
- **AC-15**: Configuration already present in an installation — engine-wide configuration, per-project configuration and existing environment values — produces the same effective values and the same engine behaviour as before this change, and existing checks covering that configuration and behaviour still hold unchanged.

## Work Packages

### 1. One catalog of the runtime settings the engine reads
- The engine keeps exactly one catalog of the runtime settings it reads: every setting the engine reads at runtime is described there, and no runtime setting is read outside it.
- For every catalog setting the catalog states its canonical name, the kind of value it accepts together with the validation that applies, its default or the statement that it has none, its scope (engine-wide, per project, or secret), a human-readable description, whether the value is a secret, whether a change takes effect immediately or needs a restart, and every environment-variable alias the engine already honours for it.
- Settings that exist only to drive tests are not in the catalog.
- Settings that decide which engine or daemon a client talks to, or where the engine is installed, are not in the catalog and stay outside configuration.
- The catalog the engine reports describes every runtime setting the engine reads: each entry carries the canonical name, accepted value kind and validation, default or the statement that it has none, scope, description, secret flag, immediate-or-restart marker and aliases, every description is readable text, and no two entries describe the same setting.
- For every setting the engine reads today, the value the engine actually behaves with is the value the catalog resolves, so changing the effective value through the catalog changes the engine's behaviour and no runtime setting is read anywhere else.
- The catalog the engine reports contains no setting that exists only to drive tests and none of the bootstrap or connection settings that decide which engine or daemon a client talks to or where the engine is installed.

### 2. A validated store that refuses anything outside the catalog
- Only settings named in the catalog can be stored or changed; any attempt outside the catalog — including a name shaped like an environment variable — is refused with a clear message that the setting is unknown, and the refusal leaves stored and effective values unchanged.
- A value that does not satisfy the setting's declared validation is refused with a clear message naming the setting and the rule it broke, and the stored and effective values stay exactly as they were.
- A valid value is stored in the engine's own state, survives a restart of the engine, and nothing outside the catalog is ever stored as a setting.
- Removing a stored value makes the default or an overriding environment value apply again; removing a value that is not stored reports that nothing was stored and changes nothing.
- An attempt to store or change a setting outside the catalog — including a name shaped like an environment variable — is refused with a clear message, the stored settings and effective values are unchanged afterwards, and stored settings contain no name outside the catalog.
- An invalid value for a catalog setting is refused with a message naming the setting and the rejected rule, and both the stored and the effective value remain unchanged.
- A valid stored value, and a stored secret, are still in effect after the engine restarts.
- Removing a stored value returns the effective value to the default or to the environment value, and removing a value that is not stored reports that nothing was stored and changes nothing.

### 3. Effective values, their source, and the restart marker
- The effective value of a setting is the environment value over the stored value over the default, for every setting including secrets; a project-scoped stored value affects only the project it was stored for, and an engine-wide stored value affects the whole engine.
- Every answer about a setting reports the source of its effective value — environment, stored value, or default — and when an environment value overrides a stored value the answer states both that the effective value comes from the environment and that a stored value exists beneath it.
- Every setting is marked as taking effect immediately or needing a restart; a restart-requiring setting says so when it is changed and the running engine keeps its current value until it restarts, while an immediately applied value is used by the engine's subsequent work without a restart.
- An environment-variable alias and the canonical name of a setting address one and the same setting: reading or writing through either yields the same setting, the same effective value and the same source, and one setting never appears twice in the catalog.
- With an environment value, a stored value and a default all present for a setting, the effective value is the environment value and its reported source names the environment; with no environment value the stored value wins over the default; with neither the default applies.
- When an environment value overrides a stored value, the answer names the environment override and the stored value beneath it, so a stored change that has no effect is explained.
- Setting an immediately applied setting changes the value the engine uses in its subsequent work without a restart, while setting a restart-requiring setting reports that a restart is needed and the running engine keeps its previous value until it restarts.
- Reading or setting a setting through one of its environment-variable aliases and through its canonical name yields the same setting, the same effective value and the same source.

### 4. Secret settings kept in the engine secret store and never shown
- A secret setting's value lives in the engine secret store and never in ordinary stored settings; no answer ever contains a secret value — a listing shows a masked placeholder together with whether the secret is set and from where, and setting or removing a secret confirms the outcome without repeating the value.
- A secret value never appears in an error message, a conversation transcript, the input history, the engine's records, a report, or any other artifact the engine writes.
- A secret with an empty or a multi-line value is refused with a clear message, and removing a stored secret returns the effective state to the environment value or to unset.
- No answer about a secret — listing, reading, setting, removing or an error — contains any part of the secret value, and the listing shows a masked placeholder together with whether the secret is set and from where.
- After a secret is stored and used, its value appears in no error message, conversation transcript, input history, engine record or report.
- A secret with an empty or a multi-line value is refused with a clear message, and removing a stored secret returns the effective state to the environment value or to unset.

### 5. Configuration already present keeps working
- Configuration already present in an installation — engine-wide configuration, per-project configuration and the environment values the engine already understands — keeps its current meaning, current defaults and current effect, and is resolved through the same catalog.
- Configuration already present in an installation — engine-wide configuration, per-project configuration and existing environment values — produces the same effective values and the same engine behaviour as before this change, and existing checks covering that configuration and behaviour still hold unchanged.

## End-to-end Scope

—

## Scope Boundaries

- One engine-side catalog describing every runtime setting the engine reads, with canonical name, value type and validation, default, scope, description, secret flag, immediate-or-restart marker and the environment-variable aliases the engine already understands.
- A validated settings store that persists only catalog settings, refuses anything else including arbitrary environment-variable names, and survives an engine restart.
- Effective value resolution with environment over stored over default, reporting of the source of each effective value, visibility of an environment override, and the restart marker.
- Secret settings kept in the engine secret store, masked in every view and never returned, echoed or persisted into conversation history, input history, engine records or reports.
- Removal of a stored value so that the default or an overriding environment value applies again.
- Keeping all configuration that already exists — engine-wide configuration, per-project configuration and existing environment values — working with unchanged meaning, defaults and effect.
- Bringing the settings and configuration text that describes this behaviour into line, judged by review of the text.
- Exposing settings operations over the daemon interface (delivered by a later task of the same release).
- The client library, the client's settings panel, the client's text subcommands and the equivalent client command-line command (later tasks of the same release).
- The unconfigured-engine state, the definition of a configured engine, and the diagnosis of a broken model key/endpoint pair (later tasks of the same release).
- Secrets in free-text messages, the removal of the runtime interception, and the model instruction about a compromised secret (later task of the same release).
- Removal of task acceptance, removal of deploy, and the cleanup of the obsolete command layer (separate tasks).
- Bootstrap and connection settings that decide which engine or daemon a client talks to, or where the engine is installed.
- Renaming existing environment variables, changing the meaning of existing configuration, or migrating already stored configuration.
- A full documentation rewrite; only configuration and settings text is brought into line with the delivered behaviour.

## Risks

- An incomplete catalog leaves a runtime setting unreachable, or leaves two paths that read the same setting differently; the risk is highest for settings consulted in many places.
- A catalog that lists settings the engine does not actually read would let the owner change a value that has no effect, which the acceptance forbids.
- Secret handling can regress into leaking a value through an error message, a confirmation reply, the conversation transcript, the input history or a report.
- Existing checks that depend on today's configuration resolution may need to be brought into line; the temptation to weaken or delete them must be resisted and their coverage kept.
- Marking a setting as immediately applied when the running engine actually keeps the old value would make the restart marker untruthful; the marker must reflect what the engine really does.
- Because the settings operations a client uses and the client surfaces belong to later tasks, this task alone does not demonstrate the owner-visible configuration flow end to end; that proof is owed by the following tasks of the release and must not be assumed from this one.
- A test-only setting could be catalogued by mistake, exposing an internal test knob as a product setting.

## Open Questions

- None.

## Assumptions

- The catalog spans the engine-wide and per-project runtime settings the engine actually reads plus the secrets already held in the engine secret store; it reuses the environment-variable aliases the engine already honours instead of inventing new names.
- Resetting a setting means removing its stored value so that a default or an overriding environment value applies again.
- The model endpoint and the model name have defaults in the catalog so that a model key alone makes an engine configured (D-166); a secret with no default is described in the catalog as having none.
- A setting is marked as needing a restart only when the running engine genuinely cannot pick up a new value without restarting; a value consulted per operation is marked as taking effect immediately.
- Stored engine-wide and per-project configuration stays where it is today and is resolved through the catalog; this task does not move stored configuration to another form.
- The owner-visible flow — listing, reading, changing and resetting settings from the engine's running interface and from the client, the settings panel, the unconfigured state and the key/endpoint diagnosis — is delivered by later tasks of the same release, so this task is proven by the repository's own unit checks and by review of the configuration and settings text.
- Settings that exist only to drive tests stay outside the catalog even though the engine reads them.

## Related Documents

- PLAN.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — initial specification of the engine-owned settings catalog and validated settings store.
- 1.1.0 — grouped requirements and acceptance into five cohesive work packages and removed implementation detail from every behavioural field.
- 1.2.0 — gave each work package its title and kept the package indices as integers.
- 1.3.0 — removed the remaining runtime wording from the constraints and refined the packaging notes.
