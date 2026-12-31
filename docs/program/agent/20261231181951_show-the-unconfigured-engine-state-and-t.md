# Agent Run: Show the unconfigured engine state and the broken key/endpoint explanation in Forgel Code

- Task: `20261231181951_show-the-unconfigured-engine-state-and-t`
- Status: `done`
- Repository: `code`
- Steps: 155
- Finished: 2026-12-31T21:49:19+00:00

## Requirements

- see the task specification below

## Acceptance Criteria

- see the task specification below

## Constraints

- see the task specification below

## Assumptions

- The engine's configuration state is read from its `settings-state` report (`configured`), with a fallback to its `settings-list` report of the canonical `model.api_key` entry for an engine that answers no separate report.
- Only the model key's canonical name (`model.api_key`) was changed; the remaining stand-in catalog keys in tests/settings_engine.py (endpoint, model name, log level, project label) are fixture data the client never addresses by name and were left untouched.

## Test Removals

- none

## Context

- Window limit: 1000000 tokens (usable 800000)
- Sessions: 1
- Handoffs: 0
- Model calls: 155
- Estimated input tokens (all calls): 23278202
- Provider input/output tokens: 28157860 / 138396
- Provider cache hit/miss tokens: 27762944 / 394916
- Estimated prompt at the end: 135435 tokens
- State: not needed

## Specification (`docs/program/specs/20261231181951_show-the-unconfigured-engine-state-and-t.md`)

# Task Spec: Show the unconfigured engine state and the broken key/endpoint explanation in Forgel Code

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show the unconfigured engine state and the broken key/endpoint explanation in Forgel Code |
| Project | — |
| Task | `20261231181951_show-the-unconfigured-engine-state-and-t` |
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

When Forgel Code runs against an engine that has no model key, the owner gets no clear picture of the state: nothing says the engine is not configured, free text appears to go somewhere and comes back as an opaque failure, and commands that need a model are tried as if the engine were ready. When the model key and endpoint pair does not work, the failure surfaces as a generic model failure rather than an explanation naming the broken pair, so the owner cannot tell what to fix. This task makes the client present the engine's configuration state clearly, restrict what works while the engine is unconfigured, explain free text instead of sending it, and show the engine's own key and endpoint explanation when a call fails for that reason.

**Outcome:** Opening Forgel Code against an engine that reports no model key shows a clear state naming the missing data (a model key) and the commands to use, and only the configuration, help and exit commands work; every other command and every free text message is answered with a clear explanation and nothing reaches the model, while the session stays open and usable. Setting a valid model key ends that state in the same session and normal operation resumes. A model call that fails because the key and endpoint pair does not work shows the engine's explanation naming the broken pair instead of a generic failure, and after the pair is corrected the next message reaches the model. The same behaviour holds for a local and a remote engine, existing session behaviour with a configured engine is unchanged, the client's own user documentation describes the delivered behaviour, and the change is proven by the client repository's own checks.

## Product Intent

A newcomer must be able to open Forgel Code, understand the engine's configuration state immediately, configure it from the client, and use the commands without hitting broken or obsolete functionality. Everything the owner configures is owned and validated by the engine at runtime; the client is only the interface. Configured means a model key is present, with defaults or stored values for the model endpoint and model name; repository-hosting credentials and all other settings are optional. A key and endpoint pair that does not work must produce a clear explanation naming the broken pair from a real failing model call, not a generic failure. An unconfigured engine shows a clear state, only the configuration, help and exit commands work, other free text gets an explanation that it was not sent to the model, and the client stays usable.

## User Experience

The owner opens Forgel Code in a terminal. If the engine has no model key, the screen states clearly that the engine is not configured, that a model key is the one thing that must be set (endpoint and model name have defaults or stored values, everything else is optional) and which commands to use — configuration, help and exit. Only those three commands work: configuration opens the settings surface, help lists the commands with their syntax and description, exit ends the session. Writing a sentence gets a clear reply that it was not sent to the model because the engine is not configured, and the session stays open and usable; nothing typed this way is delivered later. Setting a valid model key through configuration ends the unconfigured state in the same session, without a restart: the notice disappears, the whole command surface works again and messages reach the model and are answered. If a model call fails because the key and endpoint pair does not work, the owner sees the engine's explanation that the key and endpoint pair does not work and that one of the two is specified incorrectly, naming the broken pair — not a generic model failure — and the session stays usable so the pair can be corrected and the message sent again.

## Roadmap

—

## Goals

- A newcomer sees at once whether the engine is configured and what to set, without reading source, files or documentation.
- An unconfigured engine leaves the session usable: only configuration, help and exit work, every other input is answered with a clear explanation and nothing reaches the model.
- Setting a valid model key turns the session into normal operation without a restart, and removing it turns the unconfigured state back on.
- A key and endpoint pair that does not work is explained by name instead of surfacing as a generic model failure, and the session stays usable so the pair can be corrected.
- Existing session behaviour with a configured engine is preserved unchanged, and the client's own documentation states the delivered behaviour.

## Non-Goals

- The engine's settings catalog, validation, secret store, settings operations and the engine's own diagnosis of a failing key and endpoint pair — delivered elsewhere in this release.
- Building the configuration command, the help command and the exit command themselves, and the command suggestion surface — delivered elsewhere in this release; this task builds the unconfigured state on top of them.
- Naming, running or aligning the engine repository's declared real-terminal scenario set, including the scenarios that run the client against an engine reporting no model key; that scenario work belongs to the dedicated real-terminal task of this release and is not part of this change.
- A connection or configuration command for bootstrap and connection settings; those stay with the command line and installer.
- No change to the client's display-side masking of secret-like text and no fix for its occasional false masking of ordinary words.
- No change to release approval gates, reconciliation decisions, file-proposal decisions or the meaning of acceptance criteria.
- No full documentation rewrite; only the client's user documentation of the behaviour this task delivers.
- No separate unconfigured-state rendering on the client's non-interactive invocations; they keep relaying the engine's own answer and failure.
- No web interface, no new provider and no new messaging channel.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-166: Configured means a model key is present; defaults or stored values for the model endpoint and model name are sufficient, all other settings are optional; a key and endpoint pair that does not work produces a clear explanation naming the broken pair. | Owner request, Decisions section and sections 2.6 and 2.7 |
| — | D-173: The client is only the interface: it never reads or writes configuration files and never sets its own process environment for the engine, and every configuration read and write goes through the engine's runtime settings operations through the client library. | Owner request, section 2.5 and Product intent |
| — | D-175: The engine owns one settings catalog with validation, precedence, source visibility, restart flags and secret handling; secrets are never returned, echoed or written to the transcript or input history. | Owner request, sections 2.1-2.3 |
| — | D-176: An unconfigured engine (no model key) shows a clear state — not configured, the minimal data to set and which commands to use; only the configuration, help and exit commands work, any other free text receives a clear explanation that it was not sent to the model, and the client does not crash and stays usable afterwards. | Owner request, section 2.6 |
| — | D-162: Changes concern Forgel Code mainly, and engine changes are permitted where they are needed. | Owner message, opening paragraph of the request |
| — | D-174: This is one request covering the current Forgel engine project and the Forgel Code client project. | Owner request, opening paragraph |
| — | D-002: The client is a thin UI over the engine; it does not call the model, read project files or run checks itself. | User, 2026-11-16 18:31 |
| — | D-163: The approved Forgel Code command set includes configuration, help and exit, and excludes task acceptance. | Owner request, Decisions section |
| — | D-122 and D-142: End-to-end scenarios have deterministic verifiable outcomes and state is fully reset between scenarios or groups. | Earlier owner message introducing the binding end-to-end rules |
| — | D-123 and D-143: Automated checks that read documentation files are forbidden; documentation correctness is established by review of the text. | Earlier owner messages on the rule prohibiting documentation checks |
| — | D-170: The client's display-side masking stays as it is; occasional false masking of ordinary words is not part of this request. | Owner request, Decisions section and section 3.3 |
| — | D-167: Bootstrap and connection settings are confirmed outside configuration; no connection command is added now. | Owner request, section 2.4 |

