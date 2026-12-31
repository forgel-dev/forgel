# Task Spec: Add the Forgel Code configuration command: panel, text subcommands and CLI command

## Document Information

| Field | Value |
|-------|-------|
| Feature | Add the Forgel Code configuration command: panel, text subcommands and CLI command |
| Project | — |
| Task | `20261231181951_add-the-forgel-code-configuration-comman` |
| Plan | `20261231164521_the-engine-owns-one-settings-catalog-cov` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2026-12-31T18:19:51+00:00 |
| Source | Plan `20261231164521_the-engine-owns-one-settings-catalog-cov` |
| Author | Forgel requirements writer |

## Research

—

## Overview

Forgel Code offers no way to see or change the engine's runtime settings. The owner can only configure the engine outside the client, by editing files or by changing their own process environment, and the client neither shows what the engine is actually running with, nor where a value came from, nor keeps secrets out of the dialogue. The engine now owns one settings catalog with runtime settings operations; this task makes the client a real interface to it, as a settings panel and as text operations inside the interactive session, plus the equivalent non-interactive form.

**Outcome:** Inside the interactive session the owner can open a grouped settings panel showing each setting's name, effective value, origin and description with secrets masked, and can change or reset a setting; the same session offers listing all settings, reading one, setting one value and removing a stored value as text operations. The same four operations exist outside the interactive session, in the client's usual readable and structured forms. Giving a value to a secret setting asks for it without echo, and a secret value never appears in an answer, output, error report, kept conversation or input history. Every read and write is decided by the engine's runtime settings operations; the client reads or writes no configuration file, sets nothing in its own process environment, keeps no copy of settings, and offers no setting that decides how the client reaches an engine. An environment value that overrides a stored value, the origin of each effective value, the engine's description, scope and secrecy information, the engine's refusal of an unknown name or invalid value, and a change that needs a restart are all shown plainly. The behaviour is the same for a local and for a remote engine, and works on an engine that still has no model key. Typing a slash command and entering a command in the real client keep working as before with the configuration surface present.

## Product Intent

A newcomer must be able to open Forgel Code, understand the engine's configuration state immediately and configure the engine from the client without touching files or their own process environment. Everything the owner configures is owned and validated by the engine at runtime; the client is only the interface. Secrets are entered without echo and never leak into the dialogue, and configuration behaves the same locally and remotely.

## User Experience

The owner opens configuration in Forgel Code. Either a settings panel appears, or one of the text operations runs. The panel groups settings and, for each one, shows what it is called, the value in effect, where that value came from and what the setting is for; a secret is shown only as a mask. The owner changes a value or resets a setting and closes the panel back to the message input. When the owner gives a value to a secret setting, the client asks for it and nothing is shown while it is typed; afterwards the value is visible nowhere — not in the answer, not in the panel, not in the kept conversation, not in the input history, not in an error. When an environment value overrides what is stored, the answer says so plainly; when a change only takes effect after a restart, the answer says that too. An unknown setting name, an invalid value or an incomplete use is answered with a clear explanation of what is wrong and what to do next, and nothing is sent to the model. The same operations are available outside the interactive session, readable as text or as one structured answer, and against a remote engine just as against a local one. Typing a slash command in the real client still opens the suggestion list and narrows it as before, and entering a command name still runs that engine command.

## Roadmap

—

## Goals

- The owner can see the engine's configuration state and change it entirely from Forgel Code, without touching files or a process environment.
- The same configuration behaviour is available inside the interactive session and outside it, for a local and for a remote engine alike.
- Secret values never leak into answers, errors, kept conversations or input history, and entering a secret never echoes.
- The owner always sees where an effective value comes from, when an environment value overrides it, and when a change needs a restart.
- Mistakes and refusals are explained clearly in the client's own terms, never swallowed silently and never turned into a model message.
- The real client's slash-command suggestion list and command entry keep working exactly as before with the configuration surface added.

## Non-Goals

