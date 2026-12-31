# Feature: Complete Forgel Code's command surface, engine-owned runtime configuration, secret handling in messages, and removal of task acceptance and deploy

## Document Information

| Field | Value |
|-------|-------|
| Feature | Complete Forgel Code's command surface, engine-owned runtime configuration, secret handling in messages, and removal of task acceptance and deploy |
| Project | `forgel-1d2bf685` |
| Task | — |
| Plan | — |
| Repository | — |
| Status | New |
| Version | 1.0.0 |
| Created | 2026-12-30T20:54:28+00:00 |
| Source | Local console request (local) |
| Author | Forgel project agent |

## Research

- No external research was required for this request; all facts come from the owner's request and the project's existing layered architecture: the engine owns the daemon runtime interface, a thin client library (SDK) wraps that interface, and Forgel Code is a thin terminal client built on that library, importing nothing from the engine.

## Overview

A single product request across the engine repository and the Forgel Code client repository, preparing both for a public launch. It makes the client's command experience complete and usable: slash commands actually receive their arguments, a help command lists every command with syntax and description, suggestions distinguish command name, arguments and description by colour while the owner types, suggestion lists are capped, project and task arguments offer choices drawn from available projects and the current release's tasks while arbitrary text stays allowed, and every command in the surface has a working handler with a clear explanation for invalid or incomplete input. The engine owns one settings catalog covering every runtime setting it reads, exposes settings read and write operations at runtime for local and remote engines, keeps environment over stored over default precedence, masks and never echoes secrets, and in Forgel Code those become a settings panel plus text subcommands. An unconfigured engine shows a clear state where only configuration, help and exit work and free text is explained rather than sent to the model; a failing model key/endpoint pair produces a clear explanation verified against a real failing call. The runtime stops intercepting secret-like free text and the model instead warns the owner that the secret is compromised and must be regenerated and passed through configuration. Finally, task acceptance and deploy are removed everywhere with their legacy acceptance compatibility machinery, and the command layer, help, diagnostics and command documentation are brought into line with the commands that actually exist.

## Product Intent

The owner wants Forgel Code and the engine ready for a public Show HN launch. A newcomer must be able to open Forgel Code, understand the engine's configuration state immediately, configure it from the client, discover every available command with its syntax and description, and use the commands without hitting broken or obsolete functionality. Everything the owner configures must be owned and validated by the engine at runtime; the client is only the interface. Obsolete task-acceptance and deploy commands must disappear completely so the product presents a clean command surface. Secrets sent in a model message must be handled by the model itself with a clear warning to the owner, not by a runtime interception that produces false positives. The request targets the current Forgel engine repository and the Forgel Code client repository, with changes in the engine wherever the configured experience requires it.

## User Experience

Main flow in Forgel Code: the owner opens the client in a terminal. If the engine has no model key, the screen states clearly that the engine is not configured, shows the minimal data to set and the commands to use; only the settings, help and exit commands work and any typed message receives a clear explanation that it was not sent to the model, while the session stays usable. Through the settings command — a grouped settings panel or text subcommands to list, read, set and remove a setting — the owner enters a model key without echo, sees what is effective and where each value comes from, is told when a change needs a restart or is overridden by an environment variable, and never sees a secret value echoed anywhere. Once configured, normal free text reaches the model; if the key and endpoint pair does not work, the owner gets a clear explanation that one of them is specified incorrectly instead of a generic model failure. Typing a slash command shows suggestions where command name, arguments and description are visually distinct by colour, capped at eight; moving to a project or task argument shows choices — available projects, and tasks of the current release only — while typed text is always accepted. Arguments typed after a command name reach the command instead of staying in the input window, a help command lists every command with syntax and a short description, and an invalid or incomplete command explains what is wrong and what to do next. A message that contains a secret-like value reaches the model unchanged and the model warns that the secret is compromised, must be regenerated and must be passed through configuration, without repeating it. Task acceptance and deploy no longer appear anywhere, and rework remains.

What this replaces: the current slash-command argument handling that leaves typed arguments in the input, the missing help and argument choices, the runtime's own blocking reply for secret-like free text, and the remaining accept and deploy commands with their legacy compatibility machinery and stale help, diagnostic and documentation text. Release approval and rejection gates, reconciliation decisions, file-proposal decisions and the meaning of acceptance criteria are untouched.

## Roadmap