## Functional Requirements

- **FR-1**: When the interactive session opens against an engine that reports it is not configured (no model key), the client shows a clear state on the screen stating that the engine is not configured.
- **FR-2**: The unconfigured state names the minimal data that must be set — a model key — and states that the model endpoint and model name have defaults or stored values and that every other setting is optional, so a model key alone makes the engine configured.
- **FR-3**: The unconfigured state names the commands to use: the configuration command, the help command and the exit command.
- **FR-4**: The client decides whether the engine is configured only from what the running engine reports for itself; it never derives that state from configuration files or from its own process environment.
- **FR-5**: An engine that cannot be reached, refuses the target or answers with a failure is reported with the existing failure explanation and is never presented as an unconfigured engine.
- **FR-6**: On an unconfigured engine only the configuration command, the help command and the exit command are carried out: configuration opens its settings surface, help lists the commands with their syntax and description, and exit ends the session.
- **FR-7**: Any other command entered on an unconfigured engine is not carried out and no request for it reaches the engine; the client explains that the command is unavailable until the engine is configured and names the configuration command.
- **FR-8**: The existing session-ending words still end the session on an unconfigured engine, as does the end of input, and leaving asks the engine nothing.
- **FR-9**: The client never crashes on an unconfigured engine: after the unconfigured state is shown and after any explanation, typing, cursor movement, suggestion navigation and Enter keep working and the session stays open until the owner ends it.
- **FR-10**: Free text that is not a session-ending word and does not open a command, typed on an unconfigured engine, is not sent to the model; the client answers with a clear explanation that the text was not sent to the model because the engine is not configured.
- **FR-11**: That explanation names what to do next: set a model key with the configuration command.
- **FR-12**: The explanation is given for every such message while the engine is unconfigured, and a message answered this way is discarded — it is never delivered to the model later, even after the engine becomes configured.
- **FR-13**: After the explanation the session remains usable and nothing else changes: the dialog stays readable, the input window keeps working and the next input is handled normally.
- **FR-14**: As soon as a valid model key is set through the client's configuration command, the unconfigured state ends in the same session with no restart: the unconfigured notice stops being shown, free text then reaches the model and its answer is shown.
- **FR-15**: When the engine becomes configured, the whole command surface works again, not only the three commands allowed on an unconfigured engine.
- **FR-16**: A model key set while the session is open by other means — another client, another terminal, the engine's own tools — is noticed without restarting the session, at the latest when the next input is handled.
- **FR-17**: When the engine reports that it is not configured again during a running session, for example because its model key was removed, the client shows the unconfigured state again and resumes the restricted behaviour.
- **FR-18**: When a model call issued from the session fails because the key and endpoint pair does not work — the key is present and the endpoint is missing where it is required, or either of the two values is incorrect — the owner sees a clear explanation that the key and endpoint pair does not work and that one of the two is specified incorrectly, naming the broken pair.
- **FR-19**: The client shows the engine's explanation for that failure as the engine gave it and does not replace, shorten or swallow it with a generic model failure or an unexplained error.
- **FR-20**: A failing key and endpoint pair is presented as that failure and never as the unconfigured state: the engine reports a model key present, so the normal command surface and the normal message flow stay in place.
- **FR-21**: The explanation is attached to the request that failed and the session stays usable: the owner can correct the key or the endpoint with the configuration command and send the message again, and the next call reaches the model and its answer is shown.
- **FR-22**: The same key and endpoint explanation reaches the owner on the client's non-interactive surface for the same failing request, naming the same broken pair.
- **FR-23**: The client's own wording for the unconfigured state and for its explanations follows the session's language like the rest of the client's own wording, while the engine's key and endpoint explanation is shown in the engine's own words.
- **FR-24**: The behaviour is the same for a local engine and for a remote engine: the unconfigured state, the restricted command surface, the free-text explanation and the key and endpoint explanation appear alike.
- **FR-25**: With a configured engine nothing else in the session changes: the screen regions, work state, live progress, questions and answers, diffs, markup, resize handling, typing response, sending on Enter, command suggestions and session-ending words keep working as before.
- **FR-26**: The unconfigured state and its explanations name the setting to set and never display a secret value.
- **FR-27**: The client's user documentation describes the delivered behaviour: the unconfigured state and what it names, the three commands that work on an unconfigured engine, the explanation given to free text, the return to normal operation after a model key is set, and the key and endpoint explanation for a failing pair.

## User Stories

- As a newcomer, I want Forgel Code to tell me at once that the engine is not configured, what single value I must set and which commands to use, so that I can get started without reading source or documentation.
- As the owner, I want only configuration, help and exit to work while the engine is unconfigured, so that I am not led into commands that cannot succeed.
- As the owner, I want a sentence I type on an unconfigured engine to be answered with a clear explanation that it was not sent to the model, so that I understand nothing was lost or sent and I can carry on.
- As the owner, I want the session to become normal as soon as I set a valid model key, without restarting it, so that I can immediately continue working.
- As the owner, I want the engine's explanation naming the broken key and endpoint pair when a model call fails for that reason, so that I know which of the two to fix instead of seeing a vague model failure.
- As the owner, I want the explanation to keep the session usable so I can correct the pair and send my message again.
- As a user of a remote engine, I want the same unconfigured state and the same explanations as on a local engine, so that the client behaves consistently.

## Acceptance Criteria

- **AC-1**: Opening the interactive session against an engine that reports it is not configured shows a clear statement that the engine is not configured, the minimal data to set (a model key, with endpoint and model name defaulting and every other setting optional) and the commands to use (configuration, help and exit).
- **AC-2**: An unreachable, refused or failing engine is reported with the existing failure explanation and never as an unconfigured engine; the configuration state comes only from what the engine reports and never from configuration files or the client's own process environment.
- **AC-3**: On an unconfigured engine only the configuration, help and exit commands are carried out — configuration opens its settings surface, help lists the commands with their syntax and description, exit ends the session; any other command is not carried out, nothing is sent to the engine for it, and the client explains that it is unavailable until the engine is configured and names the configuration command.
- **AC-4**: Session-ending words and the end of input still end the session on an unconfigured engine, and after the unconfigured state and after any explanation the session does not crash and typing, cursor movement, suggestion navigation and Enter keep working.
- **AC-5**: Free text other than session-ending words and commands typed on an unconfigured engine receives a clear explanation that it was not sent to the model because the engine is not configured, and no model request is issued for it.
- **AC-6**: The explanation names what to do next (set a model key with the configuration command), is given for every such message while the engine is unconfigured, and a message answered this way is discarded and never delivered later, even after the engine becomes configured.
- **AC-7**: After the explanation the session stays usable and the rest of the screen keeps working; the next input is handled normally.
- **AC-8**: Setting a valid model key through the client's configuration command ends the unconfigured state in the same session without a restart; free text then reaches the model and its answer is shown, and the whole command surface works again.
- **AC-9**: A model key set while the session is open by other means is noticed without restarting the session, at the latest when the next input is handled; and when the engine reports that it is not configured again during a running session, the unconfigured state and the restricted behaviour return.
- **AC-10**: When a model call from the session fails because the key and endpoint pair does not work, the owner sees the engine's explanation that the key and endpoint pair does not work and that one of the two is specified incorrectly, naming the broken pair, and no generic model failure replaces it.
- **AC-11**: A failing key and endpoint pair is presented as that failure and not as the unconfigured state; the normal command surface and message flow stay in place; the session stays usable and after the key or the endpoint is corrected through configuration the next message reaches the model and its answer is shown; the same explanation reaches the owner on the client's non-interactive surface for the same failing request.
- **AC-12**: The client's own wording for the unconfigured state and its explanations follows the session's language, the engine's key and endpoint explanation is shown in the engine's own words, and neither the unconfigured state nor any explanation displays a secret value; the same holds for a local and for a remote engine, and with a configured engine all existing session behaviour keeps working with no existing check removed or weakened.
- **AC-13**: Review of the client's user documentation confirms it describes the delivered behaviour, judged by reading the text alone.