- Showing an unconfigured state on screen and restricting an unconfigured engine to configuration, help and exit — delivered by another task of the same release.
- The coloured command suggestion list with its cap and argument choices, and the help surface — delivered by another task of the same release.
- The engine's settings catalog, validation, secret store, persistence and runtime settings operations — delivered by the engine tasks of this release.
- Configuring how the client reaches an engine: where the engine lives, a remote engine's address and access, which engine is used, where the client was installed from. These stay as they are, and no new way to choose a connection is added.
- A client-side fix for occasional false masking of ordinary words in the dialogue display; the existing display masking stays as it is.
- A full documentation rewrite; only the text covering the delivered configuration behaviour is brought into line.
- Any change to release approval or rejection gates, reconciliation decisions, file-proposal decisions, or the meaning of acceptance criteria.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-173: the client is only the interface — it never reads or writes configuration files and never sets its own process environment for the engine, and every configuration read and write goes through the engine's runtime settings operations. | Owner request, section 2.5 and Product intent; recorded in docs/program/decisions.md |
| — | D-175: the engine owns one settings catalog (name, type and validation, default, scope, description, secrecy, immediate-or-restart, environment aliases); only catalog settings can be set; precedence stays environment over stored over default; an environment override is shown to the owner; a restart-requiring setting says so; secrets live in the engine's secret store, are never returned, echoed or written to the conversation transcript or input history, and setting a secret asks for the value without echo. | Owner request, sections 2.1-2.3; recorded in docs/program/decisions.md |
| — | D-167: bootstrap and connection settings are confirmed outside configuration; no connection command is added now. | Owner request, section 2.4 and Decisions; recorded in docs/program/decisions.md |
| — | D-166: configured means a model key is present, with defaults or stored values for endpoint and model name, and all other settings are optional; a failing key/endpoint pair must produce a clear explanation. Giving that model key is what configuration makes possible. | Owner request, sections 2.6-2.7 and Decisions; recorded in docs/program/decisions.md |
| — | D-163: the approved Forgel Code command set includes configuration; task acceptance is excluded and rework stays. | Owner request, Decisions section; recorded in docs/program/decisions.md |
| — | D-170: the client's display-side masking stays as it is; occasional false masking of ordinary words is not part of this request. | Owner request, section 3.3 and Decisions; recorded in docs/program/decisions.md |
| — | D-176: an unconfigured engine shows a clear state and only configuration, help and exit work there, so configuration must work against an engine with no model key; the state display itself is another task of this release. | Owner request, section 2.6; recorded in docs/program/decisions.md |
| — | D-002, D-004, D-119, D-127: Forgel Code stays a thin terminal client in its own repository that imports nothing from the engine and reaches it only through the published engine interface. | Recorded decisions in docs/program/decisions.md and the product description |
| — | D-122, D-142: every end-to-end scenario has a deterministic, reliably verifiable outcome and state is fully reset between scenarios or scenario groups; a real user experience is never replaced by a stand-in. | Recorded decisions in docs/program/decisions.md and AGENTS.md |
| — | D-123, D-143: automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Recorded decisions in docs/program/decisions.md and FORGEL.md |
| — | D-174: this is one request covering the engine repository and the Forgel Code client repository; this task covers the client side of configuration. | Owner request, opening paragraph |
| — | D-121, D-162: changes concern Forgel Code mainly and engine changes are permitted where they are needed — but the engine side of settings is delivered by other tasks of this release. | Recorded decisions in docs/program/decisions.md |

## Functional Requirements