- Forgel Code command surface: working argument handling, a help command listing every command with syntax and description, colour-distinguished suggestion lists capped at eight with project and current-release task choices and free text always allowed, working handlers for the full approved command set (help, configuration, exit with existing session-ending words, list projects, session history, adopt repository, create project, status, list tasks, task cancel/retry/review/rework with task identity, plan a goal, select active project, pause, resume), and clear explanations for invalid or incomplete commands.
- Engine-owned runtime configuration: one settings catalog covering every runtime setting the engine reads with key, type and validation, default, scope, description, secrecy, restart requirement and existing environment-variable aliases; runtime settings operations to list, read, set and remove, working for local and remote engines; unchanged precedence with visible override indication; secrets stored in the secret store, masked and never echoed or written to transcript or input history; Forgel Code settings panel and text subcommands plus the equivalent client command-line command, all going through the client library; bootstrap and connection settings outside configuration with no connection command.
- Unconfigured and misconfigured engine experience: clear unconfigured state with minimal data and commands, only configuration, help and exit working, free text explained as not sent to the model, session staying usable; an engine is configured when a model key is present with defaults or stored values for endpoint and model name; a failing model key/endpoint pair produces a clear explanation verified against a real failing model call.
- Secrets in free-text messages: the runtime no longer intercepts, blocks or classifies secrets in free text; the model is instructed to tell the owner the secret was passed incorrectly and is compromised, must be regenerated and must be passed through the configuration command, without repeating or using it; the client's display-side masking stays unchanged.
- Remove task acceptance completely and everywhere together with the legacy compatibility machinery and data handling built for the removed acceptance stage, without migrating old acceptance state; rework stays.
- Remove deploy everywhere: the client's deploy command, the engine's command-line deploy capability, their handlers, documentation and tests.
- Command layer cleanup: no advertised actions that do not exist, a declared reject action either removed or handled, no obsolete accept operation in the controlling agent and no unknown operation silently becoming rework, dead rejection helper code removed, console command list, help, diagnostics and command documentation matching the commands that exist, dead console commands removed, live commands listed in help and in the console's suggestion and completion list.

## Goals

- A newcomer can see at once whether the engine is configured and can configure it from Forgel Code without touching files or environment variables.
- Every command offered by Forgel Code has correct syntax, a working handler, a help entry, and clear guidance when used incorrectly.
- Command discovery while typing is readable: command, arguments and description are distinguishable by colour, lists are bounded, and project and task arguments offer real choices without forbidding typed text.
- The engine is the single owner of runtime configuration: one catalog, one validation, one secret store, the same behaviour locally and remotely.
- A failing model key/endpoint pair is explained clearly instead of surfacing a generic model failure.
- A secret sent in a free-text message is handled by the model with an explicit compromise warning, while the runtime stops producing false positives by intercepting such messages.
- The product presents a clean command surface: task acceptance and deploy are gone from code, prompts, help, schema, diagnostics, documentation and tests, and every listed command actually exists.

## Non-Goals

- No web interface, no new provider, no new messaging channel.
- No connection or configuration command for bootstrap settings.
- No fix for occasional false masking in the client's display redaction.
- No full documentation rewrite; only command documentation and help text are brought into line with delivered behaviour.
- No change to release approval gates, reconciliation decisions, file-proposal decisions, or the meaning of acceptance criteria.
- No migration or compatibility window for old task acceptance state.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| D-163 | The proposed Forgel Code command set is approved, including rework and excluding task acceptance. | Owner request, Decisions section |
| D-164 | Remove task acceptance everywhere; keep rework. | Owner request, Decisions section and section 4.1 |
| D-165 | Remove legacy acceptance support completely, with no compatibility window; old acceptance state is not migrated. | Owner request, Decisions section and section 4.1 |
| D-166 | Configured means a model key is present; defaults or stored values for endpoint and model name are sufficient, all other settings are optional; a failing key/endpoint pair must produce a clear explanation. | Owner request, Decisions section and sections 2.6 and 2.7 |
| D-167 | Bootstrap and connection settings are confirmed outside configuration; no connection command is added now. | Owner request, Decisions section and section 2.4 |
| D-168 | Defaults: command suggestions cap 8, task suggestions cap 10, project suggestions cap 10, brand-palette colours for suggestion parts. | Owner request, Decisions section and sections 1.3 and 1.4 |
| D-169 | Delete deploy everywhere: the client command, the engine command-line capability, handlers, documentation and tests. | Owner request, Decisions section and section 4.2 |
| D-170 | The client's display-side masking stays as it is; occasional false masking of ordinary words is not part of this request. | Owner request, Decisions section and section 3.3 |
| D-171 | Quick dead-command fixes are included in this request. | Owner request, Decisions section and section 4.3 |
| D-172 | The runtime does not intercept, block or classify secrets in free text; the model itself warns that the secret was passed incorrectly and is compromised, must be regenerated and must be passed through the configuration command, without repeating or using it. | Owner request, section 3 |
| D-173 | The client is only the interface: it never reads or writes configuration files and never sets its own process environment for the engine, and every configuration read and write goes through the engine's runtime settings operations through the client library. | Owner request, section 2.5 and Product intent |
| D-174 | This is one request covering the current Forgel engine repository and the Forgel Code client repository. | Owner request, opening paragraph |