## Work Packages

### 1. The unconfigured state shown when the session opens
- When the interactive session opens against an engine that reports it is not configured (no model key), the client shows a clear state on the screen stating that the engine is not configured.
- The unconfigured state names the minimal data that must be set — a model key — and states that the model endpoint and model name have defaults or stored values and that every other setting is optional, so a model key alone makes the engine configured.
- The unconfigured state names the commands to use: the configuration command, the help command and the exit command.
- The client decides whether the engine is configured only from what the running engine reports for itself; it never derives that state from configuration files or from its own process environment.
- An engine that cannot be reached, refuses the target or answers with a failure is reported with the existing failure explanation and is never presented as an unconfigured engine.
- Opening the interactive session against an engine that reports it is not configured shows a clear statement that the engine is not configured, the minimal data to set (a model key, with endpoint and model name defaulting and every other setting optional) and the commands to use (configuration, help and exit).
- An unreachable, refused or failing engine is reported with the existing failure explanation and never as an unconfigured engine; the configuration state comes only from what the engine reports and never from configuration files or the client's own process environment.

### 2. What works and what is explained on an unconfigured engine
- On an unconfigured engine only the configuration command, the help command and the exit command are carried out: configuration opens its settings surface, help lists the commands with their syntax and description, and exit ends the session.
- Any other command entered on an unconfigured engine is not carried out and no request for it reaches the engine; the client explains that the command is unavailable until the engine is configured and names the configuration command.
- The existing session-ending words still end the session on an unconfigured engine, as does the end of input, and leaving asks the engine nothing.
- The client never crashes on an unconfigured engine: after the unconfigured state is shown and after any explanation, typing, cursor movement, suggestion navigation and Enter keep working and the session stays open until the owner ends it.
- On an unconfigured engine only the configuration, help and exit commands are carried out — configuration opens its settings surface, help lists the commands with their syntax and description, exit ends the session; any other command is not carried out, nothing is sent to the engine for it, and the client explains that it is unavailable until the engine is configured and names the configuration command.
- Session-ending words and the end of input still end the session on an unconfigured engine, and after the unconfigured state and after any explanation the session does not crash and typing, cursor movement, suggestion navigation and Enter keep working.

### 3. Free text on an unconfigured engine is explained and not sent
- Free text that is not a session-ending word and does not open a command, typed on an unconfigured engine, is not sent to the model; the client answers with a clear explanation that the text was not sent to the model because the engine is not configured.
- That explanation names what to do next: set a model key with the configuration command.
- The explanation is given for every such message while the engine is unconfigured, and a message answered this way is discarded — it is never delivered to the model later, even after the engine becomes configured.
- After the explanation the session remains usable and nothing else changes: the dialog stays readable, the input window keeps working and the next input is handled normally.
- Free text other than session-ending words and commands typed on an unconfigured engine receives a clear explanation that it was not sent to the model because the engine is not configured, and no model request is issued for it.
- The explanation names what to do next (set a model key with the configuration command), is given for every such message while the engine is unconfigured, and a message answered this way is discarded and never delivered later, even after the engine becomes configured.
- After the explanation the session stays usable and the rest of the screen keeps working; the next input is handled normally.

### 4. Returning to normal operation and back to the unconfigured state
- As soon as a valid model key is set through the client's configuration command, the unconfigured state ends in the same session with no restart: the unconfigured notice stops being shown, free text then reaches the model and its answer is shown.
- When the engine becomes configured, the whole command surface works again, not only the three commands allowed on an unconfigured engine.
- A model key set while the session is open by other means — another client, another terminal, the engine's own tools — is noticed without restarting the session, at the latest when the next input is handled.
- When the engine reports that it is not configured again during a running session, for example because its model key was removed, the client shows the unconfigured state again and resumes the restricted behaviour.
- Setting a valid model key through the client's configuration command ends the unconfigured state in the same session without a restart; free text then reaches the model and its answer is shown, and the whole command surface works again.
- A model key set while the session is open by other means is noticed without restarting the session, at the latest when the next input is handled; and when the engine reports that it is not configured again during a running session, the unconfigured state and the restricted behaviour return.

### 5. The explanation for a key and endpoint pair that does not work
- When a model call issued from the session fails because the key and endpoint pair does not work — the key is present and the endpoint is missing where it is required, or either of the two values is incorrect — the owner sees a clear explanation that the key and endpoint pair does not work and that one of the two is specified incorrectly, naming the broken pair.
- The client shows the engine's explanation for that failure as the engine gave it and does not replace, shorten or swallow it with a generic model failure or an unexplained error.
- A failing key and endpoint pair is presented as that failure and never as the unconfigured state: the engine reports a model key present, so the normal command surface and the normal message flow stay in place.
- The explanation is attached to the request that failed and the session stays usable: the owner can correct the key or the endpoint with the configuration command and send the message again, and the next call reaches the model and its answer is shown.
- The same key and endpoint explanation reaches the owner on the client's non-interactive surface for the same failing request, naming the same broken pair.
- When a model call from the session fails because the key and endpoint pair does not work, the owner sees the engine's explanation that the key and endpoint pair does not work and that one of the two is specified incorrectly, naming the broken pair, and no generic model failure replaces it.
- A failing key and endpoint pair is presented as that failure and not as the unconfigured state; the normal command surface and message flow stay in place; the session stays usable and after the key or the endpoint is corrected through configuration the next message reaches the model and its answer is shown; the same explanation reaches the owner on the client's non-interactive surface for the same failing request.

### 6. Consistency across engines and languages, preserved behaviour and secret-free wording
- The client's own wording for the unconfigured state and for its explanations follows the session's language like the rest of the client's own wording, while the engine's key and endpoint explanation is shown in the engine's own words.
- The behaviour is the same for a local engine and for a remote engine: the unconfigured state, the restricted command surface, the free-text explanation and the key and endpoint explanation appear alike.
- With a configured engine nothing else in the session changes: the screen regions, work state, live progress, questions and answers, diffs, markup, resize handling, typing response, sending on Enter, command suggestions and session-ending words keep working as before.
- The unconfigured state and its explanations name the setting to set and never display a secret value.
- The client's own wording for the unconfigured state and its explanations follows the session's language, the engine's key and endpoint explanation is shown in the engine's own words, and neither the unconfigured state nor any explanation displays a secret value; the same holds for a local and for a remote engine, and with a configured engine all existing session behaviour keeps working with no existing check removed or weakened.

### 7. User documentation of the delivered behaviour
- The client's user documentation describes the delivered behaviour: the unconfigured state and what it names, the three commands that work on an unconfigured engine, the explanation given to free text, the return to normal operation after a model key is set, and the key and endpoint explanation for a failing pair.
- Review of the client's user documentation confirms it describes the delivered behaviour, judged by reading the text alone.

## End-to-end Scope

—

## Scope Boundaries