- **FR-1**: 0. Inside the interactive session the client offers configuration as one surface that both shows and changes settings: listing every setting the engine knows, reading one setting, giving one setting a value and removing a stored value; each of these obtains its result from the engine's runtime settings operations and shows the owner the engine's decision — the effective value and its origin when accepted, the reason the engine gave when refused — with the client adding no validation, default or interpretation of its own.
- **FR-2**: 1. The same surface opens a settings panel that groups settings and, for each one, shows its name, the value in effect, where that value comes from and what the setting is for; from the panel the owner can give a setting a new value and reset a setting, and closing the panel returns to the normal message input with the session still usable.
- **FR-3**: 2. Removing a stored value — from the panel or as a text operation — leaves the default or an overriding environment value in effect again, and the effective value and origin the engine then reports are shown to the owner.
- **FR-4**: 3. An unknown setting name, an invalid value, or an incomplete or malformed use of configuration is answered with a clear explanation of what is wrong and what to do next; such input neither silently does nothing nor is delivered to the model as a message, and the session stays usable afterwards.
- **FR-5**: 4. Configuration behaves the same against a local engine and against a remote engine the client is pointed at, and works against an engine that has no model key yet, since that is how such an engine is configured.
- **FR-6**: 5. When the owner gives a value to a setting the engine marks as secret — from the panel, from a text operation inside the session, or outside the session — the client asks for that value without echo: none of its characters is drawn and the value does not enter the ordinary message input.
- **FR-7**: 6. A secret value never appears in any answer, output, error report, kept conversation or input history of the client; wherever settings are displayed a secret is shown only as the mask the engine reports, and the client neither asks the engine for a secret value nor reconstructs one.
- **FR-8**: 7. After a secret value has been given to the engine the client keeps no copy of it, and an engine refusal while a secret is being set is reported with the engine's own reason without repeating the value.
- **FR-9**: 8. For every setting shown, the owner sees where the effective value comes from, and when an environment value overrides what is stored the owner sees plainly that the value in effect is overridden from the environment, distinct from the stored one.
- **FR-10**: 9. When the engine reports that a changed setting only takes effect after a restart, the client says so as part of the answer to that change.
- **FR-11**: 10. For every setting shown, the client presents what the engine reports about the setting itself — what it is for, whether it applies to the whole engine, to a project or is a secret setting, and whether its value is secret — so the owner can tell what the setting does and what kind of value it takes.
- **FR-12**: 11. The same four configuration operations are available outside the interactive session, obtaining their results from the same engine runtime settings operations as the session does.
- **FR-13**: 12. Outside the interactive session configuration behaves like the client's other operations there: readable text by default, one structured answer when structured output is requested, and a non-zero status with a structured failure report when the engine refuses or the input is invalid or incomplete.
- **FR-14**: 13. Outside the interactive session a secret value is never printed or echoed: when it is not supplied where the owner gives the value, the client asks for it without echo, and a secret never appears in the operation's output or its failure report.
- **FR-15**: 14. Outside the interactive session configuration reaches a remote engine target exactly as it reaches a local one, and offers no setting that decides how the client reaches an engine.
- **FR-16**: 15. Every configuration read and write is decided by the engine's runtime settings operations, reached the way the client reaches its other engine operations; the client reads or writes no configuration file for engine settings, sets nothing in its own process environment for the engine, and keeps no settings store of its own.
- **FR-17**: 16. The settings that decide which engine or daemon the client talks to — where the engine lives, a remote engine's address and access, which engine is used, and where the client was installed from — are not offered, listed or settable through configuration, and no new way to configure a connection is added; the client's existing way of being pointed at an engine is unchanged.
- **FR-18**: 17. The client holds no cached settings: every display reads the engine's current state, so a change made by another client of the same engine is shown at its new effective value on the next read.
- **FR-19**: 18. The client's user documentation describes configuration as delivered — the settings panel, the four operations inside the session, the non-interactive form, masked secrets and entry of a secret value without echo, and the engine's ownership and validation of settings — and states that settings deciding how the client reaches an engine are outside it. The text is judged by reading it.
- **FR-20**: 19. With the configuration surface present, typing a slash command in the interactive session still opens the engine's command suggestion list, narrows it as the owner types, moves the highlight and dismisses it as before, and entering a command name still runs that command and reports its result as before.

## User Stories

- As the owner, I want to open a grouped settings panel in Forgel Code and see each setting's name, value, origin and description, so that I know what the engine is running with without reading files.
- As the owner, I want to change or reset a setting from the panel and as text operations inside the session, so that configuring the engine is an ordinary action in the client.
- As the owner, I want to give a secret setting its value without it being echoed and never see it again anywhere in the client, so that my credentials cannot end up on my screen, in my kept conversation or in my input history.
- As the owner, I want to be told when an environment value overrides what I stored and when a change needs a restart, so that I am never surprised by what the engine actually does.
- As the owner, I want the same configuration available outside the interactive session, in readable or structured form, so that I can configure an engine without opening the session.
- As the owner, I want configuration to work against a remote engine and against an engine with no model key yet, so that I can bring a fresh engine up from wherever I am.
- As the owner, I want a clear explanation when I name a setting wrongly, give a bad value or leave something out, so that nothing happens silently and nothing of mine goes to the model by accident.
- As the owner, I want typing a slash command and entering a command to keep working exactly as before, so that adding configuration does not break the way I use the client.