## Functional Requirements

- **FR-1**: A command entered with arguments receives those arguments; the text typed after the command name is consumed by the command and does not remain in the input window.
- **FR-2**: Free text that does not start with a command is delivered as a normal message.
- **FR-3**: A help command lists every available command with its syntax and a short description of what each does; every command shown in help actually works.
- **FR-4**: While the owner types a command, suggestions appear in which the command name, its arguments and its description are visually distinct from one another by colour, using the project's brand palette.
- **FR-5**: The number of command suggestions shown at a time is capped, with a default of eight.
- **FR-6**: When a command accepts a project argument, moving to that argument shows a list of the available projects capped at ten; when it accepts a task argument, it shows tasks of the current release only, capped at ten; the owner can always type arbitrary text instead of choosing a listed value.
- **FR-7**: The client offers working commands for: help; configuration (show, change and reset settings); exit, in addition to the existing session-ending words; listing projects; session history; adopting an existing repository; creating a new project; status; listing tasks; task actions cancel, retry, review and rework taking a task identity; planning a goal; selecting the active project; pause; resume. No task acceptance command exists.
- **FR-8**: Every command in the suggestion list and in help has a working handler and correct syntax.
- **FR-9**: An invalid or incomplete command produces a clear explanation of what is wrong and what to do next; it neither silently does nothing nor sends the command text to the model as a message.
- **FR-10**: The engine owns one settings catalog covering every runtime setting it reads, stating for each setting its canonical key, value type and validation rules, default value, scope (engine-wide, project or secret), description, whether the value is a secret, whether a change takes effect immediately or needs a restart, and the environment-variable aliases the engine already understands.
- **FR-11**: Only settings from the catalog can be set; a request to set any other setting is rejected.
- **FR-12**: Internal variables used only for testing are not part of the catalog.
- **FR-13**: The engine offers settings operations at runtime: list the catalog with effective values, their source and masked secrets; read one setting; set a setting with validation, persistence and application; and remove the stored value of a setting.
- **FR-14**: The settings operations behave the same for a local engine and a remote engine.
- **FR-15**: Configuration precedence remains environment variable over stored value over default, and when an environment variable overrides a stored value the owner sees that clearly.
- **FR-16**: A setting whose change requires a restart says so in the answer.
- **FR-17**: Secret settings are stored in the engine's secret store and their values are never returned in any answer, never echoed, and never written to the conversation transcript or the input history.
- **FR-18**: Setting a secret from the client asks for its value without echo.
- **FR-19**: Bootstrap and connection settings that decide which engine or daemon the client talks to are not offered by the configuration command and stay with the command line and installer; no connection command is added.
- **FR-20**: In Forgel Code, configuration is available as a settings panel and as text subcommands to list, read, set and remove a single setting; the panel groups settings and shows key, value, source and description, masks secrets, and allows editing and resetting.
- **FR-21**: An equivalent configuration command exists on the Forgel Code command line and uses the same runtime operations.
- **FR-22**: The client never reads or writes configuration files and never sets its own process environment for the engine; every configuration read and write goes through the engine's runtime settings operations through the client library.
- **FR-23**: Against an engine that is not configured, the client shows a clear, understandable state saying the engine is not configured, which minimal data must be set and which commands to use.
- **FR-24**: On an unconfigured engine only the configuration, help and exit commands work; any free text other than session-ending words receives a clear explanation that it was not sent to the model because the engine is not configured; the client does not crash and stays usable afterwards.
- **FR-25**: An engine counts as configured when a model key is present; defaults or stored values for the model endpoint and model name are sufficient, and repository-hosting credentials and all other settings are optional.
- **FR-26**: When a model call is made and the key and endpoint pair does not work — a required endpoint is missing or either of the two values is incorrect — the owner receives a clear explanation that the key and endpoint pair does not work and that one of them is specified incorrectly, instead of a generic model failure; this is verified against a real failing model call.
- **FR-27**: The runtime no longer intercepts, blocks or classifies secrets in free-text messages and no longer returns its own reply for such a message; such a message is delivered to the model like any other.
- **FR-28**: The model is instructed to handle a secret sent in a message by replying that the secret was passed incorrectly and is compromised, that it must be regenerated, and that it must be passed through the configuration command, without repeating the secret in its answer and without using it.
- **FR-29**: The client's existing display-side masking stays as it is; occasional false masking of ordinary words is not part of this work.
- **FR-30**: Task acceptance is removed completely and everywhere: there is no acceptance command, action, prompt instruction, help text, schema entry, command-line option or documentation mention of accepting or rejecting a task as a separate acceptance decision; rework and sending work back remain.
- **FR-31**: Legacy compatibility machinery and data handling that existed only for the removed acceptance stage are removed: cleanup of parked review-green tasks, reconciliation of previously accepted tasks, the acceptance resume stage, acceptance reporting and its ledger events, stale diagnostic wording and a stale acceptance section in the cost report; old acceptance state is not migrated.
- **FR-32**: Deploy is removed everywhere: the client's deploy command, the engine's command-line deploy capability, their handlers, documentation and tests.
- **FR-33**: Chat actions and prompt instructions no longer advertise actions that do not exist; a declared reject action is either removed or actually handled; task acceptance actions are gone.
- **FR-34**: The controlling agent does not accept an obsolete accept operation, and an unknown operation is never silently treated as rework.
- **FR-35**: Dead, unused rejection helper code is removed.
- **FR-36**: The engine console's command list, command help, diagnostic output and command documentation name exactly the commands that exist; dead console commands are removed; live commands are listed in help and in the console's suggestion and completion list.
- **FR-37**: Release approval and rejection gates, reconciliation acceptance, file-proposal acceptance and rejection, and the meaning of task acceptance criteria are unchanged.