- Showing the engine's configuration state in the interactive Forgel Code session when the engine reports no model key.
- The content of the unconfigured state: that the engine is not configured, the minimal data to set (a model key, with endpoint and model name defaulting and other settings optional) and the commands to use.
- Restricting what works on an unconfigured engine to the configuration, help and exit commands, with an explanation for any other command and nothing sent to the engine for it.
- Explaining free text typed on an unconfigured engine instead of sending it to the model, and keeping the session usable afterwards.
- Returning to normal operation in the same session once a valid model key is present, and returning to the unconfigured state if the engine reports no key again.
- Showing the engine's explanation naming the broken key and endpoint pair when a model call fails for that reason, instead of a generic model failure.
- The same behaviour for a local and a remote engine, in the interactive session and on the client's non-interactive surface.
- Bringing the client's own user documentation in line with the delivered behaviour, judged by review.
- The engine's settings catalog, validation, secret store, settings operations and the engine's own diagnosis of a failing key and endpoint pair — delivered elsewhere in this release.
- Building the configuration command, the help command and the exit command themselves, and the command suggestion surface — delivered elsewhere in this release; this task builds the unconfigured state on top of them.
- Naming, running or aligning the engine repository's declared real-terminal scenario set, including the scenarios that run the client against an engine reporting no model key; that scenario work belongs to the dedicated real-terminal task of this release and is not part of this change.
- A connection or configuration command for bootstrap and connection settings; those stay with the command line and installer.
- No change to the client's display-side masking of secret-like text and no fix for its occasional false masking of ordinary words.
- No change to release approval gates, reconciliation decisions, file-proposal decisions or the meaning of acceptance criteria.
- No full documentation rewrite; only the client's user documentation of the behaviour this task delivers.
- No separate unconfigured-state rendering on the client's non-interactive invocations; they keep relaying the engine's own answer and failure.
- No web interface, no new provider and no new messaging channel.

## Risks

- The engine repository's declared real-terminal scenarios that run the client against an engine holding no model key will land in the unconfigured state once an absent model key means unconfigured, and this task neither runs nor aligns them. If the release's real-terminal task does not align their expectations, the declared terminal set fails. This gap is recorded honestly here rather than closed by this task.
- The owner requires the key and endpoint explanation to be proven against a real failing model call, not only checked in isolation; that proof lives in the release's real-terminal work and depends on a model endpoint being reachable in its environment. If it is not delivered there, the behaviour is not proven end to end.
- This task depends on the engine reporting its configuration state and the key and endpoint explanation to the client; if the earlier engine-side tasks deliver a different report, the client cannot drive the state this specification requires.
- The client could wrongly treat an unreachable, refused or older engine as unconfigured and hide the real failure behind the unconfigured state, misleading the owner about what to fix.
- The restriction could be applied too broadly and block the session-ending words or the configuration, help and exit commands, leaving the owner unable to configure the engine or leave the session.
- A secret value could surface in the unconfigured state, in an explanation or on the non-interactive surface if a setting is displayed with its value; masking has to hold on every one of these paths.
- The client's user documentation may drift from the delivered behaviour; because documentation is judged by reading it, the drift is caught only by that review.

## Open Questions

- None.

## Assumptions

- The configuration, help and exit commands, and the engine's settings operations reaching the client, are delivered by the earlier tasks of this release; this task builds the unconfigured state and the key and endpoint explanation on top of them.
- The engine reports its configuration state and its key and endpoint explanation at runtime; the client only reads that report and displays it, gating its own input on it.
- The client reads the configuration state when the session opens, after any configuration change, and refreshes it no later than when the next input is handled, so a key set elsewhere is noticed without a restart.
- Session-ending words keep their existing meaning on an unconfigured engine because they are not free text; only free text and commands that need a configured engine are refused.
- The command suggestion list keeps showing the full command set; picking a command other than the three allowed on an unconfigured engine yields the explanation instead of being carried out.
- A free text message answered with the explanation is discarded and never queued for later delivery.
- The startup identity block and the screen regions stay as they are; the unconfigured state is shown in the session's dialog area alongside them.
- The client's own wording follows the session's language like the rest of the client's own wording; the engine's key and endpoint explanation is displayed as the engine wrote it.
- Non-interactive invocations keep relaying the engine's own answer and failure, including the key and endpoint explanation, and gain no separate unconfigured rendering.
- The engine repository's declared real-terminal scenario set, which supplies model answers from outside the product and holds no model key in its engine, is owned by the later real-terminal task of this release: that task names the scenarios whose session carries dialogue with an engine reporting no model key and brings their expectations into line. This task neither runs nor changes that set, and the client behaviour delivered here is what those scenarios will meet.

## Related Documents

- README.md
- docs/engine-contract.md
- AGENTS.md
- FORGEL.md
- CHANGELOG.md

## Revision History

- 1.0.0 — initial specification for the client task 'Show the unconfigured engine state and the broken key/endpoint explanation in Forgel Code'.
- 1.1.0 — work packages given titles and integer indices; implementation details removed from requirements, acceptance, constraints, goals, user stories, risks and assumptions; documentation criterion stated as review of the text alone.
- 1.2.0 — coverage fix: the affected existing scenarios of the declared client-terminal end-to-end run were named in this task's end-to-end list and stated as brought into line with the unconfigured behaviour.
- 1.3.0 — requirements and acceptance criteria grouped into cohesive work packages of at most four acceptance criteria each, every index appearing exactly once; remaining implementation wording removed from the behavioural sections.
- 1.4.0 — defect fix: removed the requirement and acceptance criterion that asked this client-repository change to bring the engine repository's declared real-terminal client scenarios into line, and emptied the end-to-end declaration so the task is proven by the client repository's own checks only; that scenario work is left to the later real-terminal task of this release, and all behavioural requirements are unchanged.


## Summary

Fixed the configuration-state source and the model key name in the unconfigured-engine feature. The client now asks the engine for its own configuration report (`settings-state` and its `configured` flag) first, and falls back to the engine's settings listing read through the engine's canonical model key `model.api_key` when the engine answers no separate report; a failure of both still reports the existing failure and never reads as unconfigured. The user-facing unconfigured notice, free-text and unavailable-command guidance in all four languages now name `model.api_key` (previously `models.api_key`, which the engine rejects as an unknown setting), and README.md was corrected to the canonical name. The client's engine contract doc documents the `settings-state` operation the client relies on. The settings stand-in (tests/settings_engine.py) declares the canonical `model.api_key`, serves `settings-state` with `configured`/`missing`/`requirements`, and its fixtures in tests/test_config.py, tests/test_unconfigured.py and tests/test_session_commands.py were updated to the canonical name. tests/test_unconfigured.py gained tests that the engine's configuration report decides the state and that the canonical listing answers when no separate report exists; tests/test_slash.py ignores the new session read in its forwarded-command helper. Existing behaviour for configured engines, broken key/endpoint explanation delivery (interactive and non-interactive, local and remote) and the discard of unconfigured free text is unchanged. Verified by running tests.test_unconfigured, tests.test_config, tests.test_slash and tests.test_session_commands (all passing) and a broader set of session/documentation-related modules (all passing).

## Files Changed

This task's own work only; work another task recorded is not part of it.

- `README.md`
- `docs/engine-contract.md`
- `forgel_code/config.py`
- `forgel_code/interactive.py`
- `forgel_code/transcript.py`
- `tests/settings_engine.py`
- `tests/test_config.py`
- `tests/test_session_commands.py`
- `tests/test_slash.py`
- `tests/test_unconfigured.py`

## Commands