## Acceptance Criteria

- **AC-1**: 0. The client repository's checks show the four configuration operations reaching the engine's runtime settings operations and showing the owner the engine's decision — effective value and origin when accepted, the engine's reason when refused — without the client validating values itself.
- **AC-2**: 1. The client repository's checks show the settings panel drawn with grouped settings, each showing its name, effective value, origin and description; a change and a reset made from the panel take effect through the engine; and closing the panel returns to a usable input window.
- **AC-3**: 2. The client repository's checks show an unknown setting name, an invalid value and an incomplete use each producing a clear explanation of what is wrong and what to do next, with nothing delivered to the model and the session still usable.
- **AC-4**: 3. The client repository's checks show the same configuration behaviour against a remote engine as against a local one, on an engine that has no model key, and a removal of a stored value leaving the default or an overriding environment value in effect.
- **AC-5**: 4. The client repository's checks show that giving a secret value asks for it without echo: none of its characters is drawn and none of it enters the ordinary message input.
- **AC-6**: 5. The client repository's checks show a secret value absent from every client answer, output, error report, kept conversation and input history, and shown only as a mask wherever settings are displayed.
- **AC-7**: 6. The client repository's checks show an engine refusal while a secret is being set reported with the engine's reason and without repeating the value, and the client holding no copy of it afterwards.
- **AC-8**: 7. The client repository's checks show a setting whose effective value comes from an overriding environment value displayed with that override clearly marked and distinct from the stored value.
- **AC-9**: 8. The client repository's checks show a change to a setting that needs a restart reported with that requirement as part of the answer.
- **AC-10**: 9. The client repository's checks show every displayed setting carrying the description, the scope and the secrecy indication the engine reports.
- **AC-11**: 10. The client repository's checks show the four configuration operations available outside the interactive session, readable as text by default and as one structured answer when structured output is requested.
- **AC-12**: 11. The client repository's checks show a non-zero status and one structured failure report for an engine refusal and for invalid or incomplete input outside the interactive session.
- **AC-13**: 12. The client repository's checks show a secret value asked for without echo when the owner did not supply it, and never printed in the output or the failure report.
- **AC-14**: 13. The client repository's checks show the non-interactive behaviour the same against a remote engine target as against a local one, with no setting offered for how the client reaches an engine.
- **AC-15**: 14. The client repository's checks show that performing every configuration operation creates or changes no configuration file and sets nothing in the client's own process environment.
- **AC-16**: 15. The client repository's checks show the settings that decide how the client reaches an engine neither listed nor settable through configuration, and no new way of choosing a connection added to the client.
- **AC-17**: 16. The client repository's checks show a setting changed by another client of the same engine displayed at its new effective value on the next read, with the client keeping no copy of settings.
- **AC-18**: 17. Review of the client's user documentation confirms it matches the delivered behaviour and that no text directs the owner to configure the engine through files or through the client's own process environment. Documentation is judged by reading it; no automated check reads it.
- **AC-19**: 18. Review of the change confirms that no existing check was weakened or removed to pass: checks whose expectations of the client's command surface change keep their other assertions, and the repository's checks stay green.
- **AC-20**: 19. In the real client running in a real terminal, the declared scenarios that type a slash command and that enter a command keep their outcomes with the configuration surface present: the suggestion list opens, narrows, moves its highlight and dismisses as before, an accepted suggestion and a typed command name still run the engine command and report its result, and no assertion of those scenarios is dropped.

## Work Packages

