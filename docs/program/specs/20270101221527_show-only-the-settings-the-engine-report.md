# Task Spec: Show only the settings the engine reports as missing in the unconfigured state

## Document Information

| Field | Value |
|-------|-------|
| Feature | Show only the settings the engine reports as missing in the unconfigured state |
| Project | — |
| Task | `20270101221527_show-only-the-settings-the-engine-report` |
| Plan | `20270101144603_engine-owned-runtime-settings-and-config` |
| Repository | `code` |
| Status | Specification |
| Version | 1.0.0 |
| Created | 2027-01-01T22:15:28+00:00 |
| Source | Plan `20270101144603_engine-owned-runtime-settings-and-config` |
| Author | Forgel requirements writer |

## Research

—

## Overview

On an unconfigured engine the Forgel Code client presents more settings as missing than the engine itself reports. The client treats every setting named in the engine's requirement report as missing without honouring the state the engine reports for that setting, so on a fresh engine whose model service address and model name are satisfied by defaults the terminal names all three settings as missing while the engine's own report says only the model key is missing. The engine stand-in used by the client's unit tests reports its requirements only as plain text, so the suite cannot notice this divergence, and no test covers a report that carries both satisfied and unsatisfied settings.

**Outcome:** Everywhere the client states what an unconfigured engine is missing — the opening state notice, the explanation for free text that is not sent to the model, the explanation for a command that is unavailable, and any other client message about the unconfigured state — it names exactly the settings the running engine's own configuration report marks as missing or unusable and never a setting that report marks as satisfied. On a fresh engine holding no model key, where the model service address and the model name resolve to usable defaults, the terminal names only the model key. The client's unit suite contains a case with an engine report carrying both satisfied and unsatisfied settings, and presenting a satisfied setting as missing or unusable fails that suite. The documentation describing the unconfigured state matches the delivered behaviour.

## Product Intent

Forgel Code is the interface to the engine's configuration state: the engine owns which settings it needs and which are satisfied, and the client only presents the engine's own answer. An unconfigured engine must show a clear state naming the minimal data that must be set and the commands to use (D-176), so the client's statement of what is missing has to agree with the engine's own report.

## User Experience

Opening Forgel Code against a fresh engine that holds no model key shows a notice naming only the model key as missing and not the model service address or the model name, which are satisfied by their defaults. The same agreement holds when free text is not sent to the model and when a command is unavailable on the unconfigured engine. The owner sets exactly what the client names, the client never tells the owner that an already satisfied setting must be set, and nothing about the session's restriction or recovery changes.

## Roadmap

—

## Goals

- The client names only the settings the engine reports as missing or unusable, everywhere it states what is missing in the unconfigured state.
- On a fresh engine whose model service address and model name are satisfied by defaults, the terminal names only the model key as missing.
- The client's unit suite fails if a satisfied setting is presented as missing or unusable, because the engine stand-in reports each required setting with its satisfaction state.
- The documentation describing the unconfigured state matches the delivered behaviour.

## Non-Goals

- Changing the engine's configuration report, the engine's settings behaviour or which settings the engine requires.
- Changing the rule that only configuration, help and exit work on an unconfigured engine, or changing how the client connects to an engine.
- Adding a connection or bootstrap command, or moving the engine's configuration ownership towards the client.
- Changing the display-side masking of secrets or the client's redaction of ordinary text.
- Rewriting documentation beyond bringing the description of the unconfigured state in line with delivered behaviour.

## User Decisions

| ID | Decision | Source |
|----|----------|--------|
| — | D-176: An unconfigured engine (no model key) shows a clear state — not configured, the minimal data to set and which commands to use; on an unconfigured engine only /config, /help and /exit work, any other free text receives a clear explanation that it was not sent to the model, and the client does not crash and stays usable afterwards. | Owner request, section 2.6 (product decision log D-176) |
| — | D-166: Configured means a model key is present; defaults or stored values for endpoint and model name are sufficient, all other settings are optional. | Owner request, Decisions section and sections 2.6 and 2.7 (product decision log D-166) |
| — | D-173: The client is only the interface: it never reads or writes configuration files and never sets its own process environment for the engine; every configuration read and write goes through the engine's runtime settings operations. | Owner request, section 2.5 and Product intent (product decision log D-173) |
| — | D-175: The engine owns the settings catalog, validation, precedence, restart requirement and secret store; secrets are never returned, echoed or written to the transcript or input history. | Owner request, sections 2.1-2.3 (product decision log D-175) |
| — | D-123: Automated tests that read documentation files are forbidden; documentation correctness is established by review of the text. | Recorded owner rule (product decision log D-123) |
| — | D-019, D-020, D-051, D-071: Real-terminal end-to-end verification is mandatory and stub or simulated input never counts as evidence. | Recorded owner decisions (product decision log D-019, D-020, D-051, D-071) |
| — | D-122: End-to-end rules are binding on plans, specifications, acceptance criteria, implementation, verification, review and audit: deterministic verifiable outcome per scenario and full state reset between scenarios or groups. | Recorded owner decision (product decision log D-122) |
| — | D-002: The client is a thin UI over the engine; it does not call the model, read project files or run checks itself. | Recorded owner decision (product decision log D-002) |