## User Stories

- As a newcomer, I want Forgel Code to tell me at once that the engine is not configured and exactly which commands to use, so that I can get started without reading source or documentation.
- As the owner, I want to set and change engine settings from Forgel Code through the engine's runtime, so that nothing depends on me editing files or my process environment.
- As the owner, I want to see where an effective value comes from and whether a change needs a restart, so that I understand what my engine is running with.
- As the owner, I want secret values never echoed or stored in my transcript or input history, so that credentials do not leak into my session.
- As the owner, I want to discover every command with its syntax and description while typing, with command, arguments and description easy to tell apart, so that I can use the client without guessing.
- As the owner, I want project and task arguments to offer real choices while still letting me type anything, so that I can address a project or task quickly.
- As the owner, I want commands that take arguments to receive what I typed, so that planning a goal, selecting a project, task actions and configuration all work from the client.
- As the owner, I want a clear explanation when my model key and endpoint pair does not work, so that I know one of them is wrong instead of seeing a vague failure.
- As the owner, I want a message containing a secret to reach the model and the model to tell me the secret is compromised and must be regenerated and passed through configuration, so that ordinary messages are never blocked by a false positive.
- As the owner, I want task acceptance and deploy to be gone everywhere, so that the product shows a clean and truthful command surface.

## Acceptance Criteria

- **AC-1**: A real-terminal end-to-end run proves that typing a slash command shows the command, its arguments and its description in distinct colours; the command list is capped; project and task arguments show choices with tasks drawn from the current release capped at ten; arbitrary text is accepted for an argument.
- **AC-2**: Commands that take arguments work from the interactive client, including planning a goal, selecting a project, task actions with a task identity, and configuration commands.
- **AC-3**: A fresh unconfigured engine shows the clear unconfigured state; only the configuration, help and exit commands work; free text receives the explanation that it was not sent to the model; the session stays usable.
- **AC-4**: After setting a valid model key through configuration, the engine becomes configured and normal messages reach the model.
- **AC-5**: With a bad key/endpoint pair, a real model call produces the clear key/endpoint explanation.
- **AC-6**: A message containing a secret-like value is delivered to the model; the model replies that the secret is compromised and must be regenerated and passed through configuration, without repeating it.
- **AC-7**: Task acceptance and deploy no longer exist in any user-facing command, help, prompt, schema or documentation; rework remains.
- **AC-8**: All repository unit suites and declared end-to-end checks stay green; nothing is weakened or deleted to pass; documentation is verified by review only.

