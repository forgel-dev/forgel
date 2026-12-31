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