### 1. Configuration inside the interactive session
- 0. Inside the interactive session the client offers configuration as one surface that both shows and changes settings: listing every setting the engine knows, reading one setting, giving one setting a value and removing a stored value; each of these obtains its result from the engine's runtime settings operations and shows the owner the engine's decision — the effective value and its origin when accepted, the reason the engine gave when refused — with the client adding no validation, default or interpretation of its own.
- 1. The same surface opens a settings panel that groups settings and, for each one, shows its name, the value in effect, where that value comes from and what the setting is for; from the panel the owner can give a setting a new value and reset a setting, and closing the panel returns to the normal message input with the session still usable.
- 2. Removing a stored value — from the panel or as a text operation — leaves the default or an overriding environment value in effect again, and the effective value and origin the engine then reports are shown to the owner.
- 3. An unknown setting name, an invalid value, or an incomplete or malformed use of configuration is answered with a clear explanation of what is wrong and what to do next; such input neither silently does nothing nor is delivered to the model as a message, and the session stays usable afterwards.
- 4. Configuration behaves the same against a local engine and against a remote engine the client is pointed at, and works against an engine that has no model key yet, since that is how such an engine is configured.
- 0. The client repository's checks show the four configuration operations reaching the engine's runtime settings operations and showing the owner the engine's decision — effective value and origin when accepted, the engine's reason when refused — without the client validating values itself.
- 1. The client repository's checks show the settings panel drawn with grouped settings, each showing its name, effective value, origin and description; a change and a reset made from the panel take effect through the engine; and closing the panel returns to a usable input window.
- 2. The client repository's checks show an unknown setting name, an invalid value and an incomplete use each producing a clear explanation of what is wrong and what to do next, with nothing delivered to the model and the session still usable.
- 3. The client repository's checks show the same configuration behaviour against a remote engine as against a local one, on an engine that has no model key, and a removal of a stored value leaving the default or an overriding environment value in effect.

### 2. Secrets entered and displayed safely
- 5. When the owner gives a value to a setting the engine marks as secret — from the panel, from a text operation inside the session, or outside the session — the client asks for that value without echo: none of its characters is drawn and the value does not enter the ordinary message input.
- 6. A secret value never appears in any answer, output, error report, kept conversation or input history of the client; wherever settings are displayed a secret is shown only as the mask the engine reports, and the client neither asks the engine for a secret value nor reconstructs one.
- 7. After a secret value has been given to the engine the client keeps no copy of it, and an engine refusal while a secret is being set is reported with the engine's own reason without repeating the value.
- 4. The client repository's checks show that giving a secret value asks for it without echo: none of its characters is drawn and none of it enters the ordinary message input.
- 5. The client repository's checks show a secret value absent from every client answer, output, error report, kept conversation and input history, and shown only as a mask wherever settings are displayed.
- 6. The client repository's checks show an engine refusal while a secret is being set reported with the engine's reason and without repeating the value, and the client holding no copy of it afterwards.

### 3. Origin, environment override, restart and setting information
- 8. For every setting shown, the owner sees where the effective value comes from, and when an environment value overrides what is stored the owner sees plainly that the value in effect is overridden from the environment, distinct from the stored one.
- 9. When the engine reports that a changed setting only takes effect after a restart, the client says so as part of the answer to that change.
- 10. For every setting shown, the client presents what the engine reports about the setting itself — what it is for, whether it applies to the whole engine, to a project or is a secret setting, and whether its value is secret — so the owner can tell what the setting does and what kind of value it takes.
- 7. The client repository's checks show a setting whose effective value comes from an overriding environment value displayed with that override clearly marked and distinct from the stored value.
- 8. The client repository's checks show a change to a setting that needs a restart reported with that requirement as part of the answer.
- 9. The client repository's checks show every displayed setting carrying the description, the scope and the secrecy indication the engine reports.

### 4. The same configuration operations outside the interactive session
- 11. The same four configuration operations are available outside the interactive session, obtaining their results from the same engine runtime settings operations as the session does.
- 12. Outside the interactive session configuration behaves like the client's other operations there: readable text by default, one structured answer when structured output is requested, and a non-zero status with a structured failure report when the engine refuses or the input is invalid or incomplete.
- 13. Outside the interactive session a secret value is never printed or echoed: when it is not supplied where the owner gives the value, the client asks for it without echo, and a secret never appears in the operation's output or its failure report.
- 14. Outside the interactive session configuration reaches a remote engine target exactly as it reaches a local one, and offers no setting that decides how the client reaches an engine.
- 10. The client repository's checks show the four configuration operations available outside the interactive session, readable as text by default and as one structured answer when structured output is requested.
- 11. The client repository's checks show a non-zero status and one structured failure report for an engine refusal and for invalid or incomplete input outside the interactive session.
- 12. The client repository's checks show a secret value asked for without echo when the owner did not supply it, and never printed in the output or the failure report.
- 13. The client repository's checks show the non-interactive behaviour the same against a remote engine target as against a local one, with no setting offered for how the client reaches an engine.