## Functional Requirements

- **FR-1**: R1. Whenever the client states that the engine is not configured, the settings it names as missing or unusable are exactly the settings the running engine's own configuration report marks as missing or unusable in that report.
- **FR-2**: R2. A setting the engine's report marks as satisfied — for example because a declared default or a stored value supplies it — is never presented by the client as missing or unusable, in any language the session speaks and in any message the client shows about the unconfigured state.
- **FR-3**: R3. The client never invents a missing setting and never derives a missing setting from one the engine reports as satisfied: when the engine's report marks no setting as missing or unusable the client names none of its own, and when it marks some the client names those and nothing else.
- **FR-4**: R4. Where the engine's report marks the model service address or the model name as missing or unusable, no client wording in the messages about the unconfigured state states or implies that this setting already has a default or a stored value; where the report marks those settings as satisfied, the client may say so.
- **FR-5**: R5. The unconfigured state the client shows depends only on what the running engine reports for itself, never on a configuration file, on the client's own surroundings or on a value the client supplies for a setting the engine did not report as missing or unusable.
- **FR-6**: R6. The engine stand-in that answers the client's unit tests reports its configuration state the way the engine does: each setting the engine requires is reported together with whether it is satisfied, so a single report can carry some required settings as satisfied and others as missing or unusable.
- **FR-7**: R7. The client's unit suite covers an engine report that carries both satisfied and unsatisfied required settings, and presenting a satisfied setting as missing or unusable, or naming a setting the report does not mark as missing or unusable, fails the suite.
- **FR-8**: R8. The documentation that describes the unconfigured state states that the client names only the settings the engine reports as missing or unusable and never a setting the engine reports as satisfied, and agrees with the delivered behaviour; its correctness is established by reviewing its text.

## User Stories

- As the owner opening Forgel Code against a fresh engine with no model key, I want the client to name only the model key as missing, so that I set exactly what the engine says it needs and trust the state the client shows.
- As the owner whose engine reports some required settings as satisfied and others as missing, I want every message about the unconfigured state to agree with the engine's own report, so that the client never sends me to fix a setting that already works.

## Acceptance Criteria

- **AC-1**: A1. On a fresh engine whose report marks the model service address and the model name as satisfied and only the model key as missing or unusable, the client's opening state notice names only the model key and never presents the model service address or the model name as missing or unusable.
- **AC-2**: A2. The same agreement holds in the explanation the client gives when free text is not sent to the model and in the explanation for a command that is unavailable on an unconfigured engine: they name only the settings the report marks as missing or unusable and none it marks as satisfied.
- **AC-3**: A3. An engine report that marks no setting as missing or unusable makes the client name no setting in any message about the unconfigured state; a report that marks several settings names exactly those; and where the report marks the model service address or the model name as missing or unusable, the client's unconfigured messages do not state that those settings already have defaults or stored values.
- **AC-4**: A4. In the real terminal, against an installed client and a fresh engine, the client's unconfigured state agrees with the engine's own configuration report and names only the model key as missing or unusable.
- **AC-5**: A5. The engine stand-in used by the client's unit tests reports every required setting with its own satisfaction state, so that its fresh report marks the model service address and the model name as satisfied and the model key as missing or unusable.
- **AC-6**: A6. The client's unit suite contains a case whose engine report carries both satisfied and unsatisfied required settings and which asserts that only the unsatisfied settings are named; presenting a satisfied setting as missing or unusable, or naming a setting the report does not mark as missing or unusable, fails the suite; the suite passes with no existing case deleted or weakened.
- **AC-7**: A7. The documentation that describes the unconfigured state matches the delivered behaviour described in A1 to A3, including that a setting the engine reports as satisfied is never presented as missing or unusable.

## Work Packages

### 1. The client's unconfigured messages agree with the engine's configuration report
- R1. Whenever the client states that the engine is not configured, the settings it names as missing or unusable are exactly the settings the running engine's own configuration report marks as missing or unusable in that report.
- R2. A setting the engine's report marks as satisfied — for example because a declared default or a stored value supplies it — is never presented by the client as missing or unusable, in any language the session speaks and in any message the client shows about the unconfigured state.
- R3. The client never invents a missing setting and never derives a missing setting from one the engine reports as satisfied: when the engine's report marks no setting as missing or unusable the client names none of its own, and when it marks some the client names those and nothing else.
- R4. Where the engine's report marks the model service address or the model name as missing or unusable, no client wording in the messages about the unconfigured state states or implies that this setting already has a default or a stored value; where the report marks those settings as satisfied, the client may say so.
- R5. The unconfigured state the client shows depends only on what the running engine reports for itself, never on a configuration file, on the client's own surroundings or on a value the client supplies for a setting the engine did not report as missing or unusable.
- A1. On a fresh engine whose report marks the model service address and the model name as satisfied and only the model key as missing or unusable, the client's opening state notice names only the model key and never presents the model service address or the model name as missing or unusable.
- A2. The same agreement holds in the explanation the client gives when free text is not sent to the model and in the explanation for a command that is unavailable on an unconfigured engine: they name only the settings the report marks as missing or unusable and none it marks as satisfied.
- A3. An engine report that marks no setting as missing or unusable makes the client name no setting in any message about the unconfigured state; a report that marks several settings names exactly those; and where the report marks the model service address or the model name as missing or unusable, the client's unconfigured messages do not state that those settings already have defaults or stored values.
- A4. In the real terminal, against an installed client and a fresh engine, the client's unconfigured state agrees with the engine's own configuration report and names only the model key as missing or unusable.