- `["wc", "-l", "forgel_code/session.py", "forgel_code/interactive.py", "forgel_code/commands.py", "forgel_code/slash.py", "forgel_code/render.py", "forgel_code/engine.py", "forgel_code/remote.py", "forgel_code/session.py", "forgel_code/markup.py", "tests/settings_engine.py", "docs/engine-contract.md", "README.md"]` → exit 0
- `["python3", "-c", "import sys; sys.path.insert(0,'.'); from forgel_code import interactive; samples=[\"the model key and endpoint pair does not work: one of the two is specified incorrectly (models.api_key and models.base_url)\",\"the model key and endpoint pair does not work; one of the two is specified incorrectly: the key or the endpoint is wrong\",\"the key and endpoint pair does not work: the endpoint is specified incorrectly (models.base_url) for the model key\"]; [print(repr(interactive.redact(s))) for s in samples]"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_config", "tests.test_session_commands", "tests.test_interactive", "tests.test_stub_contract"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_unconfigured", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_unconfigured", "-v"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_unconfigured"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_localization", "tests.test_live_work", "tests.test_remote_target", "tests.test_slash", "tests.test_conversation", "tests.test_work_feed", "tests.test_work_section", "tests.test_work_as_it_moves", "tests.test_paste", "tests.test_typing_delay", "tests.test_actions", "tests.test_questions", "tests.test_proposal", "tests.test_redact", "tests.test_identity_block", "tests.test_project"]` → exit 1
- `["python3", "-m", "unittest", "tests.test_slash"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_session_stream", "tests.test_answer_while_typing", "tests.test_sent_message_visible", "tests.test_idle_session", "tests.test_live_activity", "tests.test_release_audit_session"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_unconfigured"]` → exit 0
- `["python3", "-m", "py_compile", "forgel_code/config.py", "forgel_code/interactive.py", "forgel_code/transcript.py", "tests/test_unconfigured.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_unconfigured", "tests.test_config", "tests.test_session_commands"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_unconfigured", "tests.test_config", "tests.test_slash"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print(sdk.__file__); print([n for n in dir(sdk) if 'setting' in n.lower() or 'state' in n.lower()]); print([n for n in dir(sdk) if 'OPERATION' in n.upper() or 'operation' in n.lower()][:40])"]` → exit 0
- `["python3", "-c", "import sdk; print(getattr(sdk, 'OPERATIONS', None)); import sdk.client as c; print([n for n in dir(c) if not n.startswith('_')][:60])"]` → exit 0
- `["python3", "-c", "import sdk, inspect; print(inspect.getsource(sdk.client.Client.call))"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_unconfigured", "tests.test_config", "tests.test_slash", "tests.test_session_commands"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_localization", "tests.test_interactive", "tests.test_remote_target", "tests.test_stub_contract", "tests.test_no_daemon", "tests.test_conversation", "tests.test_work_feed", "tests.test_live_work", "tests.test_answer_while_typing", "tests.test_engine_confirmation"]` → exit 0
- `["python3", "-m", "py_compile", "forgel_code/config.py", "forgel_code/interactive.py", "tests/settings_engine.py", "tests/test_unconfigured.py", "tests/test_config.py", "tests/test_slash.py", "tests/test_session_commands.py"]` → exit 0
- `["python3", "-m", "unittest", "tests.test_unconfigured", "tests.test_config", "tests.test_slash"]` → exit 0

## Final Test Output