### 5. The client as interface only
- 15. Every configuration read and write is decided by the engine's runtime settings operations, reached the way the client reaches its other engine operations; the client reads or writes no configuration file for engine settings, sets nothing in its own process environment for the engine, and keeps no settings store of its own.
- 16. The settings that decide which engine or daemon the client talks to — where the engine lives, a remote engine's address and access, which engine is used, and where the client was installed from — are not offered, listed or settable through configuration, and no new way to configure a connection is added; the client's existing way of being pointed at an engine is unchanged.
- 17. The client holds no cached settings: every display reads the engine's current state, so a change made by another client of the same engine is shown at its new effective value on the next read.
- 14. The client repository's checks show that performing every configuration operation creates or changes no configuration file and sets nothing in the client's own process environment.
- 15. The client repository's checks show the settings that decide how the client reaches an engine neither listed nor settable through configuration, and no new way of choosing a connection added to the client.
- 16. The client repository's checks show a setting changed by another client of the same engine displayed at its new effective value on the next read, with the client keeping no copy of settings.

### 6. Documentation and integrity of existing checks
- 18. The client's user documentation describes configuration as delivered — the settings panel, the four operations inside the session, the non-interactive form, masked secrets and entry of a secret value without echo, and the engine's ownership and validation of settings — and states that settings deciding how the client reaches an engine are outside it. The text is judged by reading it.
- 17. Review of the client's user documentation confirms it matches the delivered behaviour and that no text directs the owner to configure the engine through files or through the client's own process environment. Documentation is judged by reading it; no automated check reads it.
- 18. Review of the change confirms that no existing check was weakened or removed to pass: checks whose expectations of the client's command surface change keep their other assertions, and the repository's checks stay green.

### 7. The existing slash-command suggestion list and command entry in the real terminal
- 19. With the configuration surface present, typing a slash command in the interactive session still opens the engine's command suggestion list, narrows it as the owner types, moves the highlight and dismisses it as before, and entering a command name still runs that command and reports its result as before.
- 19. In the real client running in a real terminal, the declared scenarios that type a slash command and that enter a command keep their outcomes with the configuration surface present: the suggestion list opens, narrows, moves its highlight and dismisses as before, an accepted suggestion and a typed command name still run the engine command and report its result, and no assertion of those scenarios is dropped.

## End-to-end Scope

—

## Scope Boundaries

- Configuration inside the interactive session: a grouped settings panel with each setting's name, effective value, origin, description and masked secrets, with change and reset, and the text operations to list every setting, read one setting, set one value and remove a stored value.
- The same four configuration operations outside the interactive session, following the client's existing non-interactive conventions.
- Giving a value to a secret setting without echo, and keeping a secret value out of every answer, output, error report, kept conversation and input history, showing it only as a mask wherever settings are displayed.
- Showing where each effective value comes from, that an environment value overrides a stored one, that a change needs a restart, and the engine's description, scope and secrecy information for each setting.
- Clear explanations for an unknown setting name, an invalid value, an incomplete or malformed use, and an engine refusal.
- The same behaviour for a local and for a remote engine, and against an engine that has no model key yet.
- The client as interface only: no configuration file of its own for engine settings, nothing set in its own process environment, no cached settings, and no setting offered for how the client reaches an engine.
- The client's existing real-terminal command suggestion and command entry behaviour kept working with the configuration surface present.
- The client's user documentation covering configuration as delivered.
- Showing an unconfigured state on screen and restricting an unconfigured engine to configuration, help and exit — delivered by another task of the same release.
- The coloured command suggestion list with its cap and argument choices, and the help surface — delivered by another task of the same release.
- The engine's settings catalog, validation, secret store, persistence and runtime settings operations — delivered by the engine tasks of this release.
- Configuring how the client reaches an engine: where the engine lives, a remote engine's address and access, which engine is used, where the client was installed from. These stay as they are, and no new way to choose a connection is added.
- A client-side fix for occasional false masking of ordinary words in the dialogue display; the existing display masking stays as it is.
- A full documentation rewrite; only the text covering the delivered configuration behaviour is brought into line.
- Any change to release approval or rejection gates, reconciliation decisions, file-proposal decisions, or the meaning of acceptance criteria.