## Work Packages

—

## End-to-end Scope

—

## Scope Boundaries

- No web interface, no new provider, no new messaging channel.
- No connection or configuration command for bootstrap settings.
- No fix for occasional false masking in the client's display redaction.
- No full documentation rewrite; only command documentation and help text are brought into line with delivered behaviour.
- No change to release approval gates, reconciliation decisions, file-proposal decisions, or the meaning of acceptance criteria.
- No migration or compatibility window for old task acceptance state.
- Everything the owner configures is owned and validated by the engine at runtime; the client is only the interface.
- The client never reads or writes configuration files and never sets its own process environment for the engine; every configuration read and write goes through the engine's runtime settings operations through the client library.
- The client stays a thin terminal client that imports nothing from the engine; the engine owns the settings catalog, validation, persistence and secret storage.
- Configuration precedence stays environment variable over stored value over default.
- Secret values never appear in any answer, echo, conversation transcript or input history.
- Bootstrap and connection settings stay with the command line and installer; no connection command is added in this request.
- Task acceptance and deploy are removed with no compatibility window and no migration of old acceptance state.
- Rework stays; release approval and rejection gates, reconciliation decisions, file-proposal acceptance and rejection, and the meaning of task acceptance criteria are not task acceptance and stay untouched.
- Documentation correctness is established by review of the text; no automated test reads a documentation file.
- End-to-end verification runs the real user experience in a real terminal on the full product stack and fails on regression; stubs, fake screens, recorded transcripts and simulated input are never acceptance evidence.
- Do not weaken or delete existing checks to pass; existing terminal scenarios whose screen expectations change are brought into line without removing or weakening their other checks.
- Existing product decisions stay binding, including that the engine may be changed where the configured experience requires it.

## Risks

- Removing task acceptance and deploy touches many existing tests, prompts, schemas and documents; there is a risk of weakening or deleting checks to pass instead of removing only what describes the removed features.
- Legacy acceptance cleanup may surface stale state in existing projects; the request forbids migration, so stale records must fail cleanly rather than silently.
- The unconfigured-engine gate could break existing real-terminal scenarios that run against a not-yet-configured engine if their setup is not brought into line.
- An incomplete settings catalog would leave settings that cannot be configured at runtime, or accept settings that the engine does not actually read.
- Secret masking and no-echo input could regress into leaking a value into the transcript, input history or an error message.
- Verifying a failing model key/endpoint pair against a real failing call depends on a real model endpoint being reachable in the verification environment.
- Suggestion caps could hide a needed command if capping is applied incorrectly or if the cap is not overridable by typing.
- Moving all configuration through the engine's runtime interface may require changes in the client library repository that carries the daemon interface, which the plan must schedule rather than assume.

## Open Questions

- None.

## Assumptions

- The request is implemented across the engine repository and the Forgel Code client repository; settings operations travel over the engine's existing runtime interface to the daemon and through the thin client library that carries that interface, so the client library repository may also need changes and the planner assigns them.
- The settings catalog covers the runtime settings the engine reads today and reuses the engine's existing secret store and existing environment-variable aliases; defaults exist for the model endpoint and model name so that a model key alone makes an engine configured.
- Resetting a setting means removing its stored value so that a default or an overriding environment variable applies again.
- The settings panel is reached from the input window and returns to it when closed; text subcommands for listing, reading, setting and removing a setting remain available alongside it.
- The client command line gets one configuration command that uses the same runtime operations as the interactive client.
- The model instruction for a secret sent in a message is part of the model's standing instructions for the conversation entry point that accepts owner free text, and it applies to any agent-facing text entry that can carry a secret to the model.
- Suggestion caps are defaults: eight for command suggestions, ten for project choices and ten for current-release task choices; typed text that matches no listed choice is still accepted as the argument.
- Existing real-terminal scenarios that expect task acceptance or deploy, or that start against an unconfigured engine, are rewritten or remove only what belonged to the removed features, keeping their other checks intact.
- The owner's approval of the proposed command set is final: rework is included and task acceptance is excluded, with no additional command invented beyond the listed set.

## Related Documents

- `docs/program/decisions.md`
- `docs/program/state.md`

## Revision History

- 1.0.0 — 2026-12-30 — Initial request recorded.