```
running tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said", "type": "test_start"}
passed tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said (0.149s)
running tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation
FORGEL_TEST_EVENT {"duration": 0.149039, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_a_broken_key_and_endpoint_pair_is_shown_as_the_engine_said", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation", "type": "test_start"}
passed tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation (0.687s)
FORGEL_TEST_EVENT {"duration": 0.686845, "status": "passed", "test": "tests.test_unconfigured.BrokenPairTest.test_the_non_interactive_surface_carries_the_same_explanation", "type": "test_finish"}
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation (0.093s)
FORGEL_TEST_EVENT {"duration": 0.092861, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_broken_pair_explanation", "type": "test_finish"}
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour (0.113s)
running tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation
FORGEL_TEST_EVENT {"duration": 0.112856, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_engine_shows_the_same_unconfigured_behaviour", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation", "type": "test_start"}
passed tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation (0.061s)
FORGEL_TEST_EVENT {"duration": 0.061313, "status": "passed", "test": "tests.test_unconfigured.RemoteUnconfiguredTest.test_remote_non_interactive_say_carries_the_same_explanation", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart (0.085s)
FORGEL_TEST_EVENT {"duration": 0.084722, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_discarded_message_is_not_delivered_after_a_restart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input (0.084s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine
FORGEL_TEST_EVENT {"duration": 0.084393, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_a_key_set_elsewhere_is_noticed_on_the_next_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine (0.065s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable
FORGEL_TEST_EVENT {"duration": 0.065314, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_configuration_opens_the_panel_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable (0.121s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded
FORGEL_TEST_EVENT {"duration": 0.120631, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_explanations_follow_every_message_and_the_session_stays_usable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded (0.106s)
FORGEL_TEST_EVENT {"duration": 0.105832, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_free_text_is_explained_not_sent_and_discarded", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine (0.101s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back
FORGEL_TEST_EVENT {"duration": 0.100833, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_only_configuration_help_and_exit_work_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back (0.100s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking
FORGEL_TEST_EVENT {"duration": 0.100028, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_removing_the_key_brings_the_unconfigured_state_back", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking (0.399s)
FORGEL_TEST_EVENT {"duration": 0.398637, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_session_ending_words_and_end_of_input_leave_without_asking", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session (0.155s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine
FORGEL_TEST_EVENT {"duration": 0.154598, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_setting_a_valid_key_ends_the_state_in_the_same_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine (0.056s)
running tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language
FORGEL_TEST_EVENT {"duration": 0.056344, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_suggestions_stay_full_on_an_unconfigured_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language (0.072s)
FORGEL_TEST_EVENT {"duration": 0.072058, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredInteractionTest.test_unconfigured_explanations_follow_the_session_language", "type": "test_finish"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured (0.412s)
FORGEL_TEST_EVENT {"duration": 0.412129, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_failing_engine_is_reported_and_never_called_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report
passed tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report (0.058s)
running tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured
FORGEL_TEST_EVENT {"duration": 0.058195, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_a_listing_answers_when_the_engine_has_no_separate_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured", "type": "test_start"}
passed tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053902, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_an_unreachable_engine_is_reported_and_never_unconfigured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state
passed tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064395, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_environment_values_never_decide_the_configuration_state", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly
passed tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly (0.402s)
FORGEL_TEST_EVENT {"duration": 0.401605, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_opening_against_an_unconfigured_engine_states_it_clearly", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state", "type": "test_start"}
running tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state
passed tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state (0.058s)
FORGEL_TEST_EVENT {"duration": 0.057914, "status": "passed", "test": "tests.test_unconfigured.UnconfiguredStartupTest.test_the_engine_configuration_report_decides_the_state", "type": "test_finish"}
running tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.000129, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages", "type": "test_start"}
passed tests.test_unconfigured.WordingTest.test_the_engine_configuration_state_comes_from_its_report (0.000s)
running tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages
passed tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000159, "status": "passed", "test": "tests.test_unconfigured.WordingTest.test_the_wording_follows_the_four_languages", "type": "test_finish"}
running tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added", "type": "test_start"}
passed tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added (0.416s)
FORGEL_TEST_EVENT {"duration": 0.416065, "status": "passed", "test": "tests.test_config.CliCase.test_connection_settings_are_not_offered_and_no_connection_option_added", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report", "type": "test_start"}
running tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report
passed tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report (0.544s)
FORGEL_TEST_EVENT {"duration": 0.543953, "status": "passed", "test": "tests.test_config.CliCase.test_failures_exit_non_zero_with_one_structured_report", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer", "type": "test_start"}
running tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer
passed tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer (0.852s)
FORGEL_TEST_EVENT {"duration": 0.852469, "status": "passed", "test": "tests.test_config.CliCase.test_four_operations_readable_text_and_structured_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change", "type": "test_start"}
running tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change
passed tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change (0.585s)
FORGEL_TEST_EVENT {"duration": 0.584933, "status": "passed", "test": "tests.test_config.CliCase.test_no_configuration_file_and_no_process_environment_change", "type": "test_finish"}
running tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text", "type": "test_start"}
passed tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text (0.457s)
FORGEL_TEST_EVENT {"duration": 0.457234, "status": "passed", "test": "tests.test_config.CliCase.test_override_restart_and_setting_information_in_readable_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed", "type": "test_start"}
running tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed
passed tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed (0.662s)
FORGEL_TEST_EVENT {"duration": 0.661747, "status": "passed", "test": "tests.test_config.CliCase.test_secret_is_asked_without_echo_and_never_printed", "type": "test_finish"}
running tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read", "type": "test_start"}
passed tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read (0.138s)
FORGEL_TEST_EVENT {"duration": 0.137651, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_a_change_made_elsewhere_shows_on_the_next_read", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable", "type": "test_start"}
running tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable
passed tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable (0.091s)
running tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change
FORGEL_TEST_EVENT {"duration": 0.091099, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_connection_settings_are_never_offered_or_settable", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 0.130918, "status": "passed", "test": "tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change", "type": "test_finish"}
passed tests.test_config.ClientAsInterfaceTest.test_no_configuration_file_and_no_process_environment_change (0.131s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting
passed tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting (0.070s)
FORGEL_TEST_EVENT {"duration": 0.070022, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_get_reads_one_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model
passed tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model (0.159s)
FORGEL_TEST_EVENT {"duration": 0.158568, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_incomplete_and_malformed_use_never_reaches_the_model", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting
passed tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting (0.067s)
running tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine
FORGEL_TEST_EVENT {"duration": 0.066761, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_list_reaches_the_engine_and_shows_every_setting", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine (0.073s)
running tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session
FORGEL_TEST_EVENT {"duration": 0.072896, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_set_takes_effect_through_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session", "type": "test_start"}
passed tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session (0.114s)
FORGEL_TEST_EVENT {"duration": 0.114136, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_unknown_and_invalid_answers_explain_and_keep_the_session", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it", "type": "test_start"}
running tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it
passed tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it (0.069s)
FORGEL_TEST_EVENT {"duration": 0.069253, "status": "passed", "test": "tests.test_config.InteractiveOperationsTest.test_unset_restores_the_default_and_reports_it", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured", "type": "test_start"}
running tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured
passed tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured (0.111s)
running tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored
FORGEL_TEST_EVENT {"duration": 0.111439, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_engine_without_a_model_key_can_be_configured", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored", "type": "test_start"}
passed tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored (0.069s)
running tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information
FORGEL_TEST_EVENT {"duration": 0.068977, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_environment_override_is_marked_and_distinct_from_stored", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information", "type": "test_start"}
passed tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information (0.066s)
running tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect
FORGEL_TEST_EVENT {"duration": 0.066243, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_every_displayed_setting_carries_catalog_information", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect", "type": "test_start"}
passed tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect (0.069s)
running tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer
FORGEL_TEST_EVENT {"duration": 0.069372, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_removing_a_stored_value_leaves_the_override_in_effect", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer", "type": "test_start"}
passed tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer (0.072s)
FORGEL_TEST_EVENT {"duration": 0.071569, "status": "passed", "test": "tests.test_config.OriginRestartTest.test_restart_requirement_is_part_of_the_answer", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine", "type": "test_start"}
running tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine
FORGEL_TEST_EVENT {"duration": 0.095833, "status": "passed", "test": "tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input", "type": "test_start"}
passed tests.test_config.PanelTest.test_change_and_reset_from_the_panel_take_effect_in_the_engine (0.096s)
running tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input
passed tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input (0.132s)
FORGEL_TEST_EVENT {"duration": 0.132391, "status": "passed", "test": "tests.test_config.PanelTest.test_closing_the_panel_returns_to_a_usable_input", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind", "type": "test_start"}
running tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind
passed tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind (0.064s)
FORGEL_TEST_EVENT {"duration": 0.064273, "status": "passed", "test": "tests.test_config.PanelTest.test_panel_groups_settings_with_value_origin_description_and_kind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset", "type": "test_start"}
running tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset
passed tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset (0.106s)
FORGEL_TEST_EVENT {"duration": 0.10574, "status": "passed", "test": "tests.test_config.PanelTest.test_panel_shows_the_retained_state_after_a_change_and_a_reset", "type": "test_finish"}
running tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine", "type": "test_start"}
passed tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine (0.084s)
FORGEL_TEST_EVENT {"duration": 0.084157, "status": "passed", "test": "tests.test_config.RemoteConfigTest.test_cli_configuration_reaches_the_remote_engine", "type": "test_finish"}
running tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine", "type": "test_start"}
passed tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine (0.079s)
FORGEL_TEST_EVENT {"duration": 0.078922, "status": "passed", "test": "tests.test_config.RemoteConfigTest.test_interactive_configuration_reaches_the_remote_engine", "type": "test_finish"}
running tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal", "type": "test_start"}
passed tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal (0.141s)
running tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing
FORGEL_TEST_EVENT {"duration": 0.141352, "status": "passed", "test": "tests.test_config.SecretPromptTest.test_a_secret_is_read_without_echo_on_a_terminal", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing", "type": "test_start"}
passed tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing (0.096s)
running tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn
FORGEL_TEST_EVENT {"duration": 0.096428, "status": "passed", "test": "tests.test_config.SecretTest.test_cancelling_a_secret_keeps_the_session_and_changes_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn", "type": "test_start"}
passed tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn (0.151s)
FORGEL_TEST_EVENT {"duration": 0.1509, "status": "passed", "test": "tests.test_config.SecretTest.test_inline_secret_value_is_not_used_kept_or_drawn", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked", "type": "test_start"}
running tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked
passed tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked (0.090s)
FORGEL_TEST_EVENT {"duration": 0.090094, "status": "passed", "test": "tests.test_config.SecretTest.test_panel_secret_entry_is_hidden_and_masked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value", "type": "test_start"}
running tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value
passed tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value (0.093s)
FORGEL_TEST_EVENT {"duration": 0.093144, "status": "passed", "test": "tests.test_config.SecretTest.test_refused_secret_is_reported_with_the_reason_and_not_the_value", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy", "type": "test_start"}
running tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy
passed tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy (0.135s)
FORGEL_TEST_EVENT {"duration": 0.135049, "status": "passed", "test": "tests.test_config.SecretTest.test_setting_a_secret_asks_without_echo_and_keeps_no_copy", "type": "test_finish"}
running tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays (0.053s)
running tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree
FORGEL_TEST_EVENT {"duration": 0.052655, "status": "passed", "test": "tests.test_slash.AcceptTest.test_a_text_matching_nothing_sends_nothing_and_stays", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree (0.096s)
FORGEL_TEST_EVENT {"duration": 0.096074, "status": "passed", "test": "tests.test_slash.AcceptTest.test_accepting_and_typing_the_command_by_hand_agree", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_start"}
running tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing
passed tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.05303, "status": "passed", "test": "tests.test_slash.AcceptTest.test_dismissing_keeps_the_text_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_start"}
running tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine
passed tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine (0.065s)
running tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command
FORGEL_TEST_EVENT {"duration": 0.065493, "status": "passed", "test": "tests.test_slash.AcceptTest.test_enter_runs_the_highlighted_command_in_the_engine", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_start"}
passed tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command (0.214s)
FORGEL_TEST_EVENT {"duration": 0.21424, "status": "passed", "test": "tests.test_slash.AcceptTest.test_every_offered_command_reaches_the_engine_as_its_own_command", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing", "type": "test_start"}
running tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing
passed tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052657, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_accept_command_shows_no_entry_and_sends_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_start"}
running tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window
passed tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window (0.066s)
FORGEL_TEST_EVENT {"duration": 0.066357, "status": "passed", "test": "tests.test_slash.AcceptTest.test_the_rest_typed_after_the_name_stays_in_the_input_window", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all
passed tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all (0.000s)
running tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again
FORGEL_TEST_EVENT {"duration": 0.000111, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_closed_list_draws_no_row_at_all", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.6e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 8.3e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_start"}
passed tests.test_slash.DrawnListTest.test_a_surface_that_says_what_it_says_is_not_set_again (0.000s)
running tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why
passed tests.test_slash.DrawnListTest.test_an_empty_list_names_no_command_and_says_why (0.000s)
running tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked
passed tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked (0.000s)
FORGEL_TEST_EVENT {"duration": 7.5e-05, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_one_row_per_entry_with_the_one_to_run_marked", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language
passed tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language (0.000s)
FORGEL_TEST_EVENT {"duration": 0.00013, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_empty_list_speaks_the_owner_language", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_start"}
running tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may
passed tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may (0.000s)
running tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else
FORGEL_TEST_EVENT {"duration": 0.000132, "status": "passed", "test": "tests.test_slash.DrawnListTest.test_the_list_never_draws_more_than_it_may", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_start"}
passed tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053613, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_move_the_highlight_and_nothing_else", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_start"}
running tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open
passed tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open (0.053s)
running tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last
FORGEL_TEST_EVENT {"duration": 0.053299, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_arrows_never_recall_a_message_while_the_list_is_open", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_start"}
passed tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last (0.054s)
FORGEL_TEST_EVENT {"duration": 0.053631, "status": "passed", "test": "tests.test_slash.HighlightTest.test_the_highlight_never_wraps_from_the_first_to_the_last", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 6.9e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again
passed tests.test_slash.OfferedCommandsTest.test_a_narrower_list_highlights_its_first_entry_again (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name
passed tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name (0.000s)
FORGEL_TEST_EVENT {"duration": 6.8e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_opens_the_whole_list_and_narrows_by_name", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing
FORGEL_TEST_EVENT {"duration": 4.3e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.2e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_start"}
passed tests.test_slash.OfferedCommandsTest.test_a_slash_that_does_not_open_the_message_opens_nothing (0.000s)
running tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries
passed tests.test_slash.OfferedCommandsTest.test_a_text_matching_no_command_leaves_the_list_without_entries (0.000s)
running tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards
passed tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000114, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_every_offered_command_is_one_the_client_forwards", "type": "test_finish"}
running tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered
passed tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered (0.000s)
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4.9e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_no_acceptance_command_is_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 3.6e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 5.3e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_start"}
FORGEL_TEST_EVENT {"duration": 4e-05, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_start"}
running tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered
passed tests.test_slash.OfferedCommandsTest.test_the_free_text_entry_point_is_not_offered (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry
passed tests.test_slash.OfferedCommandsTest.test_the_highlight_stops_at_the_first_and_the_last_entry (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical
passed tests.test_slash.OfferedCommandsTest.test_the_order_is_stable_and_alphabetical (0.000s)
running tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart
passed tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart (0.000s)
FORGEL_TEST_EVENT {"duration": 0.000102, "status": "passed", "test": "tests.test_slash.OfferedCommandsTest.test_the_rest_typed_after_a_command_name_is_kept_apart", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_start"}
running tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once
passed tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052768, "status": "passed", "test": "tests.test_slash.OpeningTest.test_a_slash_at_the_start_opens_the_list_at_once", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_start"}
running tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads
passed tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads (0.052s)
running tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind
FORGEL_TEST_EVENT {"duration": 0.051921, "status": "passed", "test": "tests.test_slash.OpeningTest.test_every_character_narrows_the_list_and_the_first_entry_leads", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_start"}
passed tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind (0.053s)
FORGEL_TEST_EVENT {"duration": 0.052937, "status": "passed", "test": "tests.test_slash.OpeningTest.test_the_list_stands_beside_the_input_window_and_leaves_nothing_behind", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing
passed tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing (0.071s)
FORGEL_TEST_EVENT {"duration": 0.070706, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_a_slash_inside_a_sentence_opens_nothing", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text
passed tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text (0.095s)
FORGEL_TEST_EVENT {"duration": 0.094698, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_enter_still_sends_ordinary_and_multi_line_text", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message (0.052s)
FORGEL_TEST_EVENT {"duration": 0.052, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_move_the_caret_over_the_rows_of_a_long_message", "type": "test_finish"}
FORGEL_TEST_EVENT {"duration": 0.0, "status": "running", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_start"}
running tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message
passed tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message (0.052s)
FORGEL_TEST_EVENT {"duration": 0.05246, "status": "passed", "test": "tests.test_slash.OrdinaryInputTest.test_the_arrows_still_recall_an_earlier_message", "type": "test_finish"}

----------------------------------------------------------------------
Ran 89 tests in 10.919s

OK
FORGEL_TEST_EVENT {"failed": 0, "passed": 89, "skipped": 0, "status": "passed", "terminated": 0, "type": "summary"}

```