### 2. The client's test stand-in and unit suite carry mixed satisfied and unsatisfied reports
- R6. The engine stand-in that answers the client's unit tests reports its configuration state the way the engine does: each setting the engine requires is reported together with whether it is satisfied, so a single report can carry some required settings as satisfied and others as missing or unusable.
- R7. The client's unit suite covers an engine report that carries both satisfied and unsatisfied required settings, and presenting a satisfied setting as missing or unusable, or naming a setting the report does not mark as missing or unusable, fails the suite.
- A5. The engine stand-in used by the client's unit tests reports every required setting with its own satisfaction state, so that its fresh report marks the model service address and the model name as satisfied and the model key as missing or unusable.
- A6. The client's unit suite contains a case whose engine report carries both satisfied and unsatisfied required settings and which asserts that only the unsatisfied settings are named; presenting a satisfied setting as missing or unusable, or naming a setting the report does not mark as missing or unusable, fails the suite; the suite passes with no existing case deleted or weakened.

### 3. The documentation of the unconfigured state matches the delivered behaviour
- R8. The documentation that describes the unconfigured state states that the client names only the settings the engine reports as missing or unusable and never a setting the engine reports as satisfied, and agrees with the delivered behaviour; its correctness is established by reviewing its text.
- A7. The documentation that describes the unconfigured state matches the delivered behaviour described in A1 to A3, including that a setting the engine reports as satisfied is never presented as missing or unusable.

## End-to-end Scope

—

## Scope Boundaries

- Reading the engine's configuration report so that only settings the engine reports as missing or unusable are presented as such, at every place the client states what is missing.
- The opening unconfigured state notice, the explanation for free text not sent to the model, the explanation for a command unavailable on an unconfigured engine, and every other client message about the unconfigured state.
- Client wording that would contradict the report by claiming a setting the report marks as missing is covered by defaults or stored values.
- The engine stand-in used by the client's unit tests, so its configuration report states for each required setting whether it is satisfied.
- Client unit tests covering an engine report that carries both satisfied and unsatisfied settings.
- Documentation that describes the unconfigured state.
- Changing the engine's configuration report, the engine's settings behaviour or which settings the engine requires.
- Changing the rule that only configuration, help and exit work on an unconfigured engine, or changing how the client connects to an engine.
- Adding a connection or bootstrap command, or moving the engine's configuration ownership towards the client.
- Changing the display-side masking of secrets or the client's redaction of ordinary text.
- Rewriting documentation beyond bringing the description of the unconfigured state in line with delivered behaviour.

## Risks

- The same divergence may exist on another path by which the client learns the unconfigured state, or in a non-interactive invocation of the client; if those paths are not checked, the client can still name a satisfied setting as missing somewhere.
- Changing the unconfigured wording in every session language will break tests that compare exact texts; those tests must be brought to the new wording without weakening the assertion that the settings the engine reports as missing are named.
- Rewording so that a missing model service address or model name is not described as having defaults could change the shape of the notice the real-terminal check reads; the check must still find the notice and read the missing settings from it.
- Changing the stand-in's report changes the state other existing tests observe; the whole client unit suite must stay passing without deleting or weakening coverage.
- The real-terminal check may fail for a reason belonging to another task of the same release; such a failure must be reported as a finding rather than worked around.
- Making the stand-in report satisfied settings could expose other places in the client that assume every required setting is missing, which the change must cover rather than hide.

## Open Questions

- None.

## Assumptions

- The engine's configuration report already states, for each required setting, whether it is satisfied, and separately lists the settings that are missing or unusable; the observed report for a fresh engine is unconfigured with only the model key missing and the model service address and model name marked satisfied, so no engine change is needed.
- The client learns the unconfigured state only from the engine's own report, so the divergence is entirely in how the client reads that report and words its messages.
- Every language the session speaks carries the same unconfigured wording, so the agreement applies in each of them.
- The installed client exercised in the real terminal is this client, so the terminal check exercises the behaviour changed here.
- The client adds no explanation of its own beyond the names of the settings the engine reported as missing or unusable.

## Related Documents

- README.md
- docs/engine-contract.md

## Revision History

- 1.0.0 — initial specification: the client names only the settings the engine reports as missing, its engine stand-in reports each required setting with its satisfaction state, and the unconfigured documentation matches.
- 1.1.0 — requirements and acceptance grouped into three work packages with integer indices; the standalone no-documentation-check criterion removed and kept as a constraint; implementation detail removed from risks and assumptions.