## Risks

- The engine-side settings operations and the shape of their answers arrive from other tasks of this release; if what they deliver differs from what the client expects, the panel and answers would show incomplete entries until the client is aligned to the delivered behaviour.
- The full real-terminal proof of the configuration lifecycle belongs to a separate task of this release; a defect visible only on a real terminal — such as a hidden echo path or a panel not redrawn cleanly — could escape this task's own checks if that task does not cover it.
- Entry of a secret without echo is only as strong as the client's handling of the terminal: any path that echoes would leak a secret, so every path that obtains a secret value must suppress echo.
- The current session offers only commands forwarded to the engine, while configuration is handled by the client itself; the separate help and suggestion task must include it without duplicating the configuration definition or breaking the existing suggestion behaviour.
- Adding a client-handled configuration surface to an interface built around forwarded engine commands changes what the real terminal shows while a slash command is typed and how a command name is entered; the existing real-terminal suggestion and command-entry scenarios are declared by this task precisely so a regression in those two behaviours is caught here rather than later.
- Bringing those existing real-terminal scenarios into line carries the temptation to drop assertions from them; they must keep every other assertion and stay green.
- Display masking of ordinary dialogue stays as it is, so a secret typed outside configuration can still appear in the dialogue; this is accepted by the recorded decision and is not a defect of this change.

## Open Questions

- None.

## Assumptions

- The engine's runtime settings operations and the client's established way of reaching engine operations arrive from the earlier tasks of this release; the client uses them as documented and adds no transport of its own.
- The settings operations belong to the engine as a whole and not to the active project, so configuration behaves the same whether or not a project is selected.
- Resetting a setting means removing its stored value, in the panel exactly as in the text operation, so a default or an overriding environment value applies again.
- The panel groups settings by the scope the engine reports for them, opens from the message input of the interactive session and closes back to it.
- A secret value is never given as visible typed text anywhere: the client asks for it separately without echo, because anything typed into the ordinary input would enter the input window and the kept conversation.
- The non-interactive form follows the client's established conventions for readable output, structured output and failure reporting.
- Text shown to the owner follows the client's existing language localisation.
- The full real-terminal proof of the configuration lifecycle — unconfigured state, secret entry without echo, the transition to a configured engine, a visible environment override, a reset to a default — belongs to the release's real-terminal proof task, which runs the real client against a real engine. This task therefore declares in its own end-to-end scope only the two existing real-terminal scenarios whose outcome the configuration surface can change: typing a slash command with its suggestion list, and entering a command. The configuration surface's own real-terminal proof is not repeated here.
- The client's existing way of being pointed at an engine or a remote daemon is unchanged and is not part of configuration.
- The real-terminal client scenarios whose subject is display, resize, selection, typing latency, scrolling or session exit neither type a slash command nor enter a command name, so the added configuration surface cannot change their outcome and they are not named in this task's end-to-end scope.

## Related Documents

- docs/engine-contract.md
- README.md
- docs/program/decisions.md
- docs/program/state.md

## Revision History

- 1.0.0 — 2026-12-30 — Initial specification for the Forgel Code configuration surface: panel and text operations inside the session, non-interactive form, secret handling, origin/override/restart visibility, interface-only boundary, documentation.
- 1.1.0 — 2026-12-30 — Declared the end-to-end scope the command-surface change requires: the affected existing real-terminal scenarios of the engine repository's client-terminal command (slash and command), narrowed to exactly those.
- 1.2.0 — 2026-12-30 — Added an explicit requirement and acceptance criterion for the real-terminal suggestion list and command entry, removed implementation wording about how configuration is handled internally, and grouped every requirement and acceptance criterion into cohesive work packages, each covering at most four acceptance criteria.
- 1.3.0 — 2026-12-30 — Gave every work package an explicit title and removed implementation wording from constraints and acceptance that named internal handling of configuration.