## Actions

- read_file: forgel_code/config.py — Read the configuration state implementation to fix the key name and state source
- read_file: tests/settings_engine.py — Read the stand-in engine serving settings operations
- read_file: forgel_code/config.py — Read the rest of the configuration state code
- read_file: forgel_code/config.py — Read the rest of config.py
- search_files: settings-state|settings_state|configured|model\.api_key|models\.api_key @ docs/engine-contract.md — Find the documented settings-state contract
- search_files: settings-state|settings_state|settings- @ . — Find where settings operations are named across the repository
- search_files: settings|configured|unconfigured @ docs/engine-contract.md — See what the client contract doc says about settings and configuration state
- search_files: configuration_state|refresh_configuration|MODEL_KEY|model_key|unconfigured|settings-list|config.request|configuration_state_from_setting @ forgel_code — Locate all configuration state usages in the client code
- read_file: forgel_code/daemon.py — See how the client issues daemon operations through the SDK
- search_files: def call|def request|operation|\.call\( @ forgel_code/daemon.py — Find how a daemon operation is invoked through the SDK
- read_file: tests/settings_engine.py — Read the rest of the stand-in settings engine
- read_file: tests/fake_daemon.py — Read the fake daemon to understand operation dispatch and settings support
- search_files: settings|unknown operation|unsupported @ tests/fake_daemon.py — Find how the fake daemon answers settings operations and unknown operations
- search_files: models\.api_key|models\.base_url|models\.default|MODEL_KEY|model\.api_key|settings-state|configuration_state|configured @ . — Find every occurrence of the wrong key and configuration checks in tests and docs
- search_files: model[._][a-z_]+ @ docs/engine-contract.md — Look for canonical setting names in the client's engine contract doc
- search_files: api_key|base_url|model\.|models\. @ releases/0.18.0/plan.md — Check the release plan for canonical setting names
- read_file: docs/engine-contract.md — Read the runtime settings operations section of the contract
- read_file: forgel_code/interactive.py — Read the unconfigured state methods in the interactive session
- read_file: forgel_code/interactive.py — Read the localized unconfigured message texts
- search_files: operations = |operations\(\)\.|assertEqual\(\[.*operation|\[request\["operation"\] @ tests — Find tests that assert exact daemon operations
- search_files: settings-list|settings-get|settings-set|settings-unset|settings-state @ tests — Find test stand-ins and assertions on settings operations
- read_file: tests/test_no_daemon.py — Check exact operation assertions in test_no_daemon
- read_file: tests/test_remote_target.py — Check exact operation assertions in test_remote_target
- read_file: tests/test_remote_target.py — Check exact operation assertions in test_remote_target
- read_file: tests/test_release_audit_installed.py — Check exact operation assertions in test_release_audit_installed
- run: ['python3', '-c', "import sdk, inspect; print(sdk.__file__); print([n for n in dir(sdk) if 'setting' in n.lower() or 'state' in n.lower()]); print([n for n in dir(sdk) if 'OPERATION' in n.upper() or 'operation' in n.lower()][:40])"] — Inspect the installed SDK surface for settings operations
- run: ['python3', '-c', "import sdk; print(getattr(sdk, 'OPERATIONS', None)); import sdk.client as c; print([n for n in dir(c) if not n.startswith('_')][:60])"] — Check whether the SDK restricts operation names
- run: ['python3', '-c', "import sdk, inspect, pathlib; root=pathlib.Path(sdk.__file__).parent; hits=[(str(p), i+1, l.strip()) for p in root.rglob('*.py') for i,l in enumerate(p.read_text().splitlines()) if 'model.api_key' in l or 'settings-state' in l]; print(len(hits)); print(*hits[:20], sep='\\n')"] — Find the canonical model key name and settings-state contract in the installed SDK
- run: ['python3', '-c', 'import sdk, inspect; print(inspect.getsource(sdk.client.Client.call))'] — See how the SDK validates and sends a daemon operation
- read_file: forgel_code/daemon.py — Read daemon.call and operation error handling
- read_file: forgel_code/interactive.py — Read the session input handling where configuration state is refreshed and gated
- read_file: tests/test_engine_confirmation.py — Check operation-sequence assertion after a session request
- read_file: tests/test_slash.py — Check the forwarded command log helper
- read_file: tests/test_unconfigured.py — Read the unconfigured test stand-in to update canonical keys and settings-state
- search_files: models\.|model\.api_key|base_url @ README.md — Find setting names in the user documentation
- search_files: settings-state|configured @ tests/settings_engine.py — Check whether the stand-in serves a configuration report
- search_files: api_key|settings_engine|MODEL_KEY @ tests/test_config.py — Find the model key usage in the configuration tests
- search_files: \.requests @ tests — Find every test asserting on daemon request logs
- read_file: tests/test_work_feed.py — Check the exact operation assertion for a session say
- read_file: tests/test_stub_contract.py — Check stub contract expectations on requests
- read_file: tests/test_unconfigured.py — Read the beginning of the unconfigured tests
- read_file: tests/test_unconfigured.py — Read the middle of the unconfigured tests
- read_file: tests/test_unconfigured.py — Read the rest of the unconfigured tests
- read_file: tests/test_unconfigured.py — Read the transition tests in the middle
- read_file: tests/test_unconfigured.py — Read the remote unconfigured tests
- read_file: tests/test_config.py — Read the session test harness in test_config
- read_file: tests/test_config.py — Read the command-line configuration tests in test_config
- read_file: tests/test_slash.py — Read the session and stand-in engine setup in test_slash
- search_files: settings|version|def main|argv @ tests/stub_engine.py — See how the stub engine answers settings operations
- search_files: def response_handler|def start_daemon|def _stub_handler|def default_handler|handler or @ tests/fake_daemon.py — See the default daemon handler in the fake daemon
- read_file: tests/fake_daemon.py — Read the stub handler in the fake daemon
- read_file: tests/fake_daemon.py — Read response_handler and start_daemon defaults
- read_file: tests/fake_daemon.py — Check the default handler of the fake daemon server
- search_files: def default_handler|handler is None|self.handler = @ tests/fake_daemon.py — Find the fallback handler used when no handler is supplied
- read_file: tests/fake_daemon.py — Read the default operation dispatch of the fake daemon
- read_file: forgel_code/interactive.py — Read run_config to see where configuration state is refreshed after changes
- edit_file: forgel_code/config.py — Name the engine's canonical model key and its configuration report operation
- edit_file: forgel_code/config.py — Give the session one place to ask the engine for its configuration state
- edit_file: forgel_code/config.py — Read the configuration state from the engine's own configuration report
- edit_file: forgel_code/interactive.py — Name the engine's canonical model key in every guidance text
- edit_file: forgel_code/interactive.py — Read configuration state from the engine's configuration report with listing fallback
- read_file: README.md — Read the user documentation of the unconfigured state
- edit_file: README.md — Use the engine's canonical model key name in the user documentation
- edit_file: tests/settings_engine.py — Record the engine's canonical model key in the settings stand-in
- edit_file: tests/settings_engine.py — Declare the model key under its canonical engine name in the stand-in catalog
- edit_file: tests/settings_engine.py — Serve the engine's configuration report from the settings stand-in
- edit_file: tests/settings_engine.py — Compute the stand-in configuration report from the model key presence
- bash: sed -i '' 's/models\.api_key/model.api_key/g' tests/test_config.py tests/test_unconfigured.py — Rename the model key fixture references to the engine's canonical name
- read_file: tests/test_config.py — Read test_config sections that use the model key
- read_file: tests/test_config.py — Read the command-line secret tests that use the model key
- read_file: tests/test_config.py — Read the remaining model-key usages in test_config
- run: ['python3', '-c', "import pathlib; p=pathlib.Path('tests/test_config.py'); t=p.read_text(); assert t.count('models.api_key')>0; p.write_text(t.replace('models.api_key','model.api_key'))"] — Rename the model key fixture references in the configuration tests
- edit_file: tests/test_config.py — Use the canonical model key in the configuration test fixture
- edit_file: tests/test_config.py — Use the canonical model key in the secret configuration tests
- edit_file: tests/test_config.py — Use the canonical model key in the remaining secret configuration tests
- edit_file: tests/test_config.py — Use the canonical model key in the configuring test
- edit_file: tests/test_config.py — Use the canonical model key in the command-line secret configuration tests
- search_files: models\.api_key @ . — Find any remaining old model key references
- read_file: tests/test_unconfigured.py — Read the say error handler in the unconfigured stand-in
- read_file: tests/test_session_commands.py — Read the settings stand-in in session command tests
- search_files: unconfigured|settings-list|configured @ tests/test_session_commands.py — See how the session command tests use the settings stand-in
- edit_file: tests/test_unconfigured.py — Name the canonical model key in the broken pair fixture
- edit_file: tests/test_unconfigured.py — Test the engine's configuration report and its canonical model key
- edit_file: tests/test_unconfigured.py — Name the canonical model key in the broken pair error fixture
- edit_file: tests/test_unconfigured.py — Expect the canonical model key in the configuration panel
- edit_file: tests/test_unconfigured.py — Set the canonical model key in the discard test
- edit_file: tests/test_unconfigured.py — Set the canonical model key in the restart discard test
- edit_file: tests/test_unconfigured.py — Set the canonical model key in the same session transition test
- edit_file: tests/test_unconfigured.py — Check the canonical model key was stored
- edit_file: tests/test_unconfigured.py — Set the canonical model key in the external change test
- edit_file: tests/test_unconfigured.py — Use the canonical model key in the state return test
- edit_file: tests/test_unconfigured.py — Present the canonical model key in the broken pair test
- edit_file: tests/test_unconfigured.py — Present the canonical model key in the non-interactive broken pair test
- edit_file: tests/test_unconfigured.py — Expect the canonical model key in the engine's broken pair explanation
- edit_file: tests/test_unconfigured.py — Name the canonical model key in the remote broken pair error fixture
- edit_file: tests/test_unconfigured.py — Use the canonical model key and the engine's configuration report in the remote tests
- read_file: tests/fake_daemon.py — See how the fake daemon answers when the handler does not handle an operation
- read_file: tests/test_session_commands.py — Read the session command tests that exercise engine states
- read_file: tests/test_session_commands.py — Read the rest of the session command stand-in handler
- edit_file: tests/test_session_commands.py — Use the canonical model key in the session command stand-in
- edit_file: tests/test_slash.py — Exclude the new configuration state read from forwarded command assertions
- edit_file: tests/test_unconfigured.py — Test that the engine's configuration report decides the state and the canonical listing answers otherwise
- run: ['python3', '-m', 'unittest', 'tests.test_unconfigured', 'tests.test_config', 'tests.test_slash', 'tests.test_session_commands'] — Run the affected test modules after fixing the model key and configuration state source
- run: ['python3', '-m', 'unittest', 'tests.test_localization', 'tests.test_interactive', 'tests.test_remote_target', 'tests.test_stub_contract', 'tests.test_no_daemon', 'tests.test_conversation', 'tests.test_work_feed', 'tests.test_live_work', 'tests.test_answer_while_typing', 'tests.test_engine_confirmation'] — Check other modules affected by the extra configuration-state read and renamed key
- edit_file: docs/engine-contract.md — Document the configuration report operation the client now reads from the engine
- search_files: models\.api_key @ . — Confirm no old model key name remains anywhere
- run: ['python3', '-m', 'py_compile', 'forgel_code/config.py', 'forgel_code/interactive.py', 'tests/settings_engine.py', 'tests/test_unconfigured.py', 'tests/test_config.py', 'tests/test_slash.py', 'tests/test_session_commands.py'] — Compile the changed modules
